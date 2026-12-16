#!/usr/bin/env python3
"""Find candidate papers for W2/W3 with OpenAlex (CC0 metadata), instead of arXiv ids from memory.

    python swarm/tools/discover_openalex.py                       # citers of the compilation papers
    python swarm/tools/discover_openalex.py --search "H0 robustness Cepheid TRGB"   # free search
    python swarm/tools/discover_openalex.py --top 60 --since 2022-01-01

Method: resolve every paper of kg/constraints/h0_w0wa.yaml in OpenAlex (journal DOI, then the
arXiv DOI 10.48550/arXiv.<id>), list the works that cite it and match the topic filter, and rank
candidates by how many compilation papers they cite (a paper citing SH0ES, Planck and DESI is
likely a re-analysis), then by citation count. Only works with an arXiv id are kept, because the
validator needs the LaTeX source.

Writes swarm/tasks/W2-discovered.yaml. fetch_papers.py reads it, checks each title against
arXiv, and fetches the source. Optional env: OPENALEX_API_KEY (higher limits), OPENALEX_MAILTO.
"""
from __future__ import annotations

import argparse, json, os, pathlib, re, sys, time, urllib.parse, urllib.request
from collections import defaultdict

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[2]
API = "https://api.openalex.org"
SELECT = "id,doi,title,publication_year,ids,locations,cited_by_count,authorships"
TOPIC = ('"Hubble constant" OR H0 OR "dark energy" OR w0wa OR "distance ladder" OR '
         '"baryon acoustic" OR "Type Ia supernovae" OR "sound horizon"')
ARXIV_RE = re.compile(r"arxiv\.org/(?:abs|pdf)/(\d{4}\.\d{4,5})|10\.48550/arxiv\.(\d{4}\.\d{4,5})", re.I)


def call(path: str, **params) -> dict:
    if os.environ.get("OPENALEX_API_KEY"):
        params["api_key"] = os.environ["OPENALEX_API_KEY"]
    if os.environ.get("OPENALEX_MAILTO"):
        params["mailto"] = os.environ["OPENALEX_MAILTO"]
    url = f"{API}/{path}" + ("?" + urllib.parse.urlencode(params) if params else "")
    for attempt in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "cosmoonto-discovery/0.1"}), timeout=60) as r:
                time.sleep(0.15)
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return {}
            time.sleep(2 ** attempt)
    raise RuntimeError(f"OpenAlex failed: {url}")


def arxiv_of(work: dict) -> str | None:
    blobs = [work.get("doi") or ""] + [json.dumps(work.get("ids", {}))]
    blobs += [(l or {}).get("landing_page_url") or "" for l in work.get("locations") or []]
    blobs += [(l or {}).get("pdf_url") or "" for l in work.get("locations") or []]
    for b in blobs:
        m = ARXIV_RE.search(b)
        if m:
            return m.group(1) or m.group(2)
    return None


def resolve(src: dict) -> dict:
    for doi in (src.get("doi"), f"10.48550/arXiv.{src.get('arxiv')}" if src.get("arxiv") else None):
        if doi:
            w = call(f"works/doi:{doi}", select=SELECT)
            if w.get("id"):
                return w
    return {}


def summarise(w: dict) -> dict:
    au = w.get("authorships") or []
    return {"title": " ".join((w.get("title") or "").split()), "year": w.get("publication_year"),
            "first_author": ((au[0].get("author") or {}).get("display_name") if au else None),
            "openalex": w.get("id"), "doi": w.get("doi"), "cited_by_count": w.get("cited_by_count")}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--search", help="free-text search instead of citation discovery")
    ap.add_argument("--since", default="2021-01-01")
    ap.add_argument("--top", type=int, default=40)
    ap.add_argument("--per-seed", type=int, default=200, help="max citing works read per seed paper")
    ap.add_argument("-o", "--out", default=str(ROOT / "swarm/tasks/W2-discovered.yaml"))
    a = ap.parse_args()

    comp = yaml.safe_load((ROOT / "kg/constraints/h0_w0wa.yaml").read_text())["analyses"]
    seeds: dict[str, dict] = {}
    for an in comp:
        s = an.get("source") or {}
        if s.get("arxiv"):
            seeds.setdefault(str(s["arxiv"]), {"src": s, "ids": []})["ids"].append(an["id"])
    known = set(seeds)

    cites: dict[str, set] = defaultdict(set)
    works: dict[str, dict] = {}
    if a.search:
        page = call("works", search=a.search, filter=f"from_publication_date:{a.since}",
                    select=SELECT, per_page=100, sort="relevance_score:desc")
        for w in page.get("results", []):
            ax = arxiv_of(w)
            if ax and ax not in known:
                works[ax] = w
    else:
        for ax, seed in sorted(seeds.items()):
            w0 = resolve(seed["src"])
            if not w0:
                print(f"  not in OpenAlex: {ax}")
                continue
            wid = w0["id"].rsplit("/", 1)[-1]
            cursor, n = "*", 0
            while cursor and n < a.per_seed:
                page = call("works", filter=f"cites:{wid},from_publication_date:{a.since},title_and_abstract.search:{TOPIC}",
                            select=SELECT, per_page=100, cursor=cursor)
                for w in page.get("results", []):
                    c = arxiv_of(w)
                    if c and c not in known:
                        works[c] = w
                        cites[c].add(ax)
                n += len(page.get("results", []))
                cursor = (page.get("meta") or {}).get("next_cursor") if page.get("results") else None
            print(f"  {ax}: {n} citing works read")

    ranked = sorted(works, key=lambda c: (-len(cites[c]), -(works[c].get("cited_by_count") or 0)))[: a.top]
    out = []
    for c in ranked:
        s = summarise(works[c])
        out.append({"arxiv": c, "expect_title": s["title"], "status": "DISCOVERED",
                    "why": (f"cites {len(cites[c])} compilation papers: {sorted(cites[c])}" if cites[c]
                            else f"search: {a.search}"), **{k: v for k, v in s.items() if k != "title"}})
    pathlib.Path(a.out).write_text("# Written by discover_openalex.py; titles are re-checked against arXiv on fetch.\n"
                                   + yaml.safe_dump(out, sort_keys=False, allow_unicode=True))
    dest = pathlib.Path(a.out).resolve()
    print(f"{len(out)} candidates -> {dest.relative_to(ROOT) if dest.is_relative_to(ROOT) else dest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
