#!/usr/bin/env python3
"""Publish swarm progress to a GitHub Pages site by pushing a snapshot every few minutes.

    python swarm/tools/publish_status.py --repo-dir ~/my-pages-site --subdir swarm --interval 300
    python swarm/tools/publish_status.py --repo-dir ~/my-pages-site --once --no-push   # build only

--repo-dir is a local clone of the repository that serves the Pages site (with push access, e.g. a
deploy key on the VPS). Each round writes <subdir>/status.json and <subdir>/index.html, commits only
if they changed, and pushes. The site then updates about a minute later.

What is published (and nothing else):
  * per workstream: jobs, done, failed, files validated, files passing, model name, last update
  * counts of claims by validator status
  * rows Santiago ticked [x] in swarm/out/REVIEW.md: field, value, validator status, location in paper
  * token totals per backend
Never published: agent replies, logs, unreviewed values, quotes, environment variables, keys.
A scrub step aborts the round if any configured key value or key-like string appears in the output.
"""
from __future__ import annotations

import argparse, html, json, os, pathlib, re, subprocess, sys, time
from collections import Counter, defaultdict
import yaml

ROOT = pathlib.Path(__file__).resolve().parents[2]
SWARM = ROOT / "swarm"
OUT = SWARM / "out"  # replaced by --out-dir (e.g. a checkout of the swarm/results branch)
CFG = yaml.safe_load((SWARM / "models.yaml").read_text())
WS = {"W1": "Check compilation rows against papers", "W2": "Find same-data pairs",
      "W3": "Systematics catalogue", "W4": "Ontology checks", "W5": "Inference taxonomy"}


def ticked() -> dict[str, list[dict]]:
    p = OUT / "REVIEW.md"
    res: dict[str, list[dict]] = defaultdict(list)
    if not p.exists():
        return res
    section, item = None, None
    for line in p.read_text().splitlines():
        if line.startswith("## W"):
            section = line[3:5]
        elif line.startswith("### "):
            item = line[4:].split(" (")[0].strip()
        elif re.match(r"\|\s*\[[xX]\]\s*\|", line):
            cells = [c.strip().strip("`") for c in line.strip("|").split("|")]
            if section == "W1" and len(cells) >= 6:
                res["W1"].append({"analysis": item, "field": cells[1], "value": cells[3].replace(" **differs**", ""),
                                  "changed": "**differs**" in cells[3], "status": cells[4], "where": cells[5]})
            elif section == "W2" and len(cells) >= 6:
                res["W2"].append({"analysis": cells[1], "pairs_with": cells[2], "differs_in": cells[3],
                                  "shift": cells[4], "status": cells[5]})
        elif section == "W3" and re.match(r"- \[[xX]\] ", line):
            res["W3"].append({"topic": item, "entry": re.sub(r"^- \[[xX]\] ", "", line).replace("**", "")})
    return res


def snapshot() -> dict:
    st = json.loads((OUT / "_status.json").read_text()) if (OUT / "_status.json").exists() else {}
    ws = {}
    for w, title in WS.items():
        v = OUT / w / "_validation.json"
        rep = json.loads(v.read_text()) if v.exists() else {}
        claims = Counter(c["status"] for r in rep.values() for c in r.get("claims", []))
        jobs = len(list((SWARM / "jobs" / w).glob("*.md"))) if (SWARM / "jobs" / w).exists() else None
        s = st.get(w, {})
        default = "not started"
        if w == "W4" and (OUT / "W4/report.md").exists():
            default = "done (report in repo)"
        ws[w] = {"title": title, "state": s.get("state", default),
                 "model": f"{s['backend']}/{s['model']}" if s.get("model") else None,
                 "jobs": s.get("jobs", jobs), "done": s.get("done"), "failed": s.get("failed"),
                 "files_validated": len(rep), "files_passing": sum(bool(r.get("pass")) for r in rep.values()),
                 "claims_by_status": dict(claims), "updated": s.get("updated")}
    tokens = defaultdict(lambda: {"input": 0, "output": 0, "calls": 0})
    if (OUT / "_usage.jsonl").exists():
        for line in (OUT / "_usage.jsonl").read_text().splitlines():
            u = json.loads(line)
            t = tokens[u["backend"]]
            t["input"] += u.get("input_tokens") or 0
            t["output"] += u.get("output_tokens") or 0
            t["calls"] += 1
    return {"generated": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "workstreams": ws, "reviewed": ticked(),
            "tokens": dict(tokens)}


