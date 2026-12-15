"""Quick look at the hand-transcribed constraint compilation.

Validates the YAML, then prints pairwise Gaussian tensions for one parameter,
optionally filtered by assumption. This is a throwaway precursor of the
SPARQL-driven demo: same question, no graph yet.

    python kg/constraints/quicklook.py                      # all H0 rows
    python kg/constraints/quicklook.py --model flat-LCDM
    python kg/constraints/quicklook.py --exclude-dataset desi-dr2-bao
    python kg/constraints/quicklook.py --independent        # drop rows that depend on others
"""
from __future__ import annotations

import argparse
import itertools
import math
import pathlib

import yaml

HERE = pathlib.Path(__file__).parent
REQUIRED = ["id", "label", "probe_class", "source", "datasets", "model", "constraints", "to_verify"]


def total_errors(c: dict) -> tuple[float, float]:
    """Return (err_plus, err_minus); stat/sys/other terms are added in quadrature."""
    if "err_stat" in c:
        e = math.sqrt(sum(c.get(k, 0.0) ** 2 for k in ("err_stat", "err_sys", "err_other")))
        return e, e
    return c["err_plus"], c["err_minus"]


def load(path: pathlib.Path) -> list[dict]:
    data = yaml.safe_load(path.read_text())
    ids = set()
    for a in data["analyses"]:
        missing = [k for k in REQUIRED if k not in a]
        if missing:
            raise ValueError(f"{a.get('id', '?')}: missing {missing}")
        if a["id"] in ids:
            raise ValueError(f"duplicate id {a['id']}")
        ids.add(a["id"])
        if "arxiv" not in a["source"]:
            raise ValueError(f"{a['id']}: no arXiv id")
    for a in data["analyses"]:
        for dep in a.get("depends_on", []):
            if dep not in ids:
                raise ValueError(f"{a['id']}: depends_on unknown id {dep}")
    return data["analyses"]


def n_sigma(a: dict, b: dict) -> float:
    """1D Gaussian tension using the error of each measurement that faces the other."""
    (va, (ap, am)), (vb, (bp, bm)) = a["_c"], b["_c"]
    if va < vb:
        return (vb - va) / math.hypot(ap, bm)
    return (va - vb) / math.hypot(am, bp)


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--file", default=HERE / "h0_w0wa.yaml", type=pathlib.Path)
    p.add_argument("--parameter", default="H0")
    p.add_argument("--model")
    p.add_argument("--exclude-dataset", action="append", default=[])
    p.add_argument("--independent", action="store_true", help="drop analyses with depends_on")
    p.add_argument("--min-sigma", type=float, default=2.0)
    args = p.parse_args()

    analyses = load(args.file)
    unverified = sum(bool(a["to_verify"]) for a in analyses)
    print(f"{len(analyses)} analyses loaded, {unverified} with unverified fields\n")

    rows = []
    for a in analyses:
        if args.model and a["model"] != args.model:
            continue
        if any(d in a["datasets"] for d in args.exclude_dataset):
            continue
        if args.independent and a.get("depends_on"):
            continue
        for c in a["constraints"]:
            if c["parameter"] == args.parameter and c["value"] is not None:
                rows.append({**a, "_c": (c["value"], total_errors(c))})

    rows.sort(key=lambda r: r["_c"][0])
    for r in rows:
        v, (ep, em) = r["_c"]
        flag = "" if not r["to_verify"] else "  [unverified fields]"
        print(f"{v:8.2f} +{ep:.2f} -{em:.2f}  {r['label']}  ({r['model']}){flag}")

    print(f"\nPairs with tension >= {args.min_sigma} sigma (1D Gaussian, no shared-data correction):")
    for a, b in itertools.combinations(rows, 2):
        shared = sorted(set(a["datasets"]) & set(b["datasets"]))
        s = n_sigma(a, b)
        if s >= args.min_sigma:
            note = f"  SHARED DATA: {', '.join(shared)}" if shared else ""
            print(f"  {s:4.1f}  {a['label']}  vs  {b['label']}{note}")


if __name__ == "__main__":
    main()
