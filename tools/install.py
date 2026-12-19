"""Preview, install or verify a trusted profile ZIP in a single project."""
import argparse
import io
import json
from pathlib import Path
import re
import sys
import uuid

import bindings
from zipfile import BadZipFile, ZipFile, ZIP_STORED

from validate import AVAILABLE, selection, digest, plain, require, validate, validate_sources, validate_legacy_sources, REF

TARGETS = {"codex": ".agents", "antigravity": ".agents", "cursor": ".agents",
           "standard": ".agents", "claude": ".claude", "cursor-native": ".cursor"}
LIMIT = 4 * 1024 * 1024


def warn_conflicts(project, home, inventory=None, agent="standard"):
    """Read directory names only. A project may have other plugin sources."""
    names = sorted({name for group in (inventory or bindings.inventory()).values() for name in group})
    require(all(re.fullmatch("[a-z0-9-]+", n) for n in names), "Bad conflict inventory")
    for root in (project, home):
        for folder in (".agents", ".claude", ".cursor", ".agent"):
            parent = root / folder / "skills"
            hits = [name for name in names if (parent / name / "SKILL.md").is_file()]
            if hits:
                print("Possible overlapping skills in", parent, ", ".join(hits),
                      f"- {agent}: disable the overlapping plugin or exclude its skill directory "
                      f"from discovery in this workspace. Keep {TARGETS[agent]}/skills/dev-* active.", file=sys.stderr)


def unpack(path, expected=None):
    require(path.stat().st_size <= LIMIT, "Package exceeds the Markdown size limit")
    raw = path.read_bytes()
    checksum = digest(raw)
    require(expected is None or checksum == expected.lower(), "Wrong ZIP SHA-256")
    with ZipFile(io.BytesIO(raw)) as archive:
        names = archive.namelist()
        require(len(names) == len(set(names)) and "manifest.json" in names, "Bad archive entries")
        require(sum(f.file_size for f in archive.infolist()) <= LIMIT, "Oversized payload")
        for item in archive.infolist():
            require(item.compress_type == ZIP_STORED and item.external_attr >> 16 == 0o100644,
                    f"Unexpected ZIP entry: {item.filename}")
        data = {name: archive.read(name) for name in names}
    meta = json.loads(data.pop("manifest.json"), object_pairs_hook=bindings.unique_keys)
    require(re.fullmatch(r"\d+\.\d+\.\d+", meta["version"]) and
            re.fullmatch(r"[a-z][a-z0-9-]*", meta["profile"]), "Invalid version or profile")
    require(meta["files"] == {k: digest(v) for k, v in data.items()}, "Manifest hash mismatch")
    notice = data.pop("NOTICE.txt")
    require(notice.strip() and all(k.startswith("skills/") for k in data), "Unexpected package contents")
    files = {k.removeprefix("skills/"): v for k, v in data.items()}
    verify_package(meta, files)
    meta["archive_sha256"] = checksum
    files[".custom-dev-notice.txt"] = notice
    files[".custom-dev.json"] = (json.dumps(meta, sort_keys=True, indent=2) + "\n").encode()
    print(meta["version"], meta["profile"], checksum)
    return files


def verify_package(meta, files):
    version = tuple(map(int, meta["version"].split(".")))
    graph = validate(files, legacy=version < (0, 4, 0))
    if version >= (0, 4, 0):
        validate_sources(files, meta["bindings"])
    elif version >= (0, 3, 0):
        validate_legacy_sources(files, meta["bindings"])
    else:
        require(not any("/assets/" in p for p in files), "Unexpected archive")
    omitted = set(meta["omitted"])
    groups = meta["groups"] if version >= (0, 5, 0) else []
    require(set(graph) == selection(groups, omitted), "Incomplete package")


START = b"<!-- custom-dev:routing:start -->"
END = b"<!-- custom-dev:routing:end -->"


def routing_rule(agent, names, legacy=False):
    """Optional fallback for sessions where native discovery is unreliable."""
    roles = {"debugging": "failures", "review": "review or acceptance",
             "testing": "tests", "context": "code search", "design-analysis": "design evidence",
             "planning": "plan", "implementation": "code changes", "workflow": "multiple stages",
             "clarify": "decision Q&A", "qa-triage": "QA reports", "solution": "architecture options",
             "code-standards": "coding conventions", "security": "security controls", "ui-ux": "UI design",
             "release": "rollout", "operations": "incidents or resources", "handover": "delivery docs"}
    table = ", ".join(f"{role} -> dev-{name}" for name, role in roles.items()
                      if "dev-" + name in names)
    body = (f"## Custom Dev Skills\n\nFor each development request choose the closest match from "
            f"{TARGETS[agent]}/skills/ unless the user specifies one. Skip trivial edits. "
            f"Load only its SKILL.md and needed references or handoffs. {table}. "
            "Keep review and planning read-only.\n").encode()

    return body if legacy else START + b"\n" + body + END + b"\n"


