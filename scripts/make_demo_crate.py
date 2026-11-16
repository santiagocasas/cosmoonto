"""Build the slim demo crate in demo-crate/ from the main ro-crate-metadata.json.

    python scripts/make_demo_crate.py

The main crate describes the whole repository (53 entities) and is too crowded
to show on a screen. The slim crate keeps one inference run and what is needed
to walk from a result back to its inputs:

    S_8 constraint -> inference run -> priors, configuration, data, codes, model

Entities are copied from the main crate, never retyped, so the two cannot drift
apart silently: rerun this script after editing the main crate. References to
entities that are not kept are removed. Payload files are copied next to the
slim metadata file so that the directory is a complete crate on its own.
"""
from __future__ import annotations

import copy
import json
import pathlib
import shutil

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "demo-crate"

FILES = [
    "data/euclid_wl_summary.fits",
    "data/skao_21cm_summary.fits",
    "config/class_config.ini",
    "config/priors.yaml",
    "config/sampler_config.yaml",
    "results/chains.hdf5",
    "results/posterior_summary.json",
]
CONTEXTUAL = [
    "#joint-lss-inference-run",
    "#constraint-s8-demo",
    "#s8",
    "#sigma8",
    "#omega-m",
    "#lcdm-model",
    "#joint-gaussian-likelihood",
    "#class-code",
    "#demo-mcmc-sampler",
]


def prune(value, keep: set[str]):
    """Drop {'@id': x} references to local entities that are not kept."""
    if isinstance(value, dict):
        if set(value) == {"@id"}:
            ref = value["@id"]
            local = ref.startswith("#") or not (":" in ref or ref.startswith("http"))
            return None if (local and ref not in keep) else value
        return {k: v for k, v in ((k, prune(v, keep)) for k, v in value.items()) if v is not None}
    if isinstance(value, list):
        kept = [v for v in (prune(v, keep) for v in value) if v is not None]
        return kept or None
    return value


def main() -> None:
    meta = json.loads((ROOT / "ro-crate-metadata.json").read_text())
    by_id = {e["@id"]: e for e in meta["@graph"]}
    root = copy.deepcopy(by_id["./"])
    licence = root["license"]["@id"]
    keep = {"./", "ro-crate-metadata.json", licence, *FILES, *CONTEXTUAL}

    root["name"] = "Slim demo crate: one joint weak-lensing and 21cm inference run"
    root["description"] = (
        "A cut-down view of the CosmoOnto demo crate with a single inference run, its inputs, "
        "its outputs and one resulting constraint. Payload files are placeholders."
    )
    root["hasPart"] = [{"@id": f} for f in FILES]
    root["mentions"] = [{"@id": i} for i in ("#joint-lss-inference-run", "#constraint-s8-demo")]

    graph = [copy.deepcopy(by_id["ro-crate-metadata.json"]), root]
    for eid in [licence, *CONTEXTUAL, *FILES]:
        graph.append(copy.deepcopy(by_id[eid]))
    graph = [{k: v for k, v in ((k, prune(v, keep) if k not in ("@id", "@type") else v) for k, v in e.items()) if v is not None}
             for e in graph]

    if OUT.exists():
        shutil.rmtree(OUT)
    for f in FILES:
        (OUT / f).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / f, OUT / f)
    (OUT / "ro-crate-metadata.json").write_text(
        json.dumps({"@context": meta["@context"], "@graph": graph}, indent=2, ensure_ascii=False) + "\n"
    )
    print(f"{len(graph)} entities, {len(FILES)} files -> {OUT.relative_to(ROOT)}/")


if __name__ == "__main__":
    main()
