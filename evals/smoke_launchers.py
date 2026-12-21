"""Exercise native install/update launchers with isolated local Git repositories."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]


def smoke(base):
    remote = base / "origin"
    checkout = base / "skill"
    project = base / "sample app"
    project.mkdir()
    env = dict(os.environ, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1",
               GIT_ALLOW_PROTOCOL="file", GIT_AUTHOR_NAME="Fixture", GIT_COMMITTER_NAME="Fixture",
               GIT_AUTHOR_EMAIL="test@example.invalid", GIT_COMMITTER_EMAIL="test@example.invalid")

    def git(cwd, *args):
        return subprocess.check_output(["git", *args], cwd=cwd, env=env)

    def commit(folder):
        git(folder, "add", ".")
        git(folder, "commit", "-qm", "test fixture")
        return git(folder, "rev-parse", "HEAD").decode().strip()

    git(base, "init", "-q", "-b", "main", "origin")
    for name in ("tools", "skills", "extensions", "profiles", "routing"):
        shutil.copytree(ROOT / name, remote / name, ignore=shutil.ignore_patterns("__pycache__"))
    for name in ("VERSION", "NOTICE.txt", ".gitignore", ".gitattributes",
                 "install.sh", "install.ps1", "update.sh", "update.ps1"):
        shutil.copyfile(ROOT / name, remote / name)
    (remote / "authoring").mkdir()
    shutil.copyfile(ROOT / "authoring/engineering-principles.md", remote / "authoring/engineering-principles.md")
    # Recreate only the locked source files in six tiny remotes. No external fetch.
    lock = json.loads((ROOT / "authoring/upstream.lock.json").read_bytes())
    pins = json.loads((ROOT / "routing/source-hashes.json").read_bytes())
    registry = remote / "routing/registry.json"
    rules = registry.read_text("utf8")
    for name, spec in lock.items():
        src = base / name
        git(base, "init", "-q", "-b", "main", name)
        for rel in ["LICENSE", *(k.split("/", 1)[1] for k in pins if k.startswith(name + "/"))]:
            dest = src / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(git(ROOT / "upstream" / name, "cat-file", "blob", spec["commit"] + ":" + rel))
        head = commit(src)
        rules = rules.replace(spec["commit"], head)
        if "tag" in spec:
            git(src, "tag", spec["tag"])
        spec.update(commit=head, url=src.as_posix())
        git(remote, "submodule", "add", "-q", spec["url"], "upstream/" + name)
    (remote / "authoring/upstream.lock.json").write_text(json.dumps(lock), "utf8")
    registry.write_text(rules, "utf8")
    commit(remote)
    git(base, "clone", "-q", "origin", "skill")

    def launch(action, mode):
        name = action + (".ps1" if os.name == "nt" else ".sh")
        template = (remote / name).read_text("utf8")
        values = dict(PROJECT="../sample app", AGENTS="codex antigravity claude", MODE=mode)
        if action == "install":
            values.update(SKILL_GROUPS="architecture development security", DEV="be", ROUTING="yes", MEMORY="standard", CONTEXT="lean")
        for key, value in values.items():
            prefix = key + (" = " if os.name == "nt" else "=")
            template = template.replace(prefix + "''", prefix + "'" + value + "'")
        (checkout / name).write_text(template, "utf8", newline="\n")
        command = (["powershell.exe", "-NoProfile", "-File", action + ".ps1"]
                   if os.name == "nt" else ["bash", action + ".sh"])
        subprocess.run(command, cwd=checkout, env=env, check=True)

    launch("install", "preview")
    assert not list(project.iterdir())
    launch("install", "apply")
    receipts = [project / d / "skills/.custom-dev.json" for d in (".agents", ".claude")]
    original = [p.read_bytes() for p in receipts]
    assert original[0] == original[1]
    assert all(len(list(p.parent.glob("*/dev-*/SKILL.md"))) == 12 for p in receipts)
    standards = project / ".custom-dev/standards.md"
    learned = standards.read_bytes() + b"| API-01 | MUST | api/* | Use the service | ADR-7 | import test |\n"
    standards.write_bytes(learned)
    version = "99.0.1"
    (remote / "VERSION").write_text(version + "\n", "utf8")
    changed = remote / "extensions/backend.md"
    changed.write_bytes(changed.read_bytes() + b"\nFixture update.\n")
    new_head = commit(remote)
    launch("update", "preview")
    assert git(checkout, "rev-parse", "HEAD").decode().strip() == new_head
    assert original == [p.read_bytes() for p in receipts]
    assert standards.read_bytes() == learned
    # Prove that a single launch can both pull a new commit and use its tools.
    (remote / "tools/project.py").write_bytes((remote / "tools/project.py").read_bytes().replace(
        b"def sync_sources():", b"def sync_sources():\n    (ROOT / 'dist/pulled').touch()"))
    commit(remote)
    launch("update", "apply")
    for name in ("install", "update"):
        assert "../sample app" in (checkout / (name + (".ps1" if os.name == "nt" else ".sh"))).read_text("utf8")
    assert (checkout / "dist/pulled").exists()
    for receipt in receipts:
        meta = json.loads(receipt.read_bytes())
        assert meta["version"] == version and meta["profile"] == "backend"
        assert meta["memory"] == "standard" and meta["context"] == "lean"
        assert meta["groups"] == ["architecture", "development", "security"]
        assert standards.read_bytes() == learned
        assert b".custom-dev/standards.md" in (receipt.parent / "development/dev-implementation/SKILL.md").read_bytes()
        assert b"Fixture update." in (receipt.parent / "development/dev-implementation/references/backend.md").read_bytes()
    print("Native launcher smoke passed", os.name)


if __name__ == "__main__":
    with tempfile.TemporaryDirectory(prefix="skill-smoke-") as directory:
        smoke(Path(directory).resolve())
