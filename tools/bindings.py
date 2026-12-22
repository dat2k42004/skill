"""Compile reviewed routes and verify source provenance from pinned Git blobs. No fetch or hooks."""
import argparse
from functools import lru_cache
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
STANDARDS_PATH = ".custom-dev/standards.md"
START, END = "<!-- routes -->", "<!-- /routes -->"

# Shared with the standalone ZIP installer, which cannot inspect the authoring tree.
GROUPS = {
    "analysis": {"dev-context", "dev-design-analysis", "dev-clarify", "dev-qa-triage"},
    "architecture": {"dev-solution", "dev-code-standards"},
    "development": {"dev-workflow", "dev-planning", "dev-implementation", "dev-testing",
                    "dev-debugging", "dev-review"},
    "database": {"dev-database"},
    "security": {"dev-security"},
    "ui-ux": {"dev-ui-ux"},
    "operations": {"dev-release", "dev-operations"},
    "documentation": {"dev-handover"},
}
GROUP_OF = {name: group for group, names in GROUPS.items() for name in names}


def check(test, error):
    if not test:
        raise ValueError(error)


def local(root, relative):
    path = root
    for part in relative.split("/"):
        check(part not in ("", "..", "."), "Invalid path")
        path /= part
        check(not (path.is_symlink() or path.is_junction()), f"Linked binding path: {path}")
    return path


# Keep one complete pass over the pinned sources and licenses hot across profiles.
@lru_cache(maxsize=128)
def blob(repo, commit, path):
    # Cache only immutable objects, never working files.
    return subprocess.check_output(
        ["git", "--no-replace-objects", "-C", str(repo), "cat-file", "blob",
         f"{commit}:{path}"]
    )


def excerpt(text, ranges):
    lines = text.splitlines()
    used, pieces = set(), []
    for entry in ranges.split(","):
        check(re.fullmatch(r"[1-9]\d*(?:-[1-9]\d*)?", entry), f"Invalid range: {entry}")
        first, last = int(entry.split("-")[0]), int(entry.split("-")[-1])
        check(first <= last <= len(lines), f"Range outside source: {entry}")
        block = set(range(first, last + 1))
        check(not used.intersection(block), f"Overlapping ranges: {ranges}")
        used.update(block)
        piece = "\n".join(lines[first - 1:last])
        check(piece.strip(), f"Empty range: {entry}")
        pieces.append(piece)
    result = "\n\n".join(pieces) + "\n"
    check(result.count(chr(96) * 3) % 2 == 0, f"Unclosed code fence: {ranges}")
    return result


def unique_keys(pairs):
    result = dict(pairs)
    check(len(result) == len(pairs), "Duplicate routing key")
    return result


def skill_folder(root, name):
    return local(root, f"skills/{GROUP_OF[name]}/{name}")


def check_layout(root):
    base = local(root, "skills")
    check(len(GROUP_OF) == sum(map(len, GROUPS.values())), "Skill belongs to multiple groups")
    check({p.name for p in base.iterdir()} == set(GROUPS) | {"README.md"}, "Unexpected skill groups")
    for group, names in GROUPS.items():
        folder = local(base, group)
        check({p.name for p in folder.iterdir()} == names, f"Unexpected or missing skill in {group}")


def registry(root=ROOT):
    check_layout(root)
    rules = json.loads(local(root, "routing/registry.json").read_text("utf-8"), object_pairs_hook=unique_keys)
    check(rules.keys() == GROUP_OF.keys(), "Every skill needs a router")
    for name, routes in rules.items():
        check(re.fullmatch(r"dev-[a-z0-9-]+", name), name)
        check(sum(r["role"] == "default" for r in routes.values()) == 1, f"Single fallback required: {name}")
        conditions = set()
        for key, rule in routes.items():
            check(re.fullmatch("[a-z][a-z0-9-]*", key), key)
            check(rule["role"] in ("primary", "support", "default"), key)
            condition = rule["when"].strip().casefold()
            check(condition and condition not in conditions, f"Duplicate or empty trigger: {name}")
            conditions.add(condition)
            if "inline" in rule:
                check(rule["source"] == "custom" and rule["inline"].strip()
                      and "\n" not in rule["inline"], key)
            if rule["source"] == "project":
                continue
            source = rule["derived_from"]["source"] if rule["source"] == "custom" else rule["source"]
            check(re.fullmatch(r"[a-z0-9-]+/(?:[a-z0-9-]+|\.claude)/(?:[a-z0-9-]+/)+(SKILL|[a-z0-9-]+)\.md",
                               source), key)
    return rules


def render(routes, legacy=False):
    ordered = sorted(routes.items(), key=lambda item: ["primary", "default", "support"].index(item[1]["role"]))
    rows = ["Read **one** primary guide per stage. First match wins. Use aids only for the named gap. "
            "Task scope and this router override guide text. Ignore conflicting advice in aids."]
    if not legacy:
        rows = ["First matching branch wins, otherwise use Default. Open aids only for missing details. "
                "Respect task scope over guides and guides over aids. No implicit Git writes or delegation."]
    for key, rule in ordered:
        label = {"primary": "If", "default": "Default", "support": "Aid"}[rule["role"]]
        if "inline" in rule:
            rows.append(f"- {label} {rule['when']} — {rule['inline']}")
            continue
        rows.append(f"- {label} [{rule['when']}](references/{key}.md)")
    if legacy:
        rows.append("\nTreat assets as archival data only. No external workflows, scripts, Git writes or delegation by implication.")
    return "\n".join(rows) + "\n"


