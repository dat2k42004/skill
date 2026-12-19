"""Count static skill text. Requires optional tiktoken, never used in installation."""
import argparse
from pathlib import Path
from zipfile import ZipFile
import tiktoken

from install import routing_rule

ROUTES = {
    "typo": [],
    "map": ["context", "context/map"],
    "plan": ["planning", "planning/slices"],
    "review": ["review", "review/diff"],
    "review-boundary": ["review", "review/diff", "review/architecture"],
    "intermittent-diagnosis": ["debugging", "debugging/intermittent"],
    "design-trace": ["design-analysis", "design-analysis/trace"],
    "fix-known-runner": ["debugging", "debugging/investigate", "testing", "testing/cycle"],
    "feature-known-runner": ["implementation", "implementation/increment", "testing", "testing/cycle"],
    "run-tests": ["testing", "testing/run"],
    "design-tests": ["testing", "testing/strategy"],
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("package", type=Path)
    parser.add_argument("--encoding", default="o200k_base")
    args = parser.parse_args()
    encoder = tiktoken.get_encoding(args.encoding)

    def count(text):
        return len(encoder.encode_ordinary(text))

    with ZipFile(args.package) as package:
        paths = [p for p in package.namelist() if p.startswith("skills/") and p.endswith(".md")]
        docs = {p: package.read(p).decode() for p in paths}
    archived = [docs.pop(p) for p in paths if "/assets/" in p]
    print("archived text excluded", len(archived), "files")
    names = sorted({p.split("/")[1] for p in docs})
    print("encoding", args.encoding, "package", args.package.name)
    headers = [v.split("\n---\n", 1)[0] + "\n---\n" for k, v in docs.items() if k.endswith("/SKILL.md")]
    print("YAML headers", sum(map(count, headers)))
    print("optional routing text", count(routing_rule("codex", names).decode()))
    print("all entry points", sum(count(v) for k, v in docs.items() if k.endswith("/SKILL.md")))
    print("all skill Markdown", sum(map(count, docs.values())))
    print("route | files | tokens")
    for label, route in ROUTES.items():
        keys = []
        for entry in route:
            name, _, ref = entry.partition("/")
            keys.append(f"skills/dev-{name}/" + (f"references/{ref}.md" if ref else "SKILL.md"))
        if all(key in docs for key in keys):
            print(label, len(keys), sum(count(docs[key]) for key in keys), sep=" | ")
        else:
            print(label, "N/A")


if __name__ == "__main__":
    main()
