"""Offline consistency check of ro-crate-metadata.json against the files on disk.

    python scripts/check_crate.py            # human-readable report, exit 1 on errors
    python scripts/check_crate.py --zip crate.zip   # also write an importable zip (tracked files only)
    python scripts/check_crate.py --crate demo-crate --zip demo.zip   # the slim demo crate

Needs no network. It does not replace `rocrate-validator` or NovaCrate's own
validation; it checks the things those tools cannot know about this repository:

  ERROR  a file listed in the crate does not exist
  ERROR  a File entity is not reachable from the root via hasPart
  ERROR  a hasPart entry has no entity in @graph
  ERROR  an @id reference points to an entity that is not in @graph
  ERROR  a prefixed property (for example prov:used) uses a prefix the inline context does not declare
  WARN   declared contentSize differs from the size on disk
  WARN   payload under data/, config/ or results/ is smaller than 1 kB (placeholder)
  WARN   description still says "dummy"
"""
from __future__ import annotations

import argparse
import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAYLOAD_DIRS = ("data/", "config/", "results/")
def types(e: dict) -> list[str]:
    t = e.get("@type", [])
    return t if isinstance(t, list) else [t]


def refs(value):
    """Yield every {'@id': ...} reference inside a property value."""
    if isinstance(value, dict):
        if set(value) == {"@id"}:
            yield value["@id"]
        else:
            for v in value.values():
                yield from refs(v)
    elif isinstance(value, list):
        for v in value:
            yield from refs(v)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--zip", type=pathlib.Path, help="write a zip of the tracked files for import into NovaCrate")
    ap.add_argument("--crate", default=".", help="crate directory relative to the repository root (default: the repository itself)")
    args = ap.parse_args()
    crate = (ROOT / args.crate).resolve()

    meta = json.loads((crate / "ro-crate-metadata.json").read_text())
    graph = meta["@graph"]
    by_id = {e["@id"]: e for e in graph}
    ctx = meta["@context"]
    inline = next((c for c in (ctx if isinstance(ctx, list) else [ctx]) if isinstance(c, dict)), {})
    prefixes = {k for k, v in inline.items() if isinstance(v, str) and v.endswith(("#", "/"))}

    errors, warnings = [], []
    root = by_id.get("./")
    if root is None:
        print("ERROR  no root entity './'")
        return 1
    parts = [p["@id"] for p in root.get("hasPart", [])]

    for pid in parts:
        if pid not in by_id:
            errors.append(f"hasPart entry without entity: {pid}")

    for e in graph:
        eid = e["@id"]
        is_file = "File" in types(e)
        if is_file:
            path = crate / eid
            if eid not in parts:
                errors.append(f"File entity not in root hasPart: {eid}")
            if not path.exists():
                errors.append(f"file missing on disk: {eid}")
                continue
            size = path.stat().st_size
            declared = str(e.get("contentSize", "")).split()
            if declared and declared[0].isdigit() and int(declared[0]) != size:
                warnings.append(f"contentSize says {declared[0]} bytes, file is {size} bytes: {eid}")
            if eid.startswith(PAYLOAD_DIRS) and size < 1024:
                warnings.append(f"placeholder payload ({size} bytes): {eid}")
        if "dummy" in str(e.get("description", "")).lower():
            warnings.append(f'description says "dummy": {eid}')
        for key, value in e.items():
            if ":" in key and not key.startswith("@") and key.split(":")[0] not in prefixes:
                errors.append(f"prefix not declared in the inline context: {key} (on {eid})")
            if key in ("@id", "@type"):
                continue
            for r in refs(value):
                local = r.startswith("#") or not (":" in r or r.startswith("http"))
                if local and r not in by_id:
                    errors.append(f"dangling reference {r} (from {eid}.{key})")

    n_files = sum("File" in types(e) for e in graph)
    print(f"{len(graph)} entities, {n_files} files, {len(parts)} hasPart entries")
    for w in warnings:
        print("WARN  ", w)
    for err in sorted(set(errors)):
        print("ERROR ", err)
    print(f"{len(set(errors))} errors, {len(warnings)} warnings")

    if args.zip:
        tree = "HEAD" if crate == ROOT else f"HEAD:{crate.relative_to(ROOT).as_posix()}"
        subprocess.run(["git", "-C", str(ROOT), "archive", "--format=zip", "-o", str(args.zip.resolve()), tree], check=True)
        print(f"wrote {args.zip} (tracked files at HEAD; commit first if you changed the crate)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
