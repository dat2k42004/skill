"""Offline, optional project memory helper. No command from a record is executable."""
import argparse
import hashlib
import json
import os
from pathlib import Path, PureWindowsPath
import re
import subprocess
import sys
import uuid
from contextlib import contextmanager

KINDS = {"project": "", "verification": "", "module": "modules", "task": "tasks", "lesson": "lessons"}
STATES = {
    "task": {"ACTIVE", "BLOCKED", "DONE", "ARCHIVED"},
    "lesson": {"ACTIVE", "STALE", "ARCHIVED"},
}
FACTS = {"APPROVED", "VERIFIED", "INFERRED", "PROPOSED", "STALE", "ARCHIVED"}
FIELDS = {
    "project": "stack architecture modules docs reference limits",
    "verification": "commands cwd environment mandatory effects",
    "module": "responsibility entry interfaces dependencies invariants objects tests docs",
    "task": "goal scope approved constraints decisions done pending changes worktree baseline dirty untracked checks outstanding risks blockers next",
    "lesson": "title scope technology module trigger symptom cause prevention verification regression reference related",
}
NEEDED = {"task": "goal scope next", "lesson": "title scope trigger symptom cause prevention verification regression"}
LIMIT = 65536
BUDGET = {"project": 600, "module": 800, "task": 600, "lesson": 500, "verification": 600}
SECRET = re.compile(
    r"(?i)BEGIN [A-Z ]*PRIVATE KEY|(?:password|passwd|pwd|token|secret|api[ _-]?key)\s*['\"]?\s*[:=]"
    r"|bearer\s+\S+|://[^/\s]+@|\b(?:sk-|ghp_|AKIA)[A-Za-z0-9_-]{12,}"
    r"|\b[\w.+-]+@[\w.-]+\.\w+|(?:[a-z]:[\\/]|/(?:users|home)/)"
)


