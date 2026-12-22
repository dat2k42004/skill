"""Compare static instructions, not actual model cost. Use pinned local checkouts."""
import argparse
import json
from pathlib import Path
from zipfile import ZipFile

import bindings
from install import routing_rule
from validate import SKILL_INDEX, logical_path

# Explicit reference workloads. S+A reads both lists, including duplicate names.
SCENARIOS = {
    "01 typo": ("", "", ""),
    "02 map": ("context context/map", "using-superpowers", "context-engineering"),
    "03 trace": ("design-analysis design-analysis/trace", "brainstorming", "spec-driven-development"),
    "04 feature": ("implementation implementation/increment testing testing/cycle",
                   "test-driven-development", "incremental-implementation test-driven-development"),
    "06 fix": ("debugging debugging/investigate testing testing/cycle",
               "systematic-debugging test-driven-development", "debugging-and-error-recovery test-driven-development"),
    "07 review": ("review review/diff review/architecture", "requesting-code-review", "code-review-and-quality"),
    "09 dbt": ("implementation implementation/increment implementation/data-engineering testing testing/cycle testing/data-engineering",
               "test-driven-development", "incremental-implementation test-driven-development"),
    "10 plan": ("planning planning/slices", "writing-plans", "planning-and-task-breakdown"),
    "12 design tests": ("testing testing/strategy", "test-driven-development", "test-driven-development"),
    "run only": ("testing", "verification-before-completion", "test-driven-development"),
    "coordinate": ("workflow", "using-superpowers", "using-agent-skills"),
}


def counter(name, estimate):
    if not estimate:
        try:
            import tiktoken
            encoder = tiktoken.get_encoding(name)
            return lambda text: len(encoder.encode_ordinary(text)), name
        except (ImportError, OSError, ValueError, RuntimeError):
            pass
    return lambda text: (len(text) + 3) // 4, "ESTIMATE: 4 characters/token"


def sources(repo, names, commit):
    return {key: bindings.blob(bindings.ROOT / "upstream" / repo, commit,
                               f"skills/{key}/SKILL.md").decode().replace("\r\n", "\n")
            for key in names}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("package", type=Path)
    parser.add_argument("--encoding", default="o200k_base")
    parser.add_argument("--estimate", action="store_true", help="Offline approximation without tiktoken")
    args = parser.parse_args()
    count, label = counter(args.encoding, args.estimate)
    with ZipFile(args.package) as package:
        meta = json.loads(package.read("manifest.json"))
        version = tuple(map(int, meta["version"].split(".")))
        custom = {}
        for path in package.namelist():
            if path.startswith("skills/") and path != "skills/" + SKILL_INDEX and "/assets/" not in path:
                relative = logical_path(path.removeprefix("skills/"), version)
                key = relative.removeprefix("dev-").replace("/SKILL.md", "").replace("/references/", "/").removesuffix(".md")
                custom[key] = package.read(path).decode()
    lock = json.loads((bindings.ROOT / "authoring/upstream.lock.json").read_text())
    inventory = bindings.inventory()
    groups = [custom] + [sources(repo, inventory[repo], lock[repo]["commit"])
                         for repo in ("superpowers", "agent-skills")]
    print(args.package.name, label, "tokens/files (one read per file assumed)")
    print("scenario | Custom | S | A | S+A")

    def row(name, values):
        if values[1] and values[2]:
            values.append(tuple(x + y for x, y in zip(values[1], values[2])))
        else:
            values.append(None)
        print(name, *[f"{v[0]}/{v[1]}" if v else "N/A" for v in values], sep=" | ")

    metadata = []
    for group in groups:
        headers = [v.split("\n---\n", 1)[0] + "\n---\n" for k, v in group.items() if "/" not in k]
        metadata.append((sum(map(count, headers)), len(headers)))
    row("catalog YAML", metadata)
    scenarios = SCENARIOS.copy()
    if "database" in custom:
        _, s, a = scenarios["09 dbt"]
        scenarios["09 dbt"] = ("implementation implementation/increment implementation/data-engineering "
                               "database database/transform testing testing/cycle testing/data", s, a)
        if "testing/data-testing" in custom:
            scenarios["09 dbt"] = (scenarios["09 dbt"][0] + " database/dbt testing/data-testing", s, a)
            scenarios["data review"] = ("review review/diff review/database review/data-review", None, None)
            scenarios["data diagnosis"] = ("debugging debugging/investigate debugging/data-debugging", None, None)
    if "review/business" in custom:
        _, s, a = scenarios["07 review"]
        scenarios["07 review"] = ("review review/diff review/business review/architecture review/code review/tests", s, a)
        scenarios["code only"] = ("review review/diff review/code", s, a)
    for name, paths in scenarios.items():
        values = []
        for group, route in zip(groups, paths):
            if route is None:
                values.append(None)
                continue
            keys = route.split()
            values.append((sum(count(group[k]) for k in keys), len(keys))
                          if all(k in group for k in keys) else None)
        row(name, values)
    for skill, guide in [("clarify", "round"), ("qa-triage", "verdict"), ("solution", "boundary"),
                         ("code-standards", "standard"), ("security", "baseline"), ("ui-ux", "screen"),
                         ("database", "reconcile"), ("release", "rollout"), ("operations", "incident"),
                         ("handover", "delivery")]:
        if skill in custom:
            row(skill, [(count(custom[skill]) + count(custom[skill + "/" + guide]), 2), None, None])
    rule = routing_rule("codex", {"dev-" + k for k in custom if "/" not in k},
                        version=version,
                        memory=meta.get("memory", "off"), context=meta.get("context", "balanced"))
    print("Optional routing tokens", count(rule.decode()))


if __name__ == "__main__":
    main()
