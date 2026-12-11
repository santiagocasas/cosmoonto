#!/usr/bin/env python3
"""Write one self-contained prompt file per task item: swarm/jobs/<W>/<item>.md

    python swarm/tools/make_jobs.py W1|W2|W3|W5
"""
from __future__ import annotations

import pathlib, sys
import yaml

ROOT = pathlib.Path(__file__).resolve().parents[2]
SWARM = ROOT / "swarm"
TOPICS = ["sn-calibrators", "geometric-anchors", "sn-samples", "bbn-prior",
          "bao-assumptions", "cmb-likelihoods", "neutrinos"]


def task(name: str) -> str:
    rules = (SWARM / "tasks/_rules.md").read_text()
    return (SWARM / f"tasks/{name}.md").read_text().replace("{{RULES}}", rules)


def corpus_ids() -> list[str]:
    return sorted(p.parent.name for p in (SWARM / "corpus").glob("*/text.txt"))


def main(w: str) -> None:
    comp = yaml.safe_load((ROOT / "kg/constraints/h0_w0wa.yaml").read_text())["analyses"]
    out = SWARM / "jobs" / w
    out.mkdir(parents=True, exist_ok=True)
    have = set(corpus_ids())
    jobs: dict[str, str] = {}
    if w == "W1":
        body = task("W1-verify")
        for a in comp:
            ax = str((a.get("source") or {}).get("arxiv", ""))
            if ax not in have:
                print(f"skip {a['id']}: paper {ax or '-'} not in corpus")
                continue
            jobs[a["id"]] = (f"{body}\n\n## Your job\n\nitem: {a['id']}\npaper text: swarm/corpus/{ax}/text.txt\n"
                             f"write: swarm/out/W1/{a['id']}.yaml\n\n```yaml\n{yaml.safe_dump(a, sort_keys=False)}```\n")
    elif w == "W2":
        body = task("W2-pairs")
        ids = "\n".join(f"- {a['id']}: {a['label']} (arXiv {(a.get('source') or {}).get('arxiv')})" for a in comp)
        for ax in sorted(have):
            jobs[ax] = (f"{body}\n\n## Your job\n\npaper text: swarm/corpus/{ax}/text.txt\n"
                        f"write files: swarm/out/W2/{ax}__<slug>.yaml (one per variant; none if the paper has no variant)\n\n"
                        f"Existing analyses:\n{ids}\n")
    elif w == "W3":
        body = task("W3-systematics")
        lst = "\n".join(f"- {a['id']} [{a['probe_class']}] datasets={a['datasets']} priors={a.get('external_priors')} "
                        f"paper=swarm/corpus/{(a.get('source') or {}).get('arxiv')}/text.txt" for a in comp)
        for t in TOPICS:
            jobs[t] = (f"{body}\n\n## Your job\n\ntopic: {t}\nwrite: swarm/out/W3/{t}.yaml\n\n"
                       f"Analyses in the compilation (read the papers relevant to your topic):\n{lst}\n")
    elif w == "W5":
        jobs["taxonomy"] = task("W5-taxonomy") + "\n\n## Your job\n\nwrite: swarm/out/W5/taxonomy.yaml\n"
    else:
        sys.exit(f"unknown workstream {w}")
    for k, v in jobs.items():
        (out / f"{k}.md").write_text(v)
    (SWARM / "out" / w).mkdir(parents=True, exist_ok=True)
    print(f"{len(jobs)} jobs in {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main(sys.argv[1])