def require(ok, message="Invalid memory record"):
    if not ok:
        raise ValueError(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def clean(value):
    require(isinstance(value, str) and value.strip() == value and value and value.isprintable()
            and not SECRET.search(value), "Unsafe, empty or multiline value")
    return value


def local(root, name):
    clean(name)
    path = root
    for part in name.split("/"):
        win = PureWindowsPath(part)
        require(part not in ("", ".", "..") and not part.endswith((" ", ".")) and not win.drive
                and not re.fullmatch(r"(?i)(?:con|prn|aux|nul|com[1-9¹²³]|lpt[1-9¹²³]|conin\$|conout\$)", part.split(".")[0].rstrip()) and not re.search(r'[\\:*?"<>|]', part), "Unsafe path")
        path /= part
        require(not path.is_symlink() and not path.is_junction(), "Linked path refused")
    require(path.resolve().is_relative_to(root), "Path outside project")
    return path


def checked_id(value):
    require(isinstance(value, str) and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,79}", value), "Invalid ID")
    return clean(value)


def record_path(root, kind, key):
    folder = KINDS[kind]
    require(folder or key == kind, "Use the singleton kind as its ID")
    return local(root, ".custom-dev/" + (folder + "/" if folder else "") + checked_id(key) + ".md")


def read(path):
    require(path.is_file() and path.stat().st_size <= LIMIT and path.stat().st_nlink == 1,
            "Missing, linked or oversized record")
    return path.read_bytes()


def git(root, *args):
    # No worktree filters, hooks or optional index writes. Inspect only refs and index.
    if not (root / ".git").exists():
        return None
    try:
        env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        result = subprocess.run(["git", "--no-optional-locks", "--literal-pathspecs",
                                 "-c", "core.fsmonitor=false", "-C", str(root), *args],
                                stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, env=env, timeout=8)
        if not result.returncode:
            return result.stdout.strip()
    except (OSError, subprocess.TimeoutExpired):
        pass
    return None


def fingerprint(root, name):
    require(name.split("/")[0].casefold() not in {".git", ".custom-dev"}, "Invalid source")
    path = local(root, name)
    require(path.is_file() and path.stat().st_nlink == 1, "Missing or unsafe source")
    with path.open("rb") as handle:
        sha = hashlib.file_digest(handle, "sha256").hexdigest()
    if (root / ".git").exists():
        stage = git(root, "ls-files", "--stage", "-z", "--", name)
        require(stage is not None, "Unverified index")
        sha += "." + digest(stage)
    return sha


def branch(root):
    ref = git(root, "symbolic-ref", "-q", "HEAD") or git(root, "rev-parse", "--verify", "HEAD")
    return digest(ref) if ref else "-"


def header(kind, key, status, tags):
    require(status in STATES.get(kind, FACTS), "Invalid status")
    require(isinstance(tags, list) and 0 < len(tags) <= 20, "Supply tags")
    tags = sorted(set(checked_id(t).casefold() for t in tags))
    return f"# {kind} {checked_id(key)}\nStatus: {status}\nTags: {' '.join(tags)}\n"


def parse_header(lines, kind, key):
    status = lines[1].removeprefix("Status: ")
    tags = lines[2].removeprefix("Tags: ").split()
    require(header(kind, key, status, tags).splitlines() == lines[:3])
    return status, tags


def validate(kind, status, fields, sources):
    require(isinstance(fields, dict) and fields and fields.keys() <= set(FIELDS[kind].split()))
    require(set(NEEDED.get(kind, "").split()) <= fields.keys(), "Missing required fields")
    for value in fields.values():
        clean(value)
    if status in {"APPROVED", "VERIFIED"} or kind == "lesson" and status == "ACTIVE":
        require(sources, "Evidence sources required")
    require(len(sources) <= 32, "Split large records")


def encode(kind, key, status, tags, fields, sources, ref):
    validate(kind, status, fields, sources)
    data = header(kind, key, status, tags) + "\n"
    data += "".join(f"- {k}: {fields[k]}\n" for k in FIELDS[kind].split() if k in fields)
    data += f"- branch-id: {ref}\n"
    data += "".join(f"- source: {sha} {name}\n" for name, sha in sorted(sources.items()))
    raw = data.encode()
    require(len(raw) <= LIMIT, "Split large records")
    return raw


def decode(raw, kind, key):
    lines = raw.decode("utf8").splitlines()
    require(len(lines) >= 6 and lines[3] == "")
    status, tags = parse_header(lines, kind, key)
    fields, sources, ref = {}, {}, None
    for line in lines[4:]:
        name, sep, value = line.removeprefix("- ").partition(": ")
        require(sep and line.startswith("- "))
        if name == "source":
            sha, _, rel = value.partition(" ")
            require(rel not in sources and re.fullmatch(r"[a-f0-9]{64}(?:\.[a-f0-9]{64})?", sha))
            sources[clean(rel)] = sha
        elif name == "branch-id":
            require(ref is None and re.fullmatch(r"-|[a-f0-9]{64}", value))
            ref = value
        else:
            require(name not in fields)
            fields[name] = value
    require(ref)
    validate(kind, status, fields, sources)
    return status, tags, fields, sources, ref


def inspect(root, kind, key):
    path = record_path(root, kind, key)
    raw = read(path)
    status, tags, _, sources, ref = decode(raw, kind, key)
    changed, unknown = [], []
    for name, expected in sources.items():
        try:
            if fingerprint(root, name) != expected:
                changed.append(name)
        except (ValueError, OSError):
            unknown.append(name)
    moved = kind == "task" and ref != branch(root)
    state = ("ARCHIVED" if status == "ARCHIVED" else
             "STALE" if changed or moved or status == "STALE" else
             "UNVERIFIED" if unknown or not sources or (kind == "task" and ref == "-" and
                                                      (root / ".git").exists()) else "MATCH")
    size = (len(raw.decode()) + 3) // 4
    return dict(kind=kind, id=key, status=status, tags=tags, state=state, changed=changed,
                missing_or_unsafe=unknown, branch_changed=moved, revision=digest(raw),
                estimated_tokens=size, over_budget=size > BUDGET[kind])


@contextmanager
def writer(root):
    parent = local(root, ".custom-dev")
    parent.mkdir(exist_ok=True)
    lock = local(root, ".custom-dev/.memory-write.lock")
    try:
        lock.touch(exist_ok=False)
    except FileExistsError:
        raise ValueError("Concurrent writer or stale lock. Check owner before recovery.") from None
    try:
        yield
    finally:
        lock.unlink()


def publish(root, path, raw, expected, apply, check=None):
    rel = path.relative_to(root).as_posix()
    def verify():
        dest = local(root, rel)
        actual = digest(read(dest)) if dest.exists() else "new"
        require(actual == expected, "Revision conflict. Re-read and merge.")
    verify()
    if check and not apply:
        check()
    if apply:
        with writer(root):
            verify()
            if check:
                check()
            path.parent.mkdir(exist_ok=True)
            tmp = path.with_name(".memory-" + uuid.uuid4().hex)
            try:
                with tmp.open("xb") as stream:
                    stream.write(raw)
                    stream.flush()
                    os.fsync(stream.fileno())
                verify()
                if expected == "new":
                    os.link(tmp, path)
                else:
                    os.replace(tmp, path)
            finally:
                tmp.unlink(missing_ok=True)
    return dict(path=rel, applied=apply, revision=digest(raw))


def entries(root, kinds):
    for kind in kinds:
        folder = KINDS[kind]
        if not folder:
            if record_path(root, kind, kind).exists():
                yield kind, kind
            continue
        directory = local(root, ".custom-dev/" + folder)
        if directory.exists():
            require(directory.is_dir())
            for path in sorted(directory.glob("*.md")):
                yield kind, checked_id(path.stem)


def metadata(root, kind, key):
    path = record_path(root, kind, key)
    require(path.is_file() and path.stat().st_nlink == 1)
    with path.open("rb") as f:
        lines = [f.readline(2048).decode().rstrip("\r\n") for _ in range(3)]
    return parse_header(lines, kind, key)


def lesson_key(fields):
    return tuple(" ".join(fields[k].casefold().split()) for k in ("scope", "cause"))


def save(root, kind, key, payload, expected="new", apply=False):
    path = record_path(root, kind, key)
    require(isinstance(payload, dict) and payload.keys() == {"status", "tags", "fields", "sources"})
    status, tags, fields = (payload[k] for k in ("status", "tags", "fields"))
    require(status != "ARCHIVED", "Use archive")
    names = payload["sources"]
    require(isinstance(names, list) and len(names) <= 32 and len(set(names)) == len(names))
    sources = {name: fingerprint(root, name) for name in names}
    raw = encode(kind, key, status, tags, fields, sources, branch(root) if kind == "task" else "-")
    if path.exists():
        prior = decode(read(path), kind, key)
        require(prior[0] != "ARCHIVED", "Use a fresh ID")
    def check():
        require(all(fingerprint(root, name) == sha for name, sha in sources.items()), "Source drift")
        if kind != "lesson":
            return
        for _, other in entries(root, ["lesson"]):
            if other != key and metadata(root, kind, other)[0] != "ARCHIVED":
                old = decode(read(record_path(root, kind, other)), kind, other)
                require(lesson_key(fields) != lesson_key(old[2]), "Duplicate lesson")
    return publish(root, path, raw, expected, apply, check)


def archive(root, key, expected, apply=False):
    path = record_path(root, "task", key)
    status, tags, fields, sources, ref = decode(read(path), "task", key)
    require(status == "DONE", "Only completed tasks can be archived")
    return publish(root, path, encode("task", key, "ARCHIVED", tags, fields, sources, ref), expected, apply)


def find(root, kinds, tags, limit=5):
    wanted = {checked_id(tag).casefold() for tag in tags}
    require(wanted and 1 <= limit <= 50, "Specify tags and a limit from 1 to 50")
    hits = []
    for kind, key in entries(root, kinds):
        status, labels = metadata(root, kind, key)
        score = len(wanted.intersection(labels))
        if score and status not in {"STALE", "ARCHIVED", "DONE"}:
            hits.append((-score, kind, key))
    return [inspect(root, kind, key) for _, kind, key in sorted(hits)[:limit]]


def report(root, changed=False, include_archived=False):
    rows, lessons = [], {}
    for kind, key in entries(root, KINDS):
        try:
            status, _ = metadata(root, kind, key)
            if status == "ARCHIVED" and not include_archived:
                continue
            row = inspect(root, kind, key)
            if kind == "lesson":
                fields = decode(read(record_path(root, kind, key)), kind, key)[2]
                match = lessons.setdefault(lesson_key(fields), key)
                if match != key:
                    row["duplicate_of"] = match
            if not changed or row["state"] != "MATCH" or "duplicate_of" in row:
                rows.append(row)
        except (OSError, ValueError, TypeError):
            rows.append(dict(kind=kind, id=key, state="INVALID"))
    return rows


def index(root, expected="new", apply=False):
    path = local(root, ".custom-dev/index.md")
    rows = ["# Generated memory index v1", ""]
    for kind, key in entries(root, KINDS):
        status, tags = metadata(root, kind, key)
        if status != "ARCHIVED":
            rows.append(f"- {kind} {key} {status} {' '.join(tags)}")
    raw = ("\n".join(rows) + "\n").encode()
    require(len(raw) <= LIMIT, "Index too large. Use scoped lookup.")
    old = read(path) if path.exists() else None
    require(old is None or old.startswith(b"# Generated memory index v1\n"), "Private index")
    prior = digest(old) if old is not None else "new"
    if not apply:
        return dict(current=old == raw, expected=prior, entries=len(rows)-2)
    return publish(root, path, raw, expected, apply)


def unique(pairs):
    obj = dict(pairs)
    require(len(obj) == len(pairs), "Duplicate field")
    return obj


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("action", choices="init status check validate resume lessons find save archive index".split())
    parser.add_argument("--project", type=Path, default=Path.cwd())
    parser.add_argument("--kind", choices=KINDS)
    parser.add_argument("--id", "--task", dest="key")
    parser.add_argument("--tag", "--scope", dest="tags", action="append", default=[])
    parser.add_argument("--limit", type=int, default=5)
    parser.add_argument("--changed", action="store_true")
    parser.add_argument("--archived", action="store_true")
    parser.add_argument("--expect", default="new")
    parser.add_argument("--apply", action="store_true")
    opts = parser.parse_args(argv)
    require(not opts.project.is_symlink() and not opts.project.is_junction(), "Linked project")
    root = opts.project.resolve(strict=True)
    require(root.is_dir() and root.parent != root and root != Path.home().resolve(), "Invalid project")
    action, key, kind = opts.action, opts.key, opts.kind
    require(not opts.apply or action in ("init", "save", "archive", "index"), "Read-only action")
    if action == "init":
        path = local(root, ".custom-dev")
        require(not path.exists() or path.is_dir())
        if opts.apply:
            path.mkdir(exist_ok=True)
        result = dict(directory=".custom-dev", applied=opts.apply)
    elif action == "save":
        require(kind and (key or not KINDS[kind]), "Supply kind and ID")
        body = sys.stdin.buffer.read(LIMIT+1)
        require(len(body) <= LIMIT)
        result = save(root, kind, key or kind, json.loads(body.decode("utf-8-sig"), object_pairs_hook=unique),
                      opts.expect, opts.apply)
    elif action == "archive":
        result = archive(root, key, opts.expect, opts.apply)
    elif action == "index":
        result = index(root, opts.expect, opts.apply)
    elif action in ("lessons", "find"):
        result = find(root, ["lesson"] if action == "lessons" else [kind] if kind else KINDS,
                      opts.tags, opts.limit)
    elif action == "resume":
        result = inspect(root, "task", key)
        require(result["status"] not in ("ARCHIVED", "DONE"), "Task is closed")
    elif kind:
        result = inspect(root, kind, key or kind)
    else:
        require(key is None, "Supply kind with ID")
        result = report(root, opts.changed, opts.archived)
    print(json.dumps(result, ensure_ascii=True))
    if action in ("check", "validate"):
        rows = result if isinstance(result, list) else [result]
        return int(any(r["state"] not in ("MATCH", "ARCHIVED") or "duplicate_of" in r for r in rows))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, TypeError, KeyError, RecursionError):
        sys.exit("Memory operation refused. Check path, fields, evidence, duplicate, lock or revision.")
