#!/usr/bin/env python3
"""Fetch arXiv sources for every paper in the compilation (and W2 candidates) into swarm/corpus/.

    python swarm/tools/fetch_papers.py [--only 1807.06209 ...] [--force]

Writes swarm/corpus/<arxiv>/{text.txt, meta.json}. text.txt is the concatenated LaTeX of the
version recorded in h0_w0wa.yaml (or the latest, for candidates). The archive is unpacked into its
own directory and never executed. Respects arXiv's one-request-per-3-seconds guideline.
"""
from __future__ import annotations

import argparse, gzip, hashlib, io, json, pathlib, re, shutil, subprocess, sys, tarfile, time
import urllib.request
import xml.etree.ElementTree as ET

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[2]
SWARM = ROOT / "swarm"
CORPUS = SWARM / "corpus"
UA = {"User-Agent": "cosmoonto-corpus-fetch/0.1"}
ATOM = "{http://www.w3.org/2005/Atom}"


def get(url: str) -> bytes:
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=120) as r:
        data = r.read()
    time.sleep(3.1)
    return data


def wanted() -> dict[str, dict]:
    out: dict[str, dict] = {}
    comp = yaml.safe_load((ROOT / "kg/constraints/h0_w0wa.yaml").read_text())
    for a in comp["analyses"]:
        s = a.get("source") or {}
        if s.get("arxiv"):
            d = out.setdefault(str(s["arxiv"]), {"version": s.get("version"), "used_by": []})
            d["used_by"].append(a["id"])
    for cand in (SWARM / "tasks/W2-candidates.yaml", SWARM / "tasks/W2-discovered.yaml"):
        if not cand.exists():
            continue
        for c in yaml.safe_load(cand.read_text()) or []:
            out.setdefault(str(c["arxiv"]), {"version": None, "used_by": [], "expect_title": c.get("expect_title")})
    return out


def metadata(arxiv: str) -> dict:
    xml = get(f"https://export.arxiv.org/api/query?id_list={arxiv}")
    e = ET.fromstring(xml).find(f"{ATOM}entry")
    if e is None or e.find(f"{ATOM}title") is None:
        return {}
    title = " ".join(e.find(f"{ATOM}title").text.split())
    authors = [a.find(f"{ATOM}name").text for a in e.findall(f"{ATOM}author")]
    latest = e.find(f"{ATOM}id").text.rsplit("/", 1)[-1]
    return {"title": title, "first_author": authors[0] if authors else None, "latest_id": latest}


def unpack(blob: bytes, dest: pathlib.Path) -> str:
    """Return concatenated .tex (or pdftotext output) from an arXiv e-print blob."""
    if dest.exists():
        shutil.rmtree(dest)
    dest.mkdir(parents=True)
    raw = blob
    if blob[:2] == b"\x1f\x8b":
        raw = gzip.decompress(blob)
    if raw[:4] == b"%PDF":
        (dest / "paper.pdf").write_bytes(raw)
        if shutil.which("pdftotext"):
            subprocess.run(["pdftotext", "-layout", str(dest / "paper.pdf"), str(dest / "paper.txt")], check=False)
            p = dest / "paper.txt"
            return p.read_text(errors="replace") if p.exists() else ""
        return ""
    try:
        with tarfile.open(fileobj=io.BytesIO(raw)) as tf:
            tf.extractall(dest, filter="data")
        texs = sorted(dest.rglob("*.tex"))
        # main file first: the one with \documentclass
        texs.sort(key=lambda p: (b"\\documentclass" not in p.read_bytes(), str(p)))
        return "\n\n".join(f"%%%% FILE {p.relative_to(dest)}\n" + p.read_text(errors="replace") for p in texs)
    except tarfile.ReadError:
        return raw.decode(errors="replace")  # single .tex file, gzipped


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", nargs="*")
    ap.add_argument("--force", action="store_true")
    args = ap.parse_args()
    papers = wanted()
    if args.only:
        papers = {k: v for k, v in papers.items() if k in args.only}
    ok = bad = 0
    for arxiv, info in sorted(papers.items()):
        out = CORPUS / arxiv
        if (out / "text.txt").exists() and not args.force:
            ok += 1
            continue
        try:
            meta = metadata(arxiv)
            exp = info.get("expect_title")
            if not meta or (exp and exp.lower() not in meta["title"].lower()):
                print(f"DROP {arxiv}: title check failed ({meta.get('title')!r} vs {exp!r})")
                bad += 1
                continue
            ver = info.get("version") or ""
            blob = get(f"https://arxiv.org/e-print/{arxiv}{ver}")
            text = unpack(blob, out / "src")
            out.mkdir(parents=True, exist_ok=True)
            (out / "text.txt").write_text(text)
            meta.update(arxiv=arxiv, version=ver or meta.get("latest_id", "").replace(arxiv, ""),
                        used_by=info["used_by"], sha256=hashlib.sha256(blob).hexdigest(),
                        fetched=time.strftime("%Y-%m-%dT%H:%M:%S%z"), chars=len(text))
            (out / "meta.json").write_text(json.dumps(meta, indent=2))
            print(f"OK   {arxiv}{ver} {len(text):>8} chars  {meta['title'][:70]}")
            ok += 1
        except Exception as e:  # keep going; report at the end
            print(f"FAIL {arxiv}: {e}")
            bad += 1
    print(f"{ok} papers ready, {bad} failed or dropped")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
