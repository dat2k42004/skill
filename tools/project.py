"""Install selected groups or refresh an existing project from this checkout."""
import argparse
import json
from pathlib import Path
import re
import runpy
import subprocess
import sys
from zipfile import BadZipFile

if sys.version_info < (3, 12):
    sys.exit("Python 3.12+ required")

import install
from validate import CONTEXT_MODES, MEMORY_MODES, GROUPS, ROOT, catalog, digest, plain, require, selection


def configured_args(argv):
    action = argv[0].removeprefix("configured-")
    values = dict(item.split("=", 1) for item in argv[1:])
    required = ["PROJECT", "AGENTS", "MODE"]
    if action == "install":
        required.append("SKILL_GROUPS")
    missing = [key for key in required if not values.get(key, "").strip()]
    require(not missing, "Fill in the launcher settings: " + ", ".join(missing))
    require(values["MODE"] in ("preview", "apply"), "MODE must be preview or apply")
    args = [action, "--project", values["PROJECT"], "--agents"]
    for key in ("AGENTS", "SKILL_GROUPS"):
        if key not in values:
            continue
        tokens = values[key].split()
        require(all(re.fullmatch("[a-z][a-z0-9-]*", word) for word in tokens),
                f"Use space-separated names in {key}")
        if key == "SKILL_GROUPS":
            args.append("--groups")
        args.extend(tokens)
    for key, options in (("MEMORY", MEMORY_MODES), ("CONTEXT", CONTEXT_MODES)):
        if values.get(key):
            require(values[key] in options, f"Invalid {key}")
            args.append("--" + key.lower() + "=" + values[key])
    if values.get("DEV"):
        args.append("--dev=" + values["DEV"])
    for key, flag in (("ROUTING", "--with-routing"), ("RECONFIGURE", "--reconfigure")):
        require(values.get(key, "") in ("", "yes", "no"), f"{key} must be yes, no or blank")
        if values.get(key) == "yes":
            args.append(flag)
    if values["MODE"] == "apply":
        args.append("--apply")
    return args


def parse_args(argv):
    mode = argv[0]
    parser = argparse.ArgumentParser(prog=mode, description=__doc__, allow_abbrev=False)
    parser.add_argument("--project", required=True, type=Path, help="Existing sibling, e.g. ../sales")
    parser.add_argument("--agents", nargs="+", choices=install.TARGETS, required=True,
                        help="Agents sharing the same directory are processed once")
    parser.add_argument("--apply", action="store_true", help="Write and verify. Default previews project changes")
    if mode == "install":
        parser.add_argument("--groups", nargs="+", required=True, choices=[*GROUPS, "all"])
        parser.add_argument("--dev", choices=[*catalog()["profiles"], "be", "fe"],
                            help="Required with development or all")
        parser.add_argument("--memory", choices=MEMORY_MODES)
        parser.add_argument("--context", choices=CONTEXT_MODES)
        parser.add_argument("--with-routing", action="store_true", help="Add a managed agent routing block")
        parser.add_argument("--reconfigure", action="store_true", help="Replace an existing selection")
    args = parser.parse_args(argv[1:])
    targets = {install.TARGETS[a]: a for a in args.agents}
    if ".cursor" in targets and ".agents" in targets:
        parser.error("Use cursor with .agents. cursor-native shares AGENTS.md and must be separate")
    args.agents = list(targets.values())
    if mode == "install":
        selection(args.groups)
        if bool(args.dev) != bool({"development", "all"}.intersection(args.groups)):
            parser.error("Supply --dev exactly when selecting development or all")
        args.dev = {"be": "backend", "fe": "frontend"}.get(args.dev, args.dev or "core")
    return args


def sibling(path, root=ROOT):
    path = root / path
    plain(path)
    project = install.project_root(path)
    require(project.parent == root.parent and project != root, "Use an existing sibling such as ../sales")
    return project


def previous(project, agent, *, policy=False):
    target = install.skill_target(project, agent)
    files = install.installed(target)
    require(files, f"No matching installation in {target}")
    meta = json.loads(files[install.RECEIPT])
    selection_info = (meta["profile"], meta.get("groups", []), meta["omitted"])
    modes = (meta.get("memory", "off"), meta.get("context", "balanced"))
    return selection_info + modes if policy else selection_info


