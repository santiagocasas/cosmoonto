# CosmoOnto swarm: one week to CosmoGold (Fri 18 Dec 2026, 11:20)

A bounded, time-boxed set of agents. Every workstream ends in a file that
feeds a named slide of `docs/TALK.md`. Agents propose; a deterministic
validator checks; Santiago accepts. Nothing an agent writes goes into
`kg/constraints/h0_w0wa.yaml` without passing `tools/validate.py` and a
human tick in `out/REVIEW.md`.

## The gap this week has to close

Measured on 11 Dec from `kg/constraints/h0_w0wa.yaml`:

| What the talk needs (TALK.md) | Now | Target by Tue 15 Dec |
|---|---|---|
| Rows checked against the paper (slides 5, 7, 8, 9) | 2 of 29 analyses fully checked; 65 open `to_verify` items | 0 open items on rows used on slides |
| Same-data pairs differing in one recorded choice (slides 7, 8) | 3 strict pairs, 9 near-pairs | 10 to 15 strict pairs |
| SN data-product decision (slide 5) | open | decided, with the systematics table behind it |
| Ontology consistency (backup) | `inTensionWith` bug: 3 self-tensions on the prototype KG after OWL-RL | decision taken, checks green |

## Workstreams

| ID | Task file | Runs on | Output | Feeds |
|---|---|---|---|---|
| W1 | `tasks/W1-verify.md` | local models (many small agents, one per paper) | `out/W1/<analysis_id>.yaml` claims with verbatim quotes | slides 5, 7, 8, 9 |
| W2 | `tasks/W2-pairs.md` | local models, one per candidate paper | `out/W2/<slug>.yaml` new analyses that pair with existing rows | slides 7, 8 |
| W3 | `tasks/W3-systematics.md` | local models + one strong model to merge | `out/W3/<topic>.yaml` systematics catalogue (calibrators, SN anchors, BAO/BBN/CMB choices) | slide 5 decision, slide 8, backup |
| W4 | `tools/check_ontology.py` | cloud (Claude), deterministic | `out/W4/report.md` | backup slide, paper |
| W5 | `tasks/W5-taxonomy.md` | local models, stretch goal | `out/W5/taxonomy.yaml` | one backup slide, paper |

Recommended cut if time is short: W1 and W2 first (they decide slides 7 to 9),
W3 only for the SN and calibrator topics, W5 after the talk.

## Calendar and checkpoints (Berlin time)

| When | What |
|---|---|
| Fri 11 Dec evening | Discover candidates (OpenAlex), fetch corpus (arXiv), start W1 overnight |
| Sat 12 Dec evening | W1 validated; start W2 and W3 |
| **Sun 13 Dec, checkpoint A** | Santiago reviews W1 in `out/REVIEW.md`; go/no-go on agent recording for the talk |
| Mon 14 Dec | W2/W3 validated; merge accepted rows; rebuild graph and explorer |
| **Tue 15 Dec, checkpoint B: data freeze** | No new rows after this. Floor number and pair table final |
| Wed 16 to Thu 17 Dec | Slides, recorded fallback, rehearsal. Swarm off |

## Rules every agent gets (also repeated in each task file)

1. Never write a number you did not read in the paper text under `corpus/<arxiv>/text.txt`.
2. Every claim carries `source.arxiv`, `source.version`, `loc` (table, equation, section) and a
   `quote` copied verbatim from `text.txt` (LaTeX as it appears, up to 300 characters) that
   contains the value.
3. If the paper does not say it, write `value: null` with `note: "not stated"`. That is a
   valid and useful result.
4. Do not edit anything outside `swarm/out/<your workstream>/`.
5. One output file per task item; overwrite only your own file.

## Output format (shared by W1 to W3)

```yaml
agent: {name: w1-planck2018-base, model: "<provider/model as configured>", started: "2026-12-11T22:10:00+01:00"}
task: W1
item: planck2018-base            # analysis id, or new:<slug> for W2
claims:
  - field: constraints.H0.value  # dotted path in the h0_w0wa.yaml schema
    value: 67.36
    source: {arxiv: "1807.06209", version: v4}
    loc: "Table 2, column 'TT,TE,EE+lowE+lensing'"
    quote: 'H_0 & 67.36\pm0.54'    # single quotes or a |- block: LaTeX backslashes break double-quoted YAML
    confidence: high             # high | medium | low
    note: ""
```