def scrub(text: str) -> None:
    secrets = [os.environ.get(b["key_env"], "") for b in CFG["backends"].values()]
    secrets += [os.environ.get(k, "") for k in ("ANTHROPIC_AUTH_TOKEN", "GITHUB_TOKEN", "GH_TOKEN")]
    for s in secrets:
        if s and len(s) >= 8 and s in text:
            raise SystemExit("ABORT: a configured key appears in the page; nothing published")
    if re.search(r"\bsk-[A-Za-z0-9_-]{16,}|\bgh[pousr]_[A-Za-z0-9]{20,}|\bglpat-[A-Za-z0-9_-]{16,}", text):
        raise SystemExit("ABORT: key-like string in the page; nothing published")


def render(s: dict) -> str:
    e = html.escape
    rows = []
    for w, d in s["workstreams"].items():
        done = f"{d['done'] or 0} / {d['jobs']}" if d["jobs"] else "n/a"
        ok = d["claims_by_status"].get("OK", 0) + d["claims_by_status"].get("NULL_STATED", 0)
        tot = sum(d["claims_by_status"].values())
        rows.append(f"<tr><td><b>{w}</b> {e(d['title'])}</td><td>{e(str(d['state']))}</td><td>{e(d['model'] or '')}</td>"
                    f"<td>{done}</td><td>{d['failed'] or 0}</td><td>{d['files_passing']} / {d['files_validated']}</td>"
                    f"<td>{ok} / {tot}</td><td>{e((d['updated'] or '')[:16].replace('T', ' '))}</td></tr>")
    rev = []
    for r in s["reviewed"].get("W1", []):
        rev.append(f"<tr><td>{e(r['analysis'] or '')}</td><td>{e(r['field'])}</td><td>{e(r['value'])}"
                   f"{' (corrected)' if r['changed'] else ''}</td><td>{e(r['where'])}</td></tr>")
    pairs = [f"<tr><td>{e(r['analysis'])}</td><td>{e(r['pairs_with'])}</td><td>{e(r['differs_in'])}</td><td>{e(r['shift'])}</td></tr>"
             for r in s["reviewed"].get("W2", [])]
    syst = [f"<li><b>{e(r['topic'] or '')}</b>: {e(r['entry'])}</li>" for r in s["reviewed"].get("W3", [])]
    tok = ", ".join(f"{e(b)}: {t['calls']} calls, {t['input'] + t['output']:,} tokens" for b, t in s["tokens"].items()) or "none yet"
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="refresh" content="60"><title>CosmoOnto agent swarm: live status</title>
<style>body{{font:15px/1.5 system-ui,sans-serif;max-width:980px;margin:2rem auto;padding:0 1rem;color:#1d2330}}
table{{border-collapse:collapse;width:100%;margin:.5rem 0 1.5rem}}td,th{{border-bottom:1px solid #dde2ea;padding:.35rem .5rem;text-align:left;vertical-align:top}}
th{{font-weight:600;background:#f4f6fa}}.note{{background:#fff7e0;border-left:4px solid #e0a800;padding:.6rem .8rem}}
small{{color:#5b6478}}</style></head><body>
<h1>CosmoOnto agent swarm</h1>
<p>Agents read cosmology papers and check the H0 and w0-wa compilation behind the CosmoGold talk.
Snapshot of {e(s['generated'][:16].replace('T', ' '))}; this page refreshes every minute.</p>
<p class="note">Counts below include unreviewed agent work. A number appears in the tables further down only after
a deterministic check (the quote is found word for word in the paper and contains the value) <b>and</b> a human review.</p>
<h2>Progress</h2>
<table><tr><th>Workstream</th><th>State</th><th>Model</th><th>Jobs done</th><th>Failed</th><th>Files passing checks</th><th>Claims passing checks</th><th>Updated</th></tr>
{''.join(rows)}</table>
<h2>Reviewed corrections and confirmations ({len(rev)})</h2>
{'<table><tr><th>Analysis</th><th>Field</th><th>Value</th><th>Where in the paper</th></tr>' + ''.join(rev) + '</table>' if rev else '<p>None reviewed yet.</p>'}
<h2>Reviewed same-data pairs ({len(pairs)})</h2>
{'<table><tr><th>Analysis</th><th>Pairs with</th><th>One choice changed</th><th>Shift</th></tr>' + ''.join(pairs) + '</table>' if pairs else '<p>None reviewed yet.</p>'}
<h2>Reviewed systematics ({len(syst)})</h2>
{'<ul>' + ''.join(syst) + '</ul>' if syst else '<p>None reviewed yet.</p>'}
<p><small>Model use: {tok}. Machine-readable: <a href="status.json">status.json</a>.</small></p>
</body></html>
"""


def round_(repo: pathlib.Path | None, subdir: str, push: bool) -> str:
    s = snapshot()
    js, page = json.dumps(s, indent=1), render(s)
    scrub(js + page)
    dest = (repo / subdir) if repo else (OUT / "_site")
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "status.json").write_text(js)
    (dest / "index.html").write_text(page)
    if not repo:
        return f"built {dest}"
    git = ["git", "-C", str(repo)]
    subprocess.run(git + ["add", subdir], check=True)
    if subprocess.run(git + ["diff", "--cached", "--quiet"]).returncode == 0:
        return "no change"
    # status.json carries a timestamp; skip commits where only the timestamp moved
    diff = subprocess.run(git + ["diff", "--cached", "-U0"], capture_output=True, text=True).stdout
    changed = [l for l in diff.splitlines() if l[:1] in "+-" and not l.startswith(("+++", "---"))
               and "generated" not in l and "Snapshot of" not in l]
    if not changed:
        subprocess.run(git + ["reset", "-q", subdir])
        return "only timestamp changed"
    subprocess.run(git + ["commit", "-qm", f"swarm status {s['generated'][:16]}"], check=True)
    if push:
        subprocess.run(git + ["pull", "-q", "--rebase"], check=False)
        subprocess.run(git + ["push", "-q"], check=True)
        return "pushed"
    return "committed"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo-dir", type=pathlib.Path, help="local clone of the Pages repository")
    ap.add_argument("--subdir", default="swarm")
    ap.add_argument("--interval", type=int, default=300, help="seconds between rounds")
    ap.add_argument("--once", action="store_true")
    ap.add_argument("--no-push", action="store_true")
    ap.add_argument("--out-dir", type=pathlib.Path, help="swarm/out to read (default: this checkout's)")
    ap.add_argument("--results-branch", help="read outputs from this branch (e.g. swarm/results), fetched each round")
    a = ap.parse_args()
    global OUT
    if a.out_dir:
        OUT = a.out_dir.resolve()
    while True:
        if a.results_branch:
            wt = ROOT / ".swarm-publish-wt"
            subprocess.run(["git", "-C", str(ROOT), "fetch", "-q", "origin", a.results_branch], check=False)
            if not wt.exists():
                subprocess.run(["git", "-C", str(ROOT), "worktree", "add", "-q", "--detach", str(wt),
                                f"origin/{a.results_branch}"], check=True)
            subprocess.run(["git", "-C", str(wt), "checkout", "-q", "--detach", f"origin/{a.results_branch}"], check=True)
            OUT = wt / "swarm/out"
        else:
            subprocess.run([sys.executable, str(SWARM / "tools/review.py")], capture_output=True)
        try:
            print(time.strftime("%H:%M"), round_(a.repo_dir, a.subdir, not a.no_push), flush=True)
        except subprocess.CalledProcessError as err:
            print(time.strftime("%H:%M"), "git failed:", err, flush=True)
        if a.once:
            return 0
        time.sleep(a.interval)


if __name__ == "__main__":
    sys.exit(main())
