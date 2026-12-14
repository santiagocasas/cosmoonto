#!/usr/bin/env bash
# Commit validated swarm outputs to the branch swarm/results and push (outbound only).
# Run on the machine that runs the agents (freyja), e.g. every 10 minutes:
#   while true; do swarm/tools/sync_results.sh; sleep 600; done
# Reviewers tick REVIEW.md on that branch from any machine; this script merges their ticks first.
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"
BR=swarm/results
WT=.swarm-results-wt
git fetch -q origin "$BR" 2>/dev/null || true
if [ ! -d "$WT" ]; then
  if git show-ref -q "refs/remotes/origin/$BR"; then git worktree add -q "$WT" "origin/$BR" -B "$BR"
  else git worktree add -q --detach "$WT" && (cd "$WT" && git checkout -q --orphan "$BR" && git rm -rqf . >/dev/null 2>&1 || true); fi
fi
cd "$WT"
git pull -q --rebase origin "$BR" 2>/dev/null || true
# ticks made elsewhere win: copy REVIEW.md back before overwriting outputs
if [ -f swarm/out/REVIEW.md ]; then cp swarm/out/REVIEW.md ../swarm/out/REVIEW.md; [ -f ../swarm/out/W1/_validation.json ] && python ../swarm/tools/review.py >/dev/null; fi
mkdir -p swarm/out
rm -rf swarm/out && mkdir -p swarm/out
(cd ../swarm/out && tar cf - --exclude=_logs --exclude=_usage.jsonl --exclude=_site .) | (cd swarm/out && tar xf -)
git add -A swarm/out
if git diff --cached --quiet; then echo "no change"; exit 0; fi
git commit -qm "swarm results $(date -u +%Y-%m-%dT%H:%MZ)"
git push -q origin "$BR" && echo "pushed $BR"
