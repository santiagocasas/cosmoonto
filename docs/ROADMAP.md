# CosmoOnto Development Roadmap

**Version:** post-v0.2 planning  
**Last updated:** 2026-07-01  
**Status:** Design-phase; no implementation yet.

This document is the agent/harness-facing specification for the four forward capabilities
planned after the CosmoOnto v0.2 demo. It is written so that a coding agent (or a human)
can pick up any capability independently and implement it correctly.

---

## Overview

The CosmoOnto v0.2 demo established:

- A minimal OWL 2 / Turtle ontology (`ontology/cosmo-onto.ttl`).
- A demo RO-Crate (`ro-crate-metadata.json`) with a joint Euclid+SKAO inference scenario.
- A prototype KG of published constraints (`kg/prototype-kg.ttl`): Planck 2018, DESI DR1,
  KiDS-1000, DES Y3.
- Five executable SPARQL queries (`kg/queries/`) run by `kg/run_queries.py`.

The next phase adds four capabilities (A, B, C, D) that operationalise the paper's vision
of a living, community-maintainable cosmological knowledge graph.

---

## Capability A — Low-Effort Constraint Ingestion (`ingest/`)

### Goal

A contributor should be able to add a new experiment's published parameter constraints by
editing a single CSV or YAML file and running one script. No Turtle or JSON-LD knowledge
required.

### Input schema

File: `ingest/constraints.csv` (one row per constraint).

| Column | Type | Example | Required |
|---|---|---|---|
| `experiment_id` | slug | `rubin-y1` | yes |
| `experiment_label` | string | `Rubin Year 1 3x2pt` | yes |
| `reference` | citation string | `LSST Collaboration 2026` | yes |
| `parameter_id` | slug | `s8` | yes |
| `parameter_label` | string | `S_8` | yes |
| `central` | float | `0.792` | yes |
| `unc_plus` | float | `0.018` | yes |
| `unc_minus` | float | `0.018` | yes |
| `confidence_level` | float (0–1) | `0.68` | yes (default 0.68) |
| `model_id` | slug | `flat-lcdm` | yes |
| `notes` | string | `marginalised over IA` | no |

A companion `ingest/parameters.csv` maps `parameter_id` → `parameter_label`, `parameter_unit`,
`is_derived`, and `derived_from_ids` (comma-separated). Unknown parameters are auto-created
as `cosmo:CosmologicalParameter` instances.

For dark-energy constraints (w0, wa), the same table applies. Add rows with
`parameter_id = w0` and `model_id = w0wacdm`. The script auto-creates the `w0waCDM` model
instance; no ontology class change is required (these are individuals, not classes).

### Output

`kg/build_kg.py` reads the tables and writes:

```
kg/experiments/<experiment_id>.ttl   # one file per experiment
```

Each fragment follows the same pattern as the current hand-written triples in
`kg/prototype-kg.ttl`. The runner (`kg/run_queries.py`) merges all fragments at load time.

### Tensions

Tension triples (`inTensionWith`, `tensionQuantifiedBy`, `TensionMetric`) are NOT
auto-generated from the constraint table (the sigma value requires an explicit calculation
or literature citation). They are hand-maintained in `kg/tensions.ttl`.

### Future chain-adapter interface

A future adapter reads actual sampler outputs (MontePython `.paramnames`+`chains/`, or
Cobaya `output/*.1.txt`+`params.yaml`, or topocobaya verification files) and computes
constraints (mean ± 1σ via GetDist or similar), then writes the same CSV rows for the
main pipeline. The adapter interface is documented in `ingest/adapters/README.md`. Do not
build this in the current phase; document only.

### Open sub-decisions for implementation

- Whether to prefer CSV (simpler editor/spreadsheet) or YAML (nested structure, easier for
  multi-parameter blocks). Current leaning: CSV primary, YAML optional alternative.
- Whether to add a `cosmo:EquationOfStateParameter` subclass for w0/wa, or keep them as
  plain `cosmo:CosmologicalParameter` instances. Current leaning: instance-only (minimal
  commitment principle).

---

## Capability B — Interactive Relationship Visualization (`viz/`)

### Goal

Given a query filter (e.g. "all experiments and constraints involving w0 and wa"), produce
a focused, interactive HTML graph that can be embedded in a browser or talk slide. This is
not a full-KG dump — it is a query-driven subgraph for a specific scientific question.

### Mechanism

`viz/graph_view.py` CLI:

```
python viz/graph_view.py --param w0 --param wa --out viz/w0wa.html
python viz/graph_view.py --param s8 --tension-threshold 2.0 --out viz/s8-tensions.html
python viz/graph_view.py --experiment planck-2018 --out viz/planck.html
```

Internal pipeline:

1. Load merged KG (same loader as `kg/run_queries.py`).
2. Run a focused SPARQL subgraph query matching the filter arguments.
3. Extract nodes and edges from the result set.
4. Emit a self-contained HTML file using vis-network (JavaScript library). The HTML embeds
   the graph data as inline JSON; no server required.

### vis-network delivery

Two options (decide at implementation time):