## Hybrid W1: DESI pilot, then the compilation

From the repository root with the corpus fetched and `BLABLADOR_API_KEY` set:

```bash
uv run --no-project --with openai --with pyyaml python swarm/tools/w1.py pilot --clef
python swarm/tools/w1.py status
```

Inspect `swarm/out/REVIEW.md` for the DESI DR2 BBN, BBN + θ*, and full CMB
flat ΛCDM rows. Check the dataset and model block, not just the number.
Then run these in sequence:

```bash
uv run --no-project --with openai --with pyyaml python swarm/tools/w1.py batch --clef
python swarm/tools/w1.py verify
```

Start with one pending analysis before scaling up:

```bash
SWARM_MODEL_W1=blablador:alias-large uv run --no-project --with openai --with pyyaml python swarm/tools/w1.py batch --item planck2018-base
```

W1 defaults to one worker (`--par N`). Direct Blablador extraction streams
responses, reports progress every 20 seconds and spaces starts by the external
model limit plus one second of headroom. The gate covers one process, not other
clients sharing the key or the agent's internal OpenCode requests. A 429 pauses
all extraction workers for at least 121 seconds (longer if Retry-After requires)
before one retry. Two consecutive request failures or an authentication or
configuration error stop new dispatches. Check `_logs/<id>/<attempt>/error-*.txt`
for HTTP status and available diagnostic IDs. Rerun after resolving the error
and respecting the cooldown; unfinished requests remain pending.

Direct `alias-large` extraction disables Qwen thinking to reserve the generation
budget for YAML. A length-limited response stays under `_logs/<id>/<attempt>/`
as `reply.partial.md` with `usage.json`; it never becomes a review proposal.

`--clef`
asks the external router once per invocation (set `CLEF_ROUTER` to its
Python file); failure falls back to `models.yaml`. `SWARM_MODEL_W1=backend:model`
overrides both. `verify` launches one read-only OpenCode session at a time
for flagged proposals with the full paper available for search. Override
`blablador/alias-kimi-k3-1m` with `--verifier provider/model`. Run `verify`
after just the pilot to test the agent before scaling up.

`--dry-run` previews work offline. Rerun after interruption: matching
proposals are skipped, failed calls remain pending, and `verify --retry`
revisits still-flagged verifier results. Do not run competing W1 writers.
Each attempt has a directory under `swarm/out/W1/_logs/<id>/`. Both stages
rebuild validation and review. A pass checks evidence and coverage, not
scientific correctness. Review flags and quotes before ticking; no automatic
changes are made to the compilation.

## How to run

On the laptop (arXiv is reachable there; the cloud session currently is not):

```bash
uv pip install pyyaml rdflib owlrl pyshacl          # or: pip install ...
python swarm/tools/discover_openalex.py              # W2/W3 candidates from OpenAlex: papers citing the compilation
python swarm/tools/fetch_papers.py                   # arXiv sources -> swarm/corpus/ (gitignored), titles re-checked
python swarm/tools/make_jobs.py W1                   # one prompt file per item in swarm/jobs/W1/
MODEL=blablador/<model> PAR=4 swarm/tools/run_local.sh W1   # see the script header for the agent CLI
python swarm/tools/validate.py W1                    # writes out/W1/_validation.md
python swarm/tools/validate.py reviews               # line-numbered out/*-review.yaml against the corpus
python swarm/tools/validate.py source-lines          # source_lines quotes in kg/constraints/h0_w0wa.yaml against the corpus
python swarm/tools/review.py                         # writes out/REVIEW.md for the human pass
```

`run_local.sh` assumes OpenCode (`opencode run --model ...`). Any agent CLI that can read
files and write one YAML file works; change the one line marked `AGENT_CMD`.

## Running on a VPS with live status on GitHub Pages

