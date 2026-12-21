"""Build deterministic local profile ZIPs. Never publish or replace a different build."""
import argparse
import io
import json
import re
import sys
from zipfile import ZipFile, ZipInfo
import bindings

from validate import (ROOT, GROUPS, MEMORY_MODES, CONTEXT_MODES, SKILL_INDEX, assemble, catalog,
                      digest, grouped_path, plain, read, require, skill_index)


def build(profile, omit, groups=(), memory="off", context="balanced"):
    version = read(ROOT / "VERSION").decode().strip()
    require(re.fullmatch(r"\d+\.\d+\.\d+", version), "Invalid VERSION")
    compiled = bindings.compile_routes()
    skills = assemble(profile, omit, compiled=compiled, groups=groups, memory=memory, context=context)
    sources = {grouped_path(k): v for k, v in compiled.items() if k in skills}
    payload = {"skills/" + grouped_path(key): data for key, data in skills.items()}
    payload["skills/" + SKILL_INDEX] = skill_index(skills, profile, memory, context)
    payload["NOTICE.txt"] = read(ROOT / "NOTICE.txt")
    # Warn about both original collections and only the selected external skills.
    inventory = bindings.inventory()
    for repo in inventory.keys() - {"superpowers", "agent-skills"}:
        paths = (v.get("derived_from", v)["source"] for v in sources.values())
        # A route may cite a nested reference instead of its owning SKILL.md.
        inventory[repo] = sorted({re.sub(r"/references/.*", "/SKILL.md", p).split("/")[-2]
                                  for p in paths if p.startswith(repo + "/")})
    metadata = dict(version=version, memory=memory, context=context, upstream_skills=inventory, profile=profile,
                    groups=sorted(groups), omitted=sorted(set(omit)),
                    bindings=sources,
                    files={k: digest(v) for k, v in payload.items()})
    payload["manifest.json"] = (json.dumps(metadata, indent=2, sort_keys=True) + "\n").encode()
    buf = io.BytesIO()
    with ZipFile(buf, "w") as archive:
        for key, data in sorted(payload.items()):
            entry = ZipInfo(key, (1980, 1, 1, 0, 0, 0))
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, data)
    suffix = "".join("-no-" + name for name in metadata["omitted"])
    if groups:
        suffix = "-groups-" + "+".join(sorted(groups)) + suffix
    if memory != "off" or context != "balanced":
        suffix += f"-memory-{memory}-context-{context}"
    return f"custom-dev-{version}-{profile}{suffix}.zip", buf.getvalue()


def save(filename, data):
    output = ROOT / "dist"
    plain(output)
    output.mkdir(exist_ok=True)
    path = output / filename
    plain(path)
    if path.exists():
        require(path.read_bytes() == data, f"Different build exists, bump VERSION: {path}")
    else:
        with path.open("xb") as handle:
            handle.write(data)
    print(digest(data), filename)
    return path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profile", choices=catalog()["profiles"], help="Default builds all profiles")
    parser.add_argument("--omit", action="append", default=[], choices=catalog()["optional"])
    parser.add_argument("--groups", nargs="+", choices=[*GROUPS, "all"], default=[],
                        help="Defaults to core plus the database specialist for backend, full-stack and data-engineering.")
    parser.add_argument("--memory", choices=MEMORY_MODES, default="off")
    parser.add_argument("--context", choices=CONTEXT_MODES, default="balanced")
    args = parser.parse_args()
    results = [build(p, args.omit, args.groups, args.memory, args.context) for p in ([args.profile] if args.profile else catalog()["profiles"])]
    for filename, data in results:
        save(filename, data)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, TypeError) as exc:
        sys.exit(f"Build failed: {exc}")
