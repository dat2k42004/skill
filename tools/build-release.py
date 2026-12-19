"""Build deterministic local profile ZIPs. Never publish or replace a different build."""
import argparse
import io
import json
import re
import sys
from zipfile import ZipFile, ZipInfo
import bindings

from validate import ROOT, assemble, catalog, digest, plain, read, require


def build(profile, omit):
    version = read(ROOT / "VERSION").decode().strip()
    require(re.fullmatch(r"\d+\.\d+\.\d+", version), "Invalid VERSION")
    compiled = bindings.compile_routes()
    sources = compiled
    payload = {"skills/" + key: data for key, data in assemble(profile, omit, compiled=compiled).items()}
    payload["NOTICE.txt"] = read(ROOT / "NOTICE.txt")
    metadata = dict(version=version, upstream_skills=bindings.inventory(), profile=profile, omitted=sorted(set(omit)),
                    bindings={k: v for k, v in sources.items() if "skills/" + k in payload},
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
    return f"custom-dev-{version}-{profile}{suffix}.zip", buf.getvalue()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profile", choices=catalog()["profiles"], help="Default builds all profiles")
    parser.add_argument("--omit", action="append", default=[], choices=catalog()["optional"])
    args = parser.parse_args()
    results = [build(p, args.omit) for p in ([args.profile] if args.profile else catalog()["profiles"])]
    output = ROOT / "dist"
    plain(output)
    output.mkdir(exist_ok=True)
    for filename, data in results:
        path = output / filename
        plain(path)
        if path.exists():
            require(path.read_bytes() == data, f"Different build exists, bump VERSION: {path}")
        else:
            with path.open("xb") as handle:
                handle.write(data)
        print(digest(data), filename)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, TypeError) as exc:
        sys.exit(f"Build failed: {exc}")