The swarm can run without an agent CLI: `tools/run_api.py` sends each job, with verbatim excerpts of
the paper it needs, straight to a model API and writes the YAML answer. `models.yaml` says which
backend and model each workstream uses (Blablador, KISSKI SAIA, OpenAI, Anthropic). Keys come only
from environment variables (`BLABLADOR_API_KEY`, `SAIA_API_KEY`, `OPENAI_API_KEY`, `ANTHROPIC_API_KEY`);
override a model for one run with `SWARM_MODEL_W1=saia:<model>`.

```bash
# once, on the VPS
git clone git@github.com:santiagocasas/cosmoonto.git && cd cosmoonto && git checkout claude/project-thread-uvr9n5
python -m venv .venv && . .venv/bin/activate && pip install -r swarm/requirements.txt
git clone git@github.com:<you>/<pages-repo>.git ~/pages-site      # needs a deploy key with write access
export BLABLADOR_API_KEY=...  ANTHROPIC_API_KEY=...                 # in ~/.swarm.env, chmod 600, never in git
python swarm/tools/llm.py models blablador                          # pick model names, edit models.yaml
python swarm/tools/llm.py ping W1

# each run (inside tmux or screen)
python swarm/tools/discover_openalex.py && python swarm/tools/fetch_papers.py
python swarm/tools/make_jobs.py W1 && python swarm/tools/run_api.py W1 --limit 3   # try 3 first
python swarm/tools/run_api.py W1                                                      # then the rest
python swarm/tools/publish_status.py --repo-dir ~/pages-site --subdir swarm --interval 300   # second pane
```

The page appears at `https://<your-domain>/swarm/` about a minute after each push. It shows progress
counts per workstream and only the rows you ticked `[x]` in `out/REVIEW.md`; replies, logs, quotes
and unreviewed values are never published, and the publisher aborts a round if any configured key or
a key-like string would appear in the page. Ticks survive `review.py` rebuilds.

## Running on freyja (institute workstation), publishing from the VPS

Two separate processes that only talk through git, and only make outbound connections:

| Process | Where | Does | Credentials it holds |
|---|---|---|---|
| workers | freyja | discovery, fetch, `run_api.py` against the Blablador API, validation, `sync_results.sh` every 10 min | Blablador key (env), push access to `cosmoonto` |
| publisher | VPS (or a second tmux pane on freyja) | `publish_status.py --results-branch swarm/results`, every 5 min | read access to `cosmoonto`, deploy key of the Pages repo |

`sync_results.sh` commits `swarm/out/` (validated outputs, REVIEW.md, status and token counts;
never logs or raw replies) to the branch `swarm/results`. The publisher fetches that branch, builds
the page and pushes it to the Pages repo. Tick rows in `REVIEW.md` on the `swarm/results` branch
from any machine; the next sync on freyja merges the ticks back. Paper sources stay on freyja.

```bash
# freyja, pane 1: workers
python swarm/tools/make_jobs.py W1 && python swarm/tools/run_api.py W1 --par 8
# freyja, pane 2: results to git
while true; do swarm/tools/sync_results.sh; sleep 600; done
# VPS: publisher
python swarm/tools/publish_status.py --results-branch swarm/results --repo-dir ~/pages-site --subdir swarm --interval 300
```

## What the validator guarantees, and what it does not

It checks that the quote occurs in the paper text (after whitespace normalisation), that the
value occurs in the quote, that the arXiv id was fetched, and that the field path exists in
the schema. It does not check that the agent picked the right row of a table or the right
data combination. That is what the human pass is for, and why every claim has `loc`.

## Open decisions for Santiago

1. ~~`cosmo:inTensionWith` axioms~~ **Decided 11 Dec: threshold rule, no transitivity.** Done in this
   branch: symmetric only, derived by `kg/rules/in-tension.rq` (2 sigma). `check_ontology.py` now
   asserts no self-tensions and no edge without a metric. Still open, not decided: the
   `degenerateWith` property chain (makes every parameter degenerate with itself) and the
   `rdfs:domain cosmo:inTensionWith` on `tensionQuantifiedBy` (types constraints as a property).
2. **Network.** arxiv.org, export.arxiv.org and api.openalex.org are blocked in the cloud environment,
   so discovery and fetching run on the laptop. OpenAlex finds papers (metadata, citations); arXiv
   gives the LaTeX the validator matches quotes against.
3. **Agent recording for the talk** (go/no-go 13 Dec): a run of this harness is a candidate.
