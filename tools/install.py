"""Preview, install or verify a trusted profile ZIP in a single project."""
import argparse
import io
import json
from pathlib import Path
import re
import sys
from zipfile import BadZipFile, ZipFile, ZIP_STORED

from validate import CORE, digest, plain, require, validate, validate_sources

TARGETS = {"codex": ".agents", "antigravity": ".agents", "cursor": ".agents",
           "standard": ".agents", "claude": ".claude", "cursor-native": ".cursor"}
LIMIT = 4 * 1024 * 1024


def warn_conflicts(project, home):
    """Look for common overlapping entry points without loading their instructions."""
    names = ("using-superpowers", "using-agent-skills", "test-driven-development",
             "writing-plans", "planning-and-task-breakdown")
    for root in (project, home):
        for folder in (".agents", ".claude", ".cursor", ".agent"):
            parent = root / folder / "skills"
            hits = [name for name in names if (parent / name / "SKILL.md").is_file()]
            if hits:
                print("Possible overlapping skills in", parent, ", ".join(hits),
                      "- check the agent's active catalog.", file=sys.stderr)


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
    meta = json.loads(data.pop("manifest.json"))
    require(re.fullmatch(r"\d+\.\d+\.\d+", meta["version"]) and
            re.fullmatch(r"[a-z][a-z0-9-]*", meta["profile"]), "Invalid version or profile")
    require(meta["files"] == {k: digest(v) for k, v in data.items()}, "Manifest hash mismatch")
    notice = data.pop("NOTICE.txt")
    require(notice.strip() and all(k.startswith("skills/") for k in data), "Unexpected package contents")
    files = {k.removeprefix("skills/"): v for k, v in data.items()}
    graph = validate(files)
    if tuple(map(int, meta["version"].split("."))) >= (0, 3, 0) or any("/assets/" in p for p in files):
        validate_sources(files, meta["bindings"])
    omitted = set(meta["omitted"])
    require(omitted <= {"dev-workflow", "dev-planning", "dev-design-analysis"} and
            set(graph) == CORE - omitted, "Incomplete package")
    meta["archive_sha256"] = checksum
    files[".custom-dev-notice.txt"] = notice
    files[".custom-dev.json"] = (json.dumps(meta, sort_keys=True, indent=2) + "\n").encode()
    print(meta["version"], meta["profile"], checksum)
    return files


def routing_rule(agent, names):
    """Optional fallback for sessions where native discovery is unreliable."""
    roles = {"debugging": "failures", "review": "review or acceptance",
             "testing": "tests", "context": "code search", "design-analysis": "design evidence",
             "planning": "plan", "implementation": "code changes", "workflow": "multiple stages"}
    table = ", ".join(f"{role} -> dev-{name}" for name, role in roles.items()
                      if "dev-" + name in names)
    return (f"## Custom Dev Skills\n\nFor each development request choose the closest match from "
            f"{TARGETS[agent]}/skills/ unless the user specifies one. Skip trivial edits. "
            f"Load only its SKILL.md and needed references or handoffs. {table}. "
            "Keep review and planning read-only.\n").encode()


def install(package, project, agent="standard", apply=False, check=False, expected=None,
            with_routing=False):
    files = unpack(package, expected)
    require(project.is_dir(), "Choose an existing project directory")
    project = project.resolve(strict=True)
    require(project != Path.home().resolve() and project.parent != project, "Refusing home or filesystem root")
    warn_conflicts(project, Path.home())
    target = project / TARGETS[agent] / "skills"
    for folder in (target.parent, target):
        plain(folder)
        require(not folder.exists() or folder.is_dir(), f"Not a folder: {folder}")
    print("Target", target)
    names = sorted({k.split("/")[0] for k in files})
    guide = project / ("CLAUDE.md" if agent == "claude" else "AGENTS.md")
    rule = routing_rule(agent, names)
    create_guide = False
    if with_routing:
        plain(guide)
        if guide.exists():
            require(guide.is_file(), f"Not a file: {guide}")
            if rule not in guide.read_bytes():
                print("Keeping existing", guide, "unchanged. Optional routing text:")
                print(rule.decode())
                require(not check, "Optional routing rule absent or customized")
        else:
            require(not check, f"Missing routing guide: {guide}")
            create_guide = True
    # A matching receipt is required even if a private skill happens to be identical.
    for name in names:
        plain(target / name)
    receipt = target / ".custom-dev.json"
    if receipt.exists():
        for key, content in files.items():
            dest = target / key
            plain(dest.parent)
            plain(dest)
            require(dest.is_file() and dest.read_bytes() == content, f"Version or local drift: {dest}")
        for name in names:
            if name.startswith("."):
                continue
            for path in (target / name).rglob("*"):
                plain(path)
                require(path.is_dir() or path.relative_to(target).as_posix() in files, f"Extra file: {path}")
        print("Verified existing package.")
        if not create_guide:
            return
        files, names = {}, []
    for name in names:
        require(not (target / name).exists(), f"Existing file or private skill: {name}")
    require(not check, "No matching installation")
    for key in files:
        print("CREATE", key)
    if create_guide:
        print("CREATE", guide)
        print(rule.decode())
    if not apply:
        print("Preview only. Use --apply to install.")
        return
    created = []
    try:
        for directory in (target.parent, target):
            if not directory.exists():
                directory.mkdir()
                created.append(directory)
        for name in names:
            if not name.startswith("."):
                folder = target / name
                folder.mkdir()
                created.append(folder)
        for key, content in files.items():
            dest = target / key
            if not dest.parent.exists():
                dest.parent.mkdir()
                created.append(dest.parent)
            plain(dest.parent)
            with dest.open("xb") as stream:
                created.append(dest)
                stream.write(content)
        if create_guide:
            with guide.open("xb") as stream:
                created.append(guide)
                stream.write(rule)
    except (OSError, ValueError):
        for path in reversed(created):
            try:
                if path.is_dir():
                    path.rmdir()
                else:
                    path.unlink()
            except OSError:
                print("Inspect partial installation:", path, file=sys.stderr)
        raise
    print("Installed", len(files), "files")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("package", type=Path)
    parser.add_argument("--project", required=True, type=Path)
    parser.add_argument("--agent", choices=TARGETS, default="standard")
    parser.add_argument("--sha256", help="Expected ZIP digest from a trusted build")
    parser.add_argument("--with-routing", action="store_true",
                        help="Also create a short AGENTS.md or CLAUDE.md only if absent. Preserve existing rules.")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--apply", action="store_true")
    mode.add_argument("--check", action="store_true")
    args = parser.parse_args()
    install(args.package, args.project, args.agent, args.apply, args.check, args.sha256, args.with_routing)


if __name__ == "__main__":
    try:
        main()
    except (BadZipFile, OSError, ValueError, KeyError, TypeError, RuntimeError) as exc:
        sys.exit(f"Installation failed: {exc}")