- **CDN link** (`<script src="https://unpkg.com/vis-network/...">`): simple but requires
  internet access at view time.
- **Vendored JS** (`viz/static/vis-network.min.js`): offline-safe; check licence before
  vendoring.

Recommended: CDN first; document vendoring path.

### Output asset status

`viz/*.html` outputs are generated artefacts, not source files. They should be added to
`.gitignore` OR committed as demo snapshots. Decision at implementation time. The script
itself is committed; its outputs are optional.

### Paper figure path

`viz/graph_view.py --format dot --out viz/w0wa.dot && dot -Tsvg viz/w0wa.dot > viz/w0wa.svg`

`dot` is available at `/usr/bin/dot`. A `--format dot` flag emits a `.dot` file instead
of HTML, for integration into paper figures (SVG) or LaTeX (TikZ via `dot2tex`).

---

## Capability C — Natural-Language Query Interface (`nlq/`)

### Goal

A user can ask a question in plain English and get a SPARQL result table back, without
knowing SPARQL syntax.

### Mechanism: deterministic template library

File: `nlq/templates.yaml` — a list of named intents, each with:

- `intent`: slug identifier.
- `description`: plain-English description of what this template answers.
- `slots`: named parameters the user fills in (e.g. `{param}`, `{sigma}`).
- `keywords`: trigger words/phrases that map to this intent (for the keyword matcher).
- `target`: `prototype-kg.ttl` or `ro-crate-metadata.json`.
- `sparql`: the SPARQL template string with `{slot}` placeholders.

Example intents:

| Intent slug | Natural-language trigger | Slots |
|---|---|---|
| `constraints_on` | "constraints on {param}" / "what constrains {param}" | `param` |
| `experiments_constraining` | "which experiments constrain {param}" | `param` |
| `tensions_over` | "tensions over {n} sigma" / "what is in tension" | `sigma` (default 2.0) |
| `provenance_of` | "where does {constraint} come from" | `constraint` |
| `degeneracies` | "which parameters are degenerate" | none |
| `experiments_constraining_w0wa` | "dark energy constraints" / "w0-wa constraints" | none |

File: `nlq/ask.py` — CLI:

```
python nlq/ask.py "what constraints are on S8?"
python nlq/ask.py "tensions over 2 sigma"
python nlq/ask.py "what experiments constrain w0"
```

Internal pipeline:

1. Lowercase + tokenize the input string.
2. Match against `keywords` entries (longest-match first).
3. Extract slot values (parameter names, sigma threshold) from the remaining tokens, using
   a canonical parameter alias table (`nlq/aliases.yaml`: `s8` → `ex:s8`, `sigma8` →
   `ex:sigma8`, `w0` → `ex:w0`, etc.).
4. Fill the SPARQL template and execute via the existing `kg/run_queries.py` loader.
5. Print a Markdown table.

### LLM hook (future)

The `nlq/ask.py` entry point accepts an optional `--backend` argument:

- `--backend template` (default): the deterministic matcher above.
- `--backend llm`: pass the CosmoOnto schema + the user's query to an LLM, get SPARQL,
  validate it parses, execute. The LLM translator must implement the `translate(query_str,
  schema_str) -> sparql_str` interface defined in `nlq/backends.py`.

The `llm` backend is a stub (`raise NotImplementedError`) in the scaffold. Implementing it
requires an API key and is out of scope for the current phase.

---

## Capability D — Maintainable KG Architecture

### Goal

As the KG grows (more experiments, more parameters), contributors should be able to add
data without editing a monolithic file, and every change should be validated automatically.

### D1 — Modular per-experiment KG files

Current state: one monolithic `kg/prototype-kg.ttl`.

Target structure:

```
kg/
  core.ttl                   # shared: model definitions, parameter instances, degeneracies
  tensions.ttl               # hand-maintained tension triples
  experiments/
    planck-2018.ttl          # Planck 2018 constraints
    desi-dr1.ttl             # DESI DR1 constraints
    kids-1000.ttl            # KiDS-1000 constraints
    des-y3.ttl               # DES Y3 constraints
    <new-experiment>.ttl     # one file per new experiment (generated by ingest/build_kg.py)
  prototype-kg.ttl           # GENERATED: concatenation of all fragments (for backward compat)
```

The `kg/run_queries.py` loader is updated to glob `kg/core.ttl`, `kg/tensions.ttl`, and
`kg/experiments/*.ttl`, merging all into one rdflib `ConjunctiveGraph` (or a single
`Dataset` default graph).

`kg/prototype-kg.ttl` is regenerated by `kg/check.py --regenerate` so that:

- Existing crate `hasPart` and `@graph` references remain valid.
- The expected query row counts (q1=3, q2=1, q3=2, q4=14) continue to pass.

### D2 — Validation harness (`kg/check.py`)

`kg/check.py` is a single script that runs all consistency checks:

```
python kg/check.py            # run all checks
python kg/check.py --fix      # also regenerate prototype-kg.ttl
```

Checks performed (in order):