def git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, check=True, stdout=subprocess.PIPE,
                          encoding="utf-8", errors="replace").stdout.rstrip()


def check_local_settings():
    launchers = {"install.ps1", "install.sh", "update.ps1", "update.sh"}
    for line in git("status", "--porcelain", "--ignore-submodules=none").splitlines():
        name = line[3:]
        require(line.startswith(" M ") and name in launchers, "Use a clean skill checkout")
        path = ROOT / name
        plain(path)
        # Allow only edits inside the empty single-quoted settings, never launcher code.
        template = git("show", "HEAD:" + name)
        pattern = r"(?m)^(\$?[A-Z_]+ *= *)'[^'\r\n]*'$"
        clean = re.sub(pattern, r"\1''", path.read_text("utf-8").rstrip())
        require(clean == template, f"Only edit the setting values in {name}")


def pull():
    require(Path(git("rev-parse", "--show-toplevel")).resolve() == ROOT, "Wrong Git root")
    require(git("branch", "--show-current") == "main", "Update requires branch main")
    check_local_settings()
    print(git("pull", "--ff-only", "--no-autostash", "--no-rebase", "--no-recurse-submodules", "origin", "main"))
    require(git("rev-parse", "HEAD") == git("rev-parse", "FETCH_HEAD"),
            "Local main differs from origin/main. Check unpublished commits")
    print(git("log", "-1", "--oneline"), flush=True)


def sync_sources():
    # Checkout pinned gitlinks, never the latest branch of individual upstreams.
    print(git("submodule", "sync", "--recursive"))
    print(git("submodule", "update", "--init", "--recursive", "--checkout"))
    subprocess.run([sys.executable, "tools/validate.py", "--upstream"], cwd=ROOT, check=True)


def deploy(project, selections, apply, upgrade, routing=False):
    release = runpy.run_path(str(ROOT / "tools/build-release.py"))
    packages, plans, checks = {}, [], []
    for agent, config in selections.items():
        profile, groups, omit = config[:3]
        memory, context = config[3:] or ("off", "balanced")
        key = profile, tuple(sorted(groups)), tuple(sorted(omit)), memory, context
        if key not in packages:
            filename, data = release["build"](profile, omit, groups, memory, context)
            packages[key] = release["save"](filename, data), digest(data)
        package, sha = packages[key]
        print(agent, "profile", profile, "groups", groups or "(legacy core)",
              "memory", memory, "context", context,
              "skills", ", ".join(sorted(selection(groups, omit, profile=profile, memory=memory))))
        params = dict(package=package, project=project, agent=agent, expected=sha, with_routing=routing)
        plans.append(install.plan_install(**params, upgrade=upgrade))
        checks.append(params)
    install.commit_plans(plans, project, apply)
    if apply:
        for params in checks:
            install.install(**params, check=True)


def main(argv):
    if argv and argv[0] in ("configured-install", "configured-update"):
        argv = configured_args(argv)
    require(argv and argv[0] in ("install", "update", "refresh"), "Use install or update")
    mode = argv[0]
    args = parse_args(argv)
    project = sibling(args.project)
    if mode == "install":
        selections = {}
        for agent in args.agents:
            modes = previous(project, agent, policy=True)[3:] if args.reconfigure else ("off", "balanced")
            selections[agent] = (args.dev, args.groups, [], args.memory or modes[0], args.context or modes[1])
    else:
        selections = {agent: previous(project, agent, policy=True) for agent in args.agents}
    if mode == "update":
        pull()
        # Start a fresh interpreter so validation and installation use the pulled code.
        return subprocess.call([sys.executable, "tools/project.py", "refresh", *argv[1:]], cwd=ROOT)
    sync_sources()
    deploy(project, selections, args.apply, mode == "refresh" or args.reconfigure,
           mode == "install" and args.with_routing)


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except (BadZipFile, OSError, ValueError, KeyError, TypeError, RuntimeError, subprocess.CalledProcessError) as exc:
        sys.exit(f"Project setup failed: {exc}")
