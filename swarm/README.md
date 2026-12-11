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
| Fri 11 Dec evening | Fetch corpus (`tools/fetch_papers.py`), start W1 overnight |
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

## How to run

On the laptop (arXiv is reachable there; the cloud session currently is not):

```bash
uv pip install pyyaml rdflib owlrl pyshacl          # or: pip install ...
python swarm/tools/fetch_papers.py                   # arXiv sources -> swarm/corpus/ (gitignored)
python swarm/tools/make_jobs.py W1                   # one prompt file per item in swarm/jobs/W1/
MODEL=blablador/<model> PAR=4 swarm/tools/run_local.sh W1   # see the script header for the agent CLI
python swarm/tools/validate.py W1                    # writes out/W1/_validation.md
python swarm/tools/review.py                         # writes out/REVIEW.md for the human pass
```

`run_local.sh` assumes OpenCode (`opencode run --model ...`). Any agent CLI that can read
files and write one YAML file works; change the one line marked `AGENT_CMD`.

## What the validator guarantees, and what it does not

It checks that the quote occurs in the paper text (after whitespace normalisation), that the
value occurs in the quote, that the arXiv id was fetched, and that the field path exists in
the schema. It does not check that the agent picked the right row of a table or the right
data combination. That is what the human pass is for, and why every claim has `loc`.

## Open decisions for Santiago

1. **`cosmo:inTensionWith` axioms** (`ontology/cosmo-onto.ttl` lines 230 and 319 to 322). It is declared
   symmetric, transitive, a sub-property of `comparesConstraint`, and derived by the chain
   `comparesConstraint o comparesConstraint`. On the prototype KG, OWL-RL turns 2 asserted pairs into
   3 pairs plus 3 self-tensions, one of them a pair with no metric at all (see `out/W4/report.md`).
   On the compilation graph the chain never fires, so the talk data is unaffected today.
   Recommended: drop transitivity and the chain, keep symmetry, and derive tension edges with a
   declared threshold rule (a SPARQL CONSTRUCT or SHACL rule over `TensionMetric`), which is what
   `kg/constraints/build_graph.py` already argues. Not changed here until you decide.
2. **arXiv access from the cloud session.** arxiv.org and export.arxiv.org are blocked in the cloud
   environment, so the corpus has to be fetched on the laptop (or the hosts allowed).
3. **Agent recording for the talk** (go/no-go 13 Dec): a run of this harness is a candidate.
