# CosmoOnto — Runbook

Every command below was executed on 2026-09-16 at commit `86693a6`, and the
output shown is the real output, not an illustration. Where a command is broken,
it is in [§4 Known issues](#4-known-issues) instead of §2, with a reproduction
recipe and a proposed fix.

Companion documents: [`ARCHITECTURE.md`](ARCHITECTURE.md) (structure),
[`GLOSSARY.md`](GLOSSARY.md) (terminology), [`CONCEPTS.md`](CONCEPTS.md)
(rationale).

---

## 1. Environment

Verified interpreter and libraries:

```
Python 3.12.11
rdflib 7.6.0
owlrl  (importable)
pylode 3.6.0
```

Set up from scratch:

```bash
cd /path/to/cosmoonto
uv sync --extra dev
```

`pyproject.toml` declares the dev extra as `pylode`, `rdflib`, `owlrl` and
`requests`. Every command in this runbook uses `.venv/bin/python` explicitly
rather than relying on an activated shell, so copy-pasting works from anywhere.

> **Missing dependencies.** `pyproject.toml` does **not** declare `getdist`,
> `pytest`, `pyvis` or `matplotlib`, all of which `PLAN.md` requires for WP2 and
> WP3. Their absence is the direct cause of known issue #6 — the constraint
> extractor cannot import getdist, so it silently substitutes mock data.

---

## 2. Commands that work

### 2.1 List available targets

```bash
make help
```

Real output:

```
CosmoOnto targets:
  make docs      - rebuild and open the CosmoOnto website
  make site      - rebuild the website without opening a browser
  make pylode    - generate pyLODE HTML docs
  make graph     - generate ontology class hierarchy PNG
  make clean     - remove generated docs
```

Note what is *not* there: no target runs the queries, the reasoning demo, the
tension pipeline, or any tests.

### 2.2 Run the OWL reasoning demonstration — the main working artefact

```bash
.venv/bin/python kg/demo_reasoning.py
```

Loads `ontology/cosmo-onto.ttl` and `kg/prototype-kg.ttl` into a single graph,
runs three queries, applies the OWL-RL deductive closure, reruns them, and
writes before/after tables to `kg/results/`.

Real, reproducible numbers:

```
initial triples: 454
after closure:   1217      (+763 inferred)

query                       pre   post
q2-degenerate-parameters      1      1   (=)
q7-in-tension-transitive      2      3   (+1)
q3-tensions-over-2sigma       2      2   (=)
```

Writes six files: `kg/results/q2-degenerate-parameters-{pre,post}.md`,
`q7-in-tension-transitive-{pre,post}.md`,
`q3-tensions-over-2sigma-{pre,post}.md`. Output is deterministic — `git status`
is clean afterwards, so the run reproduces the committed snapshots byte for
byte.

**Two things to know before quoting these numbers.**

First, the only query whose result changes is q7, and the row it gains is
`des-y3-s8 ↔ kids-s8` — which is **physically false**. See known issue #2.

Second, the script prints a long "REASONING AXIOMS EXPLAINED" block that is
partly inaccurate: it claims `q6-derived-transitive.sparql` goes from 0 rows to
several, but q6 is not in the script's `DEMO_QUERIES` list and is never
executed. It also claims q2 gains rows, which the measured output above
contradicts. Treat that printed text as stale commentary, not as results.

### 2.3 Regenerate the ontology reference documentation

```bash
make pylode
```

which runs

```bash
uv run -q --no-project --with pylode==3.6.1 python -m pylode ontology/cosmo-onto.ttl \
    -o docs/pylode/cosmo-onto.html -p ontpub -c true
```

This refreshes the committed standalone HTML snapshot. `make docs` and GitHub
Pages generate their own reference directly from the Turtle source.

### 2.4 Regenerate the class-hierarchy diagram

```bash
make graph
```

Real output:

```
Graph generated: docs/cosmo-onto-hierarchy.png
DOT source: /home/casas/Cosmo/cosmoonto/ontology.dot
```

Produces a 120,505-byte PNG. Requires Graphviz on the `PATH`.

The script takes `--output`/`-o` for the PNG and `--dot`/`-d` for the DOT
source. Two warts, both known issue #4: it writes `ontology.dot` to the
repository root even when `--output` points elsewhere, and the DOT edge order is
non-deterministic, so every run produces a spurious 14-line diff.

### 2.5 Validate the JSON files

Required by `AGENTS.md` after any metadata edit:

```bash
mkdir -p /tmp/opencode
.venv/bin/python -m json.tool ro-crate-metadata.json \
    > /tmp/opencode/ro-crate-metadata.validated.json
.venv/bin/python -m json.tool ontology/cosmo-context.jsonld \
    > /tmp/opencode/cosmo-context.validated.json
```

Both currently pass. Silence means success; a syntax error prints a line and
column.

### 2.6 Query the graph by hand

There is no working query runner (issue #1), so until it is fixed this is the
reliable way to run a query:

```bash
.venv/bin/python - <<'EOF'
from rdflib import Graph
g = Graph()
g.parse("ontology/cosmo-onto.ttl")
g.parse("kg/prototype-kg.ttl")
q = open("kg/queries/q1-s8-constraints.sparql").read()
for row in g.query(q):
    print(row)
EOF
```

Note that the query file is used **as written**, with no prefix rewriting. That
is the whole difference between this working and issue #1 failing.

Expected row counts against `kg/prototype-kg.ttl` without reasoning:

| Query | Rows | Question |
|---|---|---|
| `q1-s8-constraints` | 3 | All S₈ constraints with values and attribution |
| `q2-degenerate-parameters` | 1 | Which parameters are degenerate |
| `q3-tensions-over-2sigma` | 2 | Tension metrics above 2σ |
| `q4-posterior-provenance` | 14 | Full provenance chain per constraint |
| `q6-derived-transitive` | — | Transitive `derivedFrom` ancestry (unwired) |
| `q7-in-tension-transitive` | 2 | Tension pairs (3 after reasoning) |

`q5-crate-provenance` is different: it runs against `ro-crate-metadata.json` as
JSON-LD, not against the Turtle KG, and returns 3 rows.

### 2.7 Add a new query

1. Write `kg/queries/qN-short-name.sparql`.
2. Declare the prefix **exactly** as
   `PREFIX cosmo: <https://w3id.org/cosmo-onto#>` — see issue #1 for what
   happens otherwise.
3. Use `PREFIX ex: <https://example.org/cosmo-onto/kg/>` for instances.
4. Run it with the snippet in §2.6 and record the row count.
5. If the query is meant to demonstrate inference, add it to `DEMO_QUERIES` in
   `kg/demo_reasoning.py`.
6. Register it in `ro-crate-metadata.json` — both the root `hasPart` array and a
   new `@graph` entity, per `AGENTS.md`.

---

## 3. Commands that run but produce meaningless output

These execute with exit code 0. They do not crash. **Their numbers are
fabricated**, which makes them more dangerous than a crash, not less.

### 3.1 Fetch MCMC chains — downloads nothing

```bash
bash scripts/fetch_chains.sh
```

The script defines a `fetch_with_checksum()` helper with sha256 verification and
then **never calls it**. It logs four URLs and `touch`es four empty files in
`data/chains/`. Of those URLs, one contains the literal placeholder
`zenodo.org/record/XXXXXXX`, one carries an in-file comment admitting the real
URL "needs to be resolved at execution time", and none has been verified to
exist. `PLAN.md` explicitly forbids fabricated URLs; this file violates that
rule.

Do not treat anything in `data/chains/` as data.

### 3.2 Extract constraints from a chain — returns Planck's numbers regardless

```bash
.venv/bin/python kg/tensions/extract_constraints.py \
    --chain data/chains/kids1000.txt \
    --survey kids-1000 \
    --params "Ωm,S8" \
    --model flat-lcdm \
    --doi 10.1051/0004-6361/202039070 \
    --arxiv 2007.15633
```

`--chain`, `--survey`, `--params`, `--model` and `--doi` are all required.
Optional: `--arxiv`, `--data-release`, `--likelihood`, `--sampler` (default
`MultiNest`), `--theory-code` (default `CAMB`), `--output` (default
`kg/constraints-<survey>.ttl`).

It prints `WARNING: Chain file ... not found. Using mock data.` and then writes
a 31-triple Turtle file. See known issues #5 through #8 before using it for
anything. In brief: the numbers are Planck's whatever survey you name, a space
in `--data-release` crashes it, a parameter name that does not match its
hardcoded keys silently yields a constraint with no value, and it mints instance
IRIs inside the ontology namespace.

### 3.3 Compute tensions — real output, but 0.0σ and no threshold

```bash
.venv/bin/python kg/tensions/compute_tensions.py \
    --constraints kg/constraints-planck-2018.ttl kg/constraints-kids-1000.ttl \
    --output kg/tensions.ttl
```

Real output:

```
Tension metrics: 2
In tension pairs: 2
```

Both metrics carry `cosmo:tensionSigma 0.0`, which is the inevitable
consequence of issue #6 handing both surveys identical central values. And both
pairs are nevertheless asserted `cosmo:inTensionWith` — at zero sigma — because
the script applies no threshold at all. See issues #9 and #10.

---

## 4. Known issues

Ten issues, worst first. Each has a symptom, a one-command reproduction, a root
cause with a line reference, and a proposed fix. **None is fixed** — this
session documented them deliberately rather than changing behaviour.

---

### Issue #1 — `run_queries.py` returns zero rows and destroys good results

**Severity: high. Data-destructive.**

Symptom:

```bash
.venv/bin/python kg/run_queries.py; echo "exit=$?"
```

```
Queries with no rows: q1-s8-constraints.sparql, q2-degenerate-parameters.sparql,
  q3-tensions-over-2sigma.sparql, q4-posterior-provenance.sparql
...
exit=1
```

q1–q4 return 0 rows. q5 returns its correct 3 rows. Worse, the script
**overwrites** `kg/results/q1`–`q4` with empty tables before exiting. Recover
with `git checkout -- kg/results/`.

Root cause — `kg/run_queries.py:21`:

```python
KG_ONTOLOGY_URI = (ROOT / "ontology" / "cosmo-onto.ttl").resolve().as_uri() + "#"
```

The script rewrites each query's `cosmo:` prefix (line 55) to this value, which
expands to `file:///home/.../ontology/cosmo-onto.ttl#`. But `kg/prototype-kg.ttl`
was migrated to `https://w3id.org/cosmo-onto#`. The rewritten queries therefore
search for terms that appear nowhere in the data. q5 survives only because line
52 routes it to the correct `CRATE_ONTOLOGY_URI` constant.

A prefix is a namespace alias, not a file path — see the **Prefix** entry in
[`GLOSSARY.md`](GLOSSARY.md).

Proposed fix, roughly three lines: set line 21 to
`"https://w3id.org/cosmo-onto#"`, or better, delete the rewriting machinery
entirely (lines 52 and 55) and trust the prefix each query declares. Then
regenerate `kg/results/q1`–`q4`, which are currently stale pre-migration
artefacts and should not be trusted or cited.

---

### Issue #2 — reasoning derives a tension that does not exist

**Severity: high. This is the one that will be caught in peer review.**

Reproduction:

```bash
.venv/bin/python - <<'EOF'
from rdflib import Graph, Namespace
from owlrl import DeductiveClosure, OWLRL_Semantics
C = Namespace("https://w3id.org/cosmo-onto#")
E = Namespace("https://example.org/cosmo-onto/kg/")
g = Graph(); g.parse("ontology/cosmo-onto.ttl"); g.parse("kg/prototype-kg.ttl")
DeductiveClosure(OWLRL_Semantics).expand(g)
print("des-y3-s8 inTensionWith kids-s8 →",
      (E["des-y3-s8"], C.inTensionWith, E["kids-s8"]) in g)
EOF
```

prints `True`. But KiDS-1000 (S₈ = 0.759 +0.024/−0.021) and DES Y3
(S₈ = 0.776 ± 0.017) **agree with each other** — both are low-S₈ lensing
results. The graph asserts a disagreement between the two surveys that are the
S₈ tension's *concordant* pair.

The closure also contains reflexive self-tensions:

```
kids-s8   inTensionWith  kids-s8
planck-s8 inTensionWith  planck-s8
des-y3-s8 inTensionWith  des-y3-s8
```

Root cause — `ontology/cosmo-onto.ttl:319` declares `cosmo:inTensionWith` an
`owl:TransitiveProperty`. Combined with the symmetry declared at line 230, any
two constraints in tension with a common third become mutually in tension, and
everything becomes in tension with itself.

Tension is not transitive. It is a statement about the overlap of two specific
probability distributions; no chaining rule exists.

`PLAN.md`'s day-5 entry records "DES Y3 ↔ KiDS via Planck transitivity" as the
demo's headline achievement. That framing needs to be retracted before the
draft circulates.

Proposed fix: delete `owl:TransitiveProperty` from line 319. Keep symmetry —
that one is sound. Then rerun §2.2; q7 will go 2 → 2, and the honest
demonstration of inference shifts to `derivedFrom` transitivity and
`degenerateWith` symmetry, both of which are physically correct.
[`CONCEPTS.md`](CONCEPTS.md) §4 sets out what to claim instead.

---

### Issue #3 — reasoning retypes parameter constraints as tension metrics

**Severity: high.**

Reproduction: after the closure in issue #2,

```python
print((E["planck-s8"], RDF.type, C.TensionMetric) in g)   # True
```

Every S₈ `ParameterConstraint` in the graph also becomes a `TensionMetric`.

Root cause — two lines acting together:

- `ontology/cosmo-onto.ttl:247` — `cosmo:comparesConstraint rdfs:domain cosmo:TensionMetric`
- `ontology/cosmo-onto.ttl:320` — `cosmo:inTensionWith rdfs:subPropertyOf cosmo:comparesConstraint`

Because `rdfs:domain` is an inference rule and not a check, asserting
`constraint inTensionWith constraint` licenses the reasoner to type the subject
as a `TensionMetric`. This is the single most common misunderstanding of
`rdfs:domain`; see its **⚠ read this one** entry in
[`GLOSSARY.md`](GLOSSARY.md).

Proposed fix: delete line 320. A tension *relation between constraints* and a
tension *metric that compares constraints* are different things and must not be
placed in a sub-property relationship. If class-membership validation is wanted,
that is SHACL's job, not `rdfs:domain`'s.

---

### Issue #4 — the intended `inTensionWith` property chain cannot work

**Severity: high — it invalidates a design claim rather than just a line of code.**

`ontology/cosmo-onto.ttl:322`:

```turtle
cosmo:inTensionWith owl:propertyChainAxiom ( cosmo:comparesConstraint cosmo:comparesConstraint ) .
```

The intent, per `PLAN.md` WP1, is "if a tension metric compares A and also
compares B, then A and B are in tension", so that `inTensionWith` is always
derived and never hand-asserted.

Two independent reasons it does not deliver that.

*Direction.* Both steps point forward, metric → constraint. To get from A to B
you must traverse metric → A **backwards**, then metric → B forwards. That needs
an inverse property. As written, the chain concludes
`TensionMetric inTensionWith Constraint`, a category error, which is where the
junk triples in issues #2 and #3 partly come from.

*Arithmetic.* Even with the direction corrected, **OWL 2 has no arithmetic.** It
cannot express "…and only if `tensionSigma` > 2". A property chain fires on every
compared pair, so a 0.1σ agreement would be labelled a tension exactly as
readily as a 3σ disagreement. Issue #10 shows this happening in practice.

Proposed fix — and this is a design decision, not a typo repair:

1. Delete line 322 and line 317 (the analogous self-chain on
   `comparesConstraint`).
2. Accept that `inTensionWith` is **computed, not derived**. `compute_tensions.py`
   applies the threshold and asserts the edge; the ontology's contribution is to
   make that assertion attributable — which method, which script version, which
   inputs, at what time.
3. State this in the paper as a finding about the expressivity boundary of
   description logic for quantitative scientific claims. It is a more
   interesting and more defensible contribution than the original claim.
   [`CONCEPTS.md`](CONCEPTS.md) §4 drafts the argument.

---

### Issue #5 — `degenerateWith` self-chain makes degeneracy reflexive

**Severity: low.**

After closure the graph contains `sigma8 degenerateWith sigma8` and
`omega-m degenerateWith omega-m`.

Root cause — `ontology/cosmo-onto.ttl:315`:

```turtle
cosmo:degenerateWith owl:propertyChainAxiom ( cosmo:degenerateWith cosmo:degenerateWith ) .
```

Chaining a symmetric property with itself yields reflexivity: from
`A ↔ B` and `B ↔ A` you get `A ↔ A`. It also makes degeneracy transitive, which
is not generally true — parameter degeneracies are direction-dependent features
of a specific likelihood surface.

Proposed fix: delete line 315. Symmetry at line 172 is sound and sufficient, and
symmetry alone is already a clean, honest demonstration of OWL inference.

---

### Issue #6 — mock data attaches fabricated values to real DOIs

**Severity: high. The most dangerous defect in the repository.**

Reproduction:

```bash
.venv/bin/python kg/tensions/extract_constraints.py \
    --chain /nonexistent --survey kids-1000 --params "Ωm,S8" \
    --model flat-lcdm --doi 10.1051/0004-6361/202039070 --arxiv 2007.15633 \
    --output /tmp/opencode/c-kids.ttl
grep -A2 "constraint/S8" /tmp/opencode/c-kids.ttl
```

The output states `cosmo:centralValue 0.832`, `uncertaintyPlus 0.013`,
`uncertaintyMinus 0.013` for the KiDS-1000 S₈ constraint. KiDS-1000's actual
published value is **0.759 +0.024/−0.021**. The file reports *Planck's* number
under KiDS' name — while simultaneously attaching the genuine KiDS-1000 DOI and
arXiv identifier via `dcterms:source` and `dcterms:identifier`.

Root cause — `kg/tensions/extract_constraints.py:34-49`, `mock_extract()`
returns a dict that does not depend on `--survey`:

```python
mock = {
    "Ωm": {"mean": 0.315, "err_plus": 0.007, "err_minus": 0.007},
    "S8": {"mean": 0.832, "err_plus": 0.013, "err_minus": 0.013},
}
cov = [[0.000049, -0.00007], [-0.00007, 0.000169]]
```

with `# TODO: Replace with real getdist extraction` and the getdist import
commented out. The script warns on stderr and proceeds.

Confirmed identical across surveys: `planck-2018/constraint/S8 = 0.832` and
`kids-1000/constraint/S8 = 0.832`.

Why this is the worst one: a wrong number with authentic provenance attached is
citable, machine-readable and superficially trustworthy. If such a file ever
reaches the KG, the crate or the paper, it is misinformation with a DOI on it.

Proposed fix, in priority order:

1. **Immediately** — make the missing-chain case `sys.exit(1)`. Never write a
   file from mock data. A crash is safe; a plausible wrong file is not.
2. If a mock path is genuinely wanted for testing, require an explicit `--mock`
   flag, use obviously fake values (`-999`), and stamp the output with a
   `rdfs:comment "SYNTHETIC TEST DATA — NOT PHYSICAL"` triple.
3. Add `getdist` to `pyproject.toml` and implement the real extraction.
4. Never commit a generated `kg/constraints-*.ttl` until step 3 is done.

---

### Issue #7 — a space in `--data-release` crashes the extractor

**Severity: medium.**

Reproduction:

```bash
.venv/bin/python kg/tensions/extract_constraints.py \
    --chain /nonexistent --survey planck-2018 --params "Ωm,S8" \
    --model flat-lcdm --doi 10.1051/0004-6361/201833910 \
    --data-release "Planck 2018" --output /tmp/opencode/x.ttl
```

```
Exception: "https://example.org/cosmo-onto/kg/planck-2018/release/Planck 2018"
does not look like a valid URI, I cannot serialize this as N3/Turtle.
Perhaps you wanted to urlencode it?
```

Exit 1, no output file. The traceback passes through the
`g.serialize(format="turtle")` call at `extract_constraints.py:140`.

Root cause — `extract_constraints.py:65`:

```python
dr_uri = URIRef(f"{EX}{survey}/release/{data_release}")
```

Raw interpolation of user text into an IRI. Since essentially every real data
release name contains a space ("Planck 2018", "DES Y3", "DESI DR1"), the option
is unusable as designed.

Proposed fix: slugify — `urllib.parse.quote(data_release.replace(" ", "-"))` —
and keep the human-readable original as an `rdfs:label` literal. Apply the same
treatment to `--survey`, `--model`, `--likelihood`, `--sampler` and
`--theory-code`, all of which are interpolated the same way.

---

### Issue #8 — unmatched parameter names silently produce value-less constraints

**Severity: medium. Silent, which is what makes it bad.**

Reproduction: pass `--params "Omega_m,S8"` (ASCII) instead of `"Ωm,S8"`
(Unicode). The generated `kids-1000/constraint/Omega_m` node contains only

```turtle
a cosmo:ParameterConstraint ;
prov:wasAttributedTo ex:kids-1000 ;
prov:wasGeneratedBy <.../inference/flat-lcdm> ;
cosmo:constrains <...#param/Omega_m> .
```

No `centralValue`. No uncertainty. No `confidenceLevel`. No warning, exit 0.

Root cause: the mock dict is keyed on the Unicode `"Ωm"`; a lookup miss is not
checked, so the value-emitting branch is skipped while the structural triples
are still written.

Proposed fix: validate every requested parameter against the available keys
before emitting anything, and fail loudly on a miss. Longer term, this is
exactly the class of error SHACL is designed to catch — a shape requiring
exactly one `centralValue` per `ParameterConstraint` would have flagged it.
Meanwhile, standardise on ASCII keys (`omega_m`, `s8`) internally and keep the
Unicode forms as display labels.

---

### Issue #9 — malformed tension-metric IRIs

**Severity: medium.**

`compute_tensions.py` interpolates the *full parameter IRI* into the metric's
own IRI, producing:

```
https://example.org/cosmo-onto/kg/tension/planck-2018_kids-1000_https://w3id.org/cosmo-onto#param/S8
```

A nested URL with an embedded `#`. Everything after the `#` parses as a
fragment, so the identifier is not what it appears to be and will not round-trip
reliably through any RDF tool.

Root cause: two compounding errors. Issue #6's habit of minting parameter IRIs
inside the ontology namespace (`extract_constraints.py:71`, and lines 83 and
111–112 for models and correlations), plus unstripped concatenation here.

Proposed fix: use only the local name — `URIRef(f"{EX}tension/{s1}_{s2}_{local}")`
where `local` is the fragment after `#` or the final path segment. Separately,
move parameter and model instances out of the `cosmo:` namespace into `ex:`,
which is where instances belong ([`ARCHITECTURE.md`](ARCHITECTURE.md) §2).

---

### Issue #10 — `inTensionWith` asserted directly, with no threshold

**Severity: high. Contradicts the plan's own acceptance test.**

`kg/tensions/compute_tensions.py:114`:

```python
output_g.add((c1_uri, COSMO.inTensionWith, c2_uri))
```

preceded at line 111 by the comment
`# Create inTensionWith relation (will be derived via property chain in reasoning)`.

Three problems.

*It is asserted, not derived.* `PLAN.md` WP2 specifies a test that **no
`inTensionWith` triple appears in source TTL** — the whole point being that it
must only emerge after closure. This line violates that test directly. Note,
though, that issue #4 shows the derivation can never work, so the honest
resolution is to change the plan rather than the line. What must change is the
*claim*, not the assertion.

*No threshold.* Every pair gets the edge regardless of `tensionSigma`. Measured:
both emitted pairs are labelled `inTensionWith` at **0.0σ**.

*Wrong provenance predicate.* The script emits `cosmo:comparesConstraint` but
never `prov:wasDerivedFrom`, while `q3-tensions-over-2sigma.sparql` matches on
`prov:wasDerivedFrom`. Consequence, measured on generated output:

```
q3 rows against generated pipeline output: 0
q1 rows against generated pipeline output: 0
```

The pipeline's output is invisible to the repository's own queries. q1 fails for
the related reason given in issue #11.

Two further defects in the same file: the `TensionEstimation` activity's
timestamp is the hardcoded literal `2026-09-15T00:00:00+00:00`
(`compute_tensions.py:83`, `:85`) rather than the actual run time, and it
records no git commit and no `prov:wasAssociatedWith` software agent, both of
which `PLAN.md` requires. Also `gaussian_1d_tension()` averages the asymmetric
error bars, where `PLAN.md` specifies using the error *facing* the other
measurement.

Proposed fix: apply a configurable threshold (default 2.0) before asserting the
edge; emit `prov:wasDerivedFrom` alongside `comparesConstraint`; use
`datetime.now(timezone.utc)`; capture the git hash via
`git rev-parse HEAD`; use the facing error bar for asymmetric cases.

---

### Issue #11 — two vocabularies for the same relations

**Severity: high. Structural.**

| Relation | Hand-built KG, q1/q4/q5 | Generator scripts |
|---|---|---|
| constraint → parameter | `cosmo:quantifies` | `cosmo:constrains` |
| constraint → survey | `cosmo:producedBy` | `prov:wasAttributedTo` |
| metric → its constraints | `prov:wasDerivedFrom` | `cosmo:comparesConstraint` |

`ontology/cosmo-onto.ttl:223` documents `quantifies` as an "alias for
constrains", but the two are **not** declared `owl:equivalentProperty`, so no
reasoner bridges them. `PLAN.md` WP1 intended `quantifies` to be retired; it was
not.

Consequence: the two halves of the repository cannot see each other's data, as
measured in issue #10.

Proposed fix: pick one name per relation and delete the other — `constrains` and
`producedBy` are the better names, and `producedBy` carries the PROV-O
sub-property alignment that is a selling point of the design. Then update
`kg/prototype-kg.ttl`, q1, q4, q5, the generator scripts, the inline crate
`@context` and `ontology/cosmo-context.jsonld` together, as `AGENTS.md`
requires. As a stopgap only, `owl:equivalentProperty` would make existing
queries work, but shipping a published ontology with two names for one relation
invites the criticism.

---

### Issue #12 — `tensionQuantifiedBy` has a property as its domain

**Severity: low.**

`ontology/cosmo-onto.ttl:235`:

```turtle
rdfs:domain cosmo:inTensionWith ;
```

`rdfs:domain` takes a **class**. `cosmo:inTensionWith` is a property. The
statement is not meaningful, and a reasoner will happily conclude that subjects
of `tensionQuantifiedBy` are instances of a property.

Proposed fix: set the domain to `cosmo:ParameterConstraint`, or drop the domain
declaration. Consider whether the property is needed at all — with
`comparesConstraint` in place it is arguably redundant.

---

### Issue #13 — `make graph` produces spurious diffs

**Severity: low, but it pollutes every `git status`.**

Reproduction: `make graph && git diff --stat ontology.dot` →
`1 file changed, 14 insertions(+), 14 deletions(-)`, with only the *order* of
edge lines changed (`"Organization" -> "Survey"`,
`"PosteriorSummary" -> "FisherMatrix"` and so on).

Root cause: `scripts/make_ontology_graph.py` iterates over an unordered rdflib
result set. Separately, `--dot` defaults to the repository root, so the file is
written there even when `--output` targets a different directory.

Proposed fix: sort the edges before emitting; default `--dot` to a build
directory, or gitignore `ontology.dot` as a derived artefact.

---

### Issue #14 — no tests and no CI

**Severity: medium.**

`.github/` exists but is **empty** — the old aiprov workflows were removed and
nothing replaced them. There is no `tests/` directory.

`PLAN.md` WP2 specifies `tests/test_kg.py` asserting: all TTL files parse;
pre/post-reasoning row counts hold; no `TensionMetric` lacks
`prov:wasGeneratedBy`; and no `inTensionWith` appears in source TTL. That last
assertion would currently fail against both `kg/prototype-kg.ttl` and
`compute_tensions.py` output — which is precisely why it is worth writing.

Proposed fix: add `pytest` to `pyproject.toml`, write the four assertions, and
add a GitHub Actions workflow running `demo_reasoning.py` plus the tests. Also
reconcile `pyproject.toml`'s `version = "0.1.0"` with the ontology's 0.3.

---

## 5. Quick reference

```bash
# works
make help
make pylode                                   # → docs/pylode/cosmo-onto.html
make graph                                    # → PNG (+ spurious ontology.dot diff)
.venv/bin/python kg/demo_reasoning.py         # 454 → 1217 triples
.venv/bin/python -m json.tool ro-crate-metadata.json > /tmp/opencode/v.json

# broken — see §4
.venv/bin/python kg/run_queries.py            # exit 1, destroys kg/results/q1-q4

# runs, output meaningless — see §3
bash scripts/fetch_chains.sh
.venv/bin/python kg/tensions/extract_constraints.py ...
.venv/bin/python kg/tensions/compute_tensions.py ...

# does not exist yet
pytest                                        # no tests/
```

After editing, in order: ontology → `make pylode`; any JSON → `json.tool`; a term
→ update TTL *and* both contexts; a crate file → update `hasPart` *and*
`@graph`.

## 6. Recommended fix order

Cheapest-first, and roughly the order in which each unblocks the next:

1. **#1** `run_queries.py` prefix — 3 lines. Restores the documented entry point
   and lets stale results be regenerated.
2. **#2, #3, #5** delete three axiom lines (319 transitivity, 320 subPropertyOf,
   315 self-chain). Removes the false physics. Rerun §2.2 and update
   `kg/results/`.
3. **#6** make the missing-chain case exit non-zero. One line; removes the
   fabricated-data risk.
4. **#11** resolve the vocabulary fork. Touches several files but is mechanical.
5. **#4** decide and document the "computed, not derived" position; revise
   `PLAN.md` WP1/WP2 and draft §5 accordingly.
6. **#10, #7, #8, #9** pipeline correctness.
7. **#14** tests and CI, which then lock all of the above in place.

Items 1–3 are under an hour together and remove every high-severity issue that
could reach the paper as a false claim.
