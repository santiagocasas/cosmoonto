#!/usr/bin/env bash
# Run every job of one workstream with a local or institutional model, PAR at a time.
#   MODEL=<provider/model> PAR=4 swarm/tools/run_local.sh W1
# Jobs whose output already exists are skipped, so the script can be re-run after a crash.
# AGENT_CMD is the only line to change for another agent CLI. It gets the prompt file as $1
# and must run with the repo root as working directory, able to read files and write one file.
set -euo pipefail
W=${1:?workstream}; PAR=${PAR:-4}; MODEL=${MODEL:?set MODEL, e.g. blablador/<name>}
cd "$(git rev-parse --show-toplevel)"
LOG=swarm/out/$W/_logs; mkdir -p "$LOG"
export MODEL LOG W
run_one() {
  job=$1; item=$(basename "$job" .md)
  if [ "$W" != W2 ] && [ -f "swarm/out/$W/$item.yaml" ]; then echo "skip $item"; return; fi
  if [ "$W" = W2 ] && [ -f "$LOG/$item.done" ]; then echo "skip $item"; return; fi
  echo "start $item"
  AGENT_CMD=(opencode run --model "$MODEL" "$(cat "$job")")
  if timeout 1800 "${AGENT_CMD[@]}" >"$LOG/$item.log" 2>&1; then touch "$LOG/$item.done"; echo "done  $item";
  else echo "FAIL  $item (see $LOG/$item.log)"; fi
}
export -f run_one
ls swarm/jobs/"$W"/*.md | xargs -P "$PAR" -I{} bash -c 'run_one "$@"' _ {}
python swarm/tools/validate.py "$W"