1. **Parse check** — every `*.ttl` and `ro-crate-metadata.json` parses without error.
2. **hasPart ↔ @graph ↔ disk** — every file in crate `hasPart` has a matching `@graph`
   entity and exists on disk; every on-disk file in the crate scope is in `hasPart`.
3. **Term consistency** — every `cosmo:` term used in any TTL or in the crate JSON-LD is
   declared in `ontology/cosmo-onto.ttl`.
4. **SHACL validation** (optional, requires `pyshacl`) — validate all KG triples against
   `ontology/cosmo-shapes.ttl`. If `pyshacl` is not installed, print a warning and skip.
5. **Query row assertions** — run q1–q5 and assert expected row counts.
6. **ParameterConstraint completeness** — every `cosmo:ParameterConstraint` instance has
   `centralValue`, `uncertaintyPlus`, `uncertaintyMinus`, `confidenceLevel`, `quantifies`,
   and `prov:wasGeneratedBy`.

Exit code 0 = all checks passed. Exit code 1 = at least one check failed (with summary).

### SHACL shapes stub

`ontology/cosmo-shapes.ttl` declares SHACL node shapes for the core classes. The scaffold
contains the structure and two example shapes (`ParameterConstraintShape`,
`InferenceProcessShape`). Full shapes covering all properties are filled in during
implementation.

---

## Build Order (for implementing agent)

When implementation begins, execute in this order:

1. **D1 modular split** — move current `prototype-kg.ttl` triples into `kg/core.ttl`,
   `kg/tensions.ttl`, and `kg/experiments/*.ttl`. Verify all queries still pass.
2. **D2 `kg/check.py`** — implement the validation harness over the modular structure.
3. **A ingestion** — implement `ingest/build_kg.py` reading `ingest/constraints.csv`
   (and `ingest/parameters.csv`), writing `kg/experiments/<id>.ttl`. Add w0/wa data rows
   and verify `prototype-kg.ttl` regenerates and queries still pass.
4. **C NLQ templates** — implement `nlq/ask.py` + `nlq/templates.yaml` over the merged KG.
5. **B viz** — implement `viz/graph_view.py` with vis-network HTML output and optional
   Graphviz DOT output.
6. **Crate sync** — update `ro-crate-metadata.json` `hasPart` and `@graph` to include any
   new committed files not already registered.
7. **Full validation pass** — `python kg/check.py` clean; `python kg/run_queries.py`
   row counts expected; JSON syntax valid.

---

## Directory Layout After Full Implementation

```
CosmoOnto/
  docs/
    ROADMAP.md                   # this file
  ingest/
    constraints.csv              # contributor-editable constraint table
    parameters.csv               # parameter alias/metadata table
    build_kg.py                  # CSV → TTL generator
    adapters/
      README.md                  # future chain-adapter interface spec
  viz/
    graph_view.py                # query-driven subgraph → HTML / DOT
    static/                      # optional vendored JS
  nlq/
    templates.yaml               # NL intent → SPARQL template mapping
    aliases.yaml                 # parameter name aliases → KG URIs
    backends.py                  # LLM hook stub (NotImplementedError)
    ask.py                       # CLI entry point
  kg/
    core.ttl                     # shared model/parameter/degeneracy triples
    tensions.ttl                 # hand-maintained tension triples
    experiments/
      planck-2018.ttl
      desi-dr1.ttl
      kids-1000.ttl
      des-y3.ttl
    prototype-kg.ttl             # GENERATED concatenation (backward compat)
    run_queries.py               # existing SPARQL runner (updated loader)
    check.py                     # validation harness
    queries/                     # existing + new SPARQL files
    results/                     # existing + new query result markdown
    README.md
  ontology/
    cosmo-onto.ttl               # CosmoOnto v0.2 (add w0/wa individuals if needed)
    cosmo-context.jsonld
    cosmo-shapes.ttl             # SHACL shapes (stub → full)
  ...
```

---

## Crate Sync Obligations

Every file added to the repo that is part of the crate payload must be:

1. Added to the root dataset `hasPart` list in `ro-crate-metadata.json`.
2. Given a matching `@graph` entity with correct `@type`, `name`, `encodingFormat`, and
   any relevant CosmoOnto `additionalType`.
3. Present on disk.

The check `kg/check.py` (step D2) enforces this automatically.

Generated artefacts (`viz/*.html`, `prototype-kg.ttl`) should be assessed individually
for inclusion in the crate (snapshot value vs. build-artifact noise).

---

## Open Sub-Decisions (resolve at implementation time)

| # | Question | Options | Current leaning |
|---|---|---|---|
| 1 | w0/wa: subclass or instance-only? | New `EquationOfStateParameter` class vs. plain `CosmologicalParameter` instances | Instance-only (minimal commitment) |
| 2 | vis-network delivery | CDN vs. vendored JS | CDN first |
| 3 | `prototype-kg.ttl` after split | Retire vs. auto-generate | Auto-generate for backward compat |
| 4 | `pyshacl` dependency | Required vs. optional-graceful | Optional (skip with warning) |
| 5 | Input format | CSV primary vs. YAML | CSV primary |
| 6 | `viz/*.html` crate membership | Committed snapshot vs. gitignored artifact | Decide per asset |