RECEIPT = ".custom-dev.json"
NOTICE = ".custom-dev-notice.txt"


def installed(target):
    receipt = target / RECEIPT
    plain(receipt)
    if not receipt.exists():
        return {}
    require(receipt.is_file() and receipt.stat().st_size <= LIMIT, "Invalid receipt")
    raw = receipt.read_bytes()
    meta = json.loads(raw, object_pairs_hook=bindings.unique_keys)
    require(raw == (json.dumps(meta, sort_keys=True, indent=2) + "\n").encode(), "Local receipt drift")
    files = {}
    for path, sha in meta["files"].items():
        if path == "NOTICE.txt":
            key = NOTICE
        else:
            prefix, _, key = path.partition("/")
            name, _, rel = key.partition("/")
            require(prefix == "skills" and name in AVAILABLE and
                    (rel == "SKILL.md" or re.fullmatch(REF, rel) or
                     re.fullmatch(r"assets/(agent-skills|superpowers)-[a-z0-9-]+\.md", rel)),
                    "Unsafe receipt path")
        dest = bindings.local(target, key)
        require(dest.is_file() and dest.stat().st_size <= LIMIT, f"Missing or oversized: {dest}")
        data = dest.read_bytes()
        require(digest(data) == sha, f"Version or local drift: {dest}")
        files[key] = data
    require(NOTICE in files, "Missing notice")
    verify_package(meta, {k: v for k, v in files.items() if k != NOTICE})
    for name in owners(files):
        for path in (target / name).rglob("*"):
            plain(path)
            require(path.is_dir() or path.relative_to(target).as_posix() in files, f"Extra file: {path}")
    files[RECEIPT] = raw
    return files


def owners(files):
    return {key.split("/")[0] for key in files if "/" in key}


def update_rule(data, agent, old, new, requested, check):
    previous = routing_rule(agent, owners(old))
    desired = routing_rule(agent, owners(new)) if new else b""
    plain_rule = routing_rule(agent, owners(old), legacy=True)
    if START + b"\r\n" in data or (START not in data and b"\r\n" in data):
        previous = previous.replace(b"\n", b"\r\n")
        desired = desired.replace(b"\n", b"\r\n")
        plain_rule = plain_rule.replace(b"\n", b"\r\n")
    separator = b"\r\n\r\n" if b"\r\n" in previous else b"\n\n"
    if START in data or END in data:
        require(data.count(START) == data.count(END) == 1 and previous in data and old,
                "Ambiguous or customized routing markers")
        if not desired and data.endswith(separator + previous):
            return data[:-len(previous) - len(separator)]
        return data.replace(previous, desired, 1)
    if old and data == plain_rule and json.loads(old[RECEIPT])["version"].startswith(("0.2.", "0.3.")):
        return data if check else desired
    if requested and new:
        require(not check, "Optional routing rule absent or customized")
        require(b"## Custom Dev Skills" not in data, "Review legacy routing text before inserting markers")
        return data + (separator if data else b"") + desired
    return data


def transact(changes, project):
    """Retain the original files until all replacements have succeeded."""
    created, backups = [], []
    try:
        for path, (before, after) in changes.items():
            missing = []
            parent = path.parent
            while parent != project and not parent.exists():
                missing.append(parent)
                parent = parent.parent
            for directory in reversed(missing):
                directory.mkdir()
                created.append(directory)
            plain(path.parent)
            plain(path)
            if before is not None:
                require(path.read_bytes() == before, f"Concurrent edit: {path}")
                backup = path.with_name(".custom-dev-" + uuid.uuid4().hex + ".bak")
                path.rename(backup)
                backups.append((path, backup))
            if after is not None:
                with path.open("xb") as stream:
                    created.append(path)
                    stream.write(after)
                if before is not None:
                    path.chmod(backup.stat().st_mode & 0o777)
    except (OSError, ValueError):
        for path in reversed(created):
            try:
                path.rmdir() if path.is_dir() else path.unlink()
            except OSError:
                print("Inspect partial installation:", path, file=sys.stderr)
        for path, backup in reversed(backups):
            if not path.exists():
                backup.rename(path)
            else:
                print("Recover previous file from", backup, file=sys.stderr)
        raise
    for _, backup in backups:
        backup.unlink()


def project_root(project):
    require(project.is_dir(), "Choose an existing project directory")
    project = project.resolve(strict=True)
    require(project != Path.home().resolve() and project.parent != project, "Refusing home or filesystem root")
    return project