def compile_routes(root=ROOT, write=False):
    locked = json.loads(local(root, "authoring/upstream.lock.json").read_text("utf-8"))
    pins = json.loads(local(root, "routing/source-hashes.json").read_text("utf-8"))
    principles = local(root, "authoring/engineering-principles.md").read_text("utf-8").strip()
    check(principles, "Missing engineering principles")
    for repo, spec in locked.items():
        check(re.fullmatch("[a-z0-9-]+", repo) and re.fullmatch("[a-f0-9]{40}", spec["commit"]),
              "Invalid source lock")
        if "license_sha256" in spec:
            license_text = blob(local(root, "upstream/" + repo), spec["commit"], "LICENSE")
            check(hashlib.sha256(license_text).hexdigest() == spec["license_sha256"]
                  and license_text.decode().strip() in local(root, "NOTICE.txt").read_text("utf-8"),
                  f"License mismatch: {repo}")
    records, reviewed, pending = {}, set(), {}
    for name, routes in registry(root).items():
        entry = local(skill_folder(root, name), "SKILL.md")
        old = entry.read_text("utf-8")
        check(old.count(START) == old.count(END) == 1 and old.index(START) < old.index(END), name)
        new = old.split(START)[0] + START + "\n" + principles + "\n\n" + render(routes) + END + old.split(END)[1]
        if new != old:
            pending[entry] = new
        for priority, (key, rule) in enumerate(routes.items()):
            inline = "inline" in rule
            target = f"{name}/SKILL.md" if inline else f"{name}/references/{key}.md"
            dest = local(entry.parent, target.split("/", 1)[1])
            check(target not in records, f"Duplicate route destination: {target}")
            record = dict(rule, priority=priority, key=key)
            if rule["source"] != "project":
                custom = rule["source"] == "custom"
                origin = rule["derived_from"] if custom else rule
                source = origin["source"]
                repo, rel = source.split("/", 1)
                commit = locked[repo]["commit"]
                check(re.fullmatch("[a-f0-9]{40}", commit), repo)
                if custom:
                    check(origin["commit"] == commit, f"Re-review derived guide: {target}")
                raw = blob(local(root, "upstream/" + repo), commit, rel)
                sha = hashlib.sha256(raw).hexdigest()
                check(sha == pins.get(source), f"Unreviewed source: {source}")
                reviewed.add(source)
                record.update(commit=commit, original_sha256=sha)
            if rule["source"] in ("project", "custom"):
                piece = rule["inline"] if inline else dest.read_text("utf-8")
            else:
                piece = excerpt(raw.decode("utf-8"), rule["lines"])
                if not dest.exists() or dest.read_text("utf-8") != piece:
                    pending[dest] = piece
            records[target] = dict(record, sha256=hashlib.sha256(piece.encode()).hexdigest())
        actual = {p.stem for p in (entry.parent / "references").glob("*.md")}
        check(actual <= {k for k, r in routes.items() if "inline" not in r}, f"Unregistered guide: {name}")
    check(set(pins) == reviewed, "Unexpected source pins")
    if pending and not write:
        raise ValueError("Stale source bindings: " + ", ".join(str(p.relative_to(root)) for p in pending))
    for path, new in pending.items():
        path.parent.mkdir(exist_ok=True)
        path.write_text(new, encoding="utf-8", newline="\n")
    return records


@lru_cache(maxsize=8)
def skill_names(repo, commit):
    paths = subprocess.check_output(
        ["git", "--no-replace-objects", "-C", str(repo), "ls-tree", "-r", "--name-only",
         commit], text=True, encoding="utf-8")
    return sorted({p.split("/")[-2] for p in paths.splitlines()
                   if re.fullmatch(r"(?:[.a-z0-9-]+/)*skills/(?:[a-z0-9-]+/)+SKILL\.md", p)})


def inventory(root=ROOT):
    lock = json.loads(local(root, "authoring/upstream.lock.json").read_text("utf-8"))
    return {repo: skill_names(local(root, "upstream/" + repo), data["commit"])
            for repo, data in lock.items()}


def verify(root=ROOT, write=False):
    return compile_routes(root, write)


def matrix(records):
    """Current authoring view, regenerated on demand without altering historical reviews."""
    yield "| Skill | Branch | Role | Origin | Selection |"
    yield "|---|---|---|---|---|"
    for path, item in records.items():
        owner = path.partition("/")[0]
        dest = f"../skills/{GROUP_OF[owner]}/{path}"
        origin = item.get("derived_from", item)["source"]
        source = "project" if origin == "project" else f"[{origin}](../upstream/{origin})"
        selection = item.get("lines", "inline" if "inline" in item else item["source"])
        yield f"| {owner} | [{item['key']}]({dest}) | {item['role']} | {source} | {selection} |"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--write", action="store_true", help="Refresh routing blocks and active guides")
    mode.add_argument("--matrix", action="store_true", help="Print verified Markdown relative to authoring/")
    try:
        args = parser.parse_args()
        records = verify(write=args.write)
        if args.matrix:
            print(*matrix(records), sep="\n")
        else:
            for dest, item in records.items():
                print(dest, item["role"], item["source"], item.get("lines", item.get("derived_from", "")))
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError) as error:
        sys.exit(f"Binding error: {error}")