def skill_target(project, agent):
    target = project / TARGETS[agent] / "skills"
    for folder in (target.parent, target):
        plain(folder)
        require(not folder.exists() or folder.is_dir(), f"Not a folder: {folder}")
    return target


def plan_install(package, project, agent="standard", check=False, expected=None,
                 with_routing=False, upgrade=False, uninstall=False):
    require(not (upgrade and uninstall) and not (check and (upgrade or uninstall)), "Invalid mode")
    require(package is not None or (uninstall and expected is None), "Supply the package ZIP")
    target = skill_target(project, agent)
    print("Target", target)
    supplied = unpack(package, expected) if package else {}
    old = installed(target)
    new = {} if uninstall else supplied
    if upgrade or uninstall or check:
        require(old, "No matching installation")
    if old and not upgrade and supplied:
        require(old == supplied, "Version or local drift: use --upgrade to change package")
    if upgrade and new and old:
        before_version, after_version = (tuple(map(int, json.loads(f[RECEIPT])["version"].split(".")))
                                         for f in (old, new))
        require(after_version >= before_version, "Refusing a downgrade")
    if new:
        inventory = json.loads(new[RECEIPT]).get("upstream_skills")
        if inventory:
            warn_conflicts(project, Path.home(), inventory, agent)
    for name in owners(new) - owners(old):
        path = target / name
        plain(path)
        require(not path.exists(), f"Existing file or private skill: {name}")
    changes = {}
    for key in sorted(set(old) | set(new)):
        path = bindings.local(target, key)
        require(key in old or not path.exists(), f"Existing file or private skill: {path}")
        if old.get(key) != new.get(key):
            changes[path] = (old.get(key), new.get(key))
    if with_routing or upgrade or uninstall:
        guide = project / ("CLAUDE.md" if agent == "claude" else "AGENTS.md")
        plain(guide)
        before = guide.read_bytes() if guide.exists() else None
        after = update_rule(before or b"", agent, old, new, with_routing, check)
        if after != (before or b""):
            if new:
                print(routing_rule(agent, owners(new)).decode())
            changes[guide] = (before, after or None)
    require(not check or not changes, "Optional routing rule absent or customized")
    return changes, target, old


def commit_plans(plans, project, apply):
    changes = {}
    for batch, _, _ in plans:
        require(not changes.keys() & batch.keys(), "Conflicting project files across agents")
        changes.update(batch)
    if not changes:
        print("Verified existing package.")
        return
    for path, (before, after) in changes.items():
        print("REMOVE" if after is None else "CREATE" if before is None else "UPDATE", path)
    if not apply:
        print("Preview only. Use --apply to write.")
        return
    transact(changes, project)
    for _, target, old in plans:
        prune_empty(target, old)
    print("Applied", len(changes), "changes")


def prune_empty(target, old):
    # Only prune empty managed directories. Never recurse into private skills.
    for name in owners(old):
        for suffix in ("references", "assets", ""):
            if suffix and not any(p.startswith(f"{name}/{suffix}/") for p in old):
                continue
            folder = target / name / suffix
            if folder.is_dir() and not any(folder.iterdir()):
                folder.rmdir()


def install(package, project, agent="standard", apply=False, check=False, expected=None,
            with_routing=False, upgrade=False, uninstall=False):
    require(not (check and apply), "Invalid mode")
    project = project_root(project)
    plan = plan_install(package, project, agent, check, expected, with_routing, upgrade, uninstall)
    commit_plans([plan], project, apply)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("package", type=Path, nargs="?")
    parser.add_argument("--project", required=True, type=Path)
    parser.add_argument("--agent", choices=TARGETS, default="standard")
    parser.add_argument("--sha256", help="Expected ZIP digest from a trusted build")
    parser.add_argument("--with-routing", action="store_true",
                        help="Manage a marked block in AGENTS.md or CLAUDE.md.")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--apply", action="store_true")
    mode.add_argument("--check", action="store_true")
    action = parser.add_mutually_exclusive_group()
    action.add_argument("--upgrade", action="store_true", help="Replace a clean installation or change profile")
    action.add_argument("--uninstall", action="store_true", help="Remove only files tracked by a clean receipt")
    args = parser.parse_args()
    install(args.package, args.project, args.agent, args.apply, args.check, args.sha256, args.with_routing,
            args.upgrade, args.uninstall)


if __name__ == "__main__":
    try:
        main()
    except (BadZipFile, OSError, ValueError, KeyError, TypeError, RuntimeError) as exc:
        sys.exit(f"Installation failed: {exc}")
