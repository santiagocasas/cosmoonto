# CosmoOnto: plan to arXiv and the 15 December talk

*Rewritten 6 Nov 2026. The September two-week plan is archived at `docs/archive/PLAN-2026-09.md`; its work-package structure is kept, its dates are not.*

## Hard deadlines

| Date | Milestone |
|---|---|
| Fri 27 Nov | Full draft (LaTeX, all sections, all figures) |
| Fri 4 Dec | Freeze: tag `v0.3.0`, Zenodo DOI inserted, final read-through done |
| **Mon 7 Dec** | **arXiv submission** (astro-ph.IM, cross-list cs.DL). Announcement Tue 8 or Wed 9 Dec; leaves room for a moderation hold |
| 8 to 14 Dec | Talk slides and live demo |
| **Tue 15 Dec** | **Talk** |

Time budget assumption: about 10 h/week alongside teaching, so roughly 40 h until submission. If the real number is lower, cut from the bottom of the deferred list first, never from WP-A.

## Status audit (6 Nov, against the September plan)

| Item | Status | Notes |
|---|---|---|
| w3id base IRI, versionIRI, dcterms metadata, license | Done | `ontology/cosmo-onto.ttl` header is publication-ready |
| v0.3 terms (TensionEstimation, TensionMethod, DataRelease, ParameterCorrelation, ForecastProcess) | Done | Present in the TTL |
| pyLODE docs, GitHub Pages, hierarchy figure | Done | `docs/pylode/`, `docs/cosmo-onto-hierarchy.png` |
| w3id redirect actually resolving | Unknown | Check `curl -IL https://w3id.org/cosmo-onto` |
| Reasoning demo before/after | Done, but scientifically wrong | See WP-A. Must be fixed before anyone reads the paper |
| Constraints with bibliographic provenance | Not done | 0 DOIs or arXiv IDs in `kg/prototype-kg.ttl`; values hand-typed |
| `extract_constraints.py` | Skeleton | `TODO: Replace with real getdist extraction` |
| `compute_tensions.py` | Skeleton | No materialised TensionMetrics from code yet |
| Chain download (`fetch_chains.sh`) | Skeleton | Untested |
| Tests and CI | Not done | No `tests/`, no workflow |
| S8 to Ωm figure, KG network figure | Not done | |
| LaTeX paper | Not started | Markdown draft is complete in structure (8 sections), two `[TODO]` citation gaps in §3 |
| Worked-example section (§5) | Not done | Depends on WP-B |
| Structural-realism content | Not in draft | Only in design notes |
| `CITATION.cff`, Zenodo integration, `v0.3.0` tag | Not done | |

## WP-A: fix the inference axioms (blocker, about 4 h, week 1)

The current reasoning demo derives a result a cosmologist will reject on sight: post-reasoning, Q7 reports **DES Y3 in tension with KiDS-1000** (S8 = 0.776 vs 0.759, well under 1σ) purely because both are in tension with Planck. Concretely:

1. `inTensionWith` is declared `owl:TransitiveProperty`. Tension is not transitive. Remove.
2. `inTensionWith owl:propertyChainAxiom (comparesConstraint comparesConstraint)` does not type-check: `comparesConstraint` goes TensionMetric → ParameterConstraint, so the chain needs `( [owl:inverseOf comparesConstraint] comparesConstraint )`. Even fixed, it would mark every compared pair as "in tension" (including 0.3σ pairs) and every constraint as in tension with itself. OWL cannot express a σ threshold.
3. `comparesConstraint` chained onto itself, and `degenerateWith` chained onto itself, are meaningless or wrong for the same reasons (degeneracy is not transitive; symmetric plus transitive also makes it reflexive).
4. The KG still hand-asserts `inTensionWith` and uses `quantifies` where v0.3 uses `comparesConstraint`.

Proposed split (decision D1):
- **OWL-RL does what OWL is good at, and the demo shows only that**: `degenerateWith` symmetry, `derivedFrom` transitivity (S8 from σ8 and Ωm), subclass reasoning (an S8 query for `CosmologicalParameter` returns the `DerivedCosmologicalParameter`), and subproperty alignment to PROV-O (a generic `prov:wasGeneratedBy` query finds every posterior and every TensionMetric without knowing cosmology). This still yields an honest before/after row-count table.
- **Threshold logic lives in a declared rule**, not in OWL: `kg/rules/in-tension.rq`, a SPARQL CONSTRUCT that materialises `inTensionWith` from TensionMetrics with `tensionSigma >= 2`, applied by `compute_tensions.py` and recorded with PROV (rule IRI, threshold, git hash). The paper states plainly why this is a rule and not an axiom; that paragraph is itself a useful lesson for the FAIR audience.
- Delete Q7 (transitive tension) or replace it with Q7': "which tensions share an upstream data product" (the planned Q6 idea).

Deliverable: corrected TTL, regenerated `kg/results/`, `tests/test_kg.py` asserting no `inTensionWith` in source TTL, no reflexive or transitive tension edges, and pre/post row counts.

## WP-B: real constraints and computed tensions (about 12 h, weeks 1 to 2)

Decision D2: **published values first, chains optional.** For the paper and the talk the KG needs correct numbers with provenance, not re-marginalised chains.

- `kg/constraints/*.ttl` for Planck 2018 (TTTEEE+lowE+lensing), KiDS-1000 cosmic shear, DES Y3 3×2pt, plus one of DESI DR2 BAO+CMB or ACT DR6 for a second parameter family. Each constraint carries `dcterms:source` (DOI and arXiv ID), `DataRelease`, likelihood, sampler, theory code, and the Ωm to S8 correlation coefficient where the paper or public chain provides it.
- `extract_constraints.py`: implement the getdist path only for chains that download cleanly; otherwise mark the constraint as transcribed from the paper (provenance says so honestly).
- `compute_tensions.py`: 1D Gaussian N_σ (asymmetric errors facing each other) and 2D parameter-difference N_σ in (Ωm, S8) from stored covariances; materialise TensionMetrics with `prov:wasGeneratedBy` a `TensionEstimation` (script, git hash, timestamp); then apply the WP-A rule.
- Cross-check the computed N_σ against values quoted in the survey papers. Any disagreement beyond about 0.3σ gets a footnote, not silence.
- CI: GitHub Action running pytest.

## WP-C: figures (about 5 h, week 2)

1. Class hierarchy: already generated; regenerate after WP-A.
2. S8 to Ωm: getdist contours where chains exist; otherwise Gaussian ellipses from stored covariances, labelled as such in the caption. Computed N_σ annotated.
3. Pipeline figure: paper or chain → typed constraint → SPARQL → TensionMetric with provenance. Doubles as the central talk slide.
4. KG network (optional): pyvis, tension edges weighted by N_σ. Talk only if time is short.

## WP-D: paper (about 15 h, weeks 2 to 4)

- `paper/main.tex` (mnras class, ports to OJA), section-by-section port of `draft/cosmo-onto-paper-draft.md`, tightening as it goes.
- New §5: worked example, detecting dataset tensions from the KG (table of 1D and 2D N_σ, pipeline figure, "what this replaces" contrast).
- "What the ontology does and does not do" passage for both audiences near the front, rewritten to match WP-A (OWL for structure, a declared rule for thresholds).
- Structural realism (decision D3): one subsection of about one page in §7, using Ladyman and Wallace, motivating the relation-first choices (`degenerateWith`, reified ParameterConstraint and TensionMetric) and introducing `cosmo:structuralRole` as an annotation stub for contested terms (σ8, S8, w). Full SR redesign of the schema is future work.
- Resolve the two `[TODO]` citations in §3 (IVOA ProvDM, UAT, OBO/BFO, recent LLM extraction work).
- Writing style: no em-dashes; semantic web concepts introduced through cosmological motivation.

## WP-E: release and hygiene (about 4 h, week 4)

- `CITATION.cff`, Zenodo integration, tag `v0.3.0`, DOI into paper and crate.
- `ro-crate-metadata.json`: citation, w3id link, new KG and rule files in `hasPart`, keep inline context.
- `README.md`: what this is, how to run the pipeline, how to cite. Update `AGENTS.md` (it still describes the repo as having no tests or CI).
- `provenance.ttl` entry per the repo's AI-assistance rule.

## Week by week

| Week | Dates | Focus | Done when |
|---|---|---|---|
| 1 | Mon 9 to Sun 15 Nov | WP-A complete; WP-B constraint files for Planck and KiDS | Tests pass; Q7 no longer claims DES vs KiDS tension |
| 2 | 16 to 22 Nov | WP-B DES and the fourth dataset, `compute_tensions.py`, CI; WP-C figures 1 to 3 | Computed N_σ table matches literature |
| 3 | 23 to 29 Nov | WP-D port §1 to §5, new §5 | **Full draft Fri 27 Nov** |
| 4 | 30 Nov to 6 Dec | WP-D §6 to §8, SR subsection, abstract, read-through; WP-E | **Freeze Fri 4 Dec, submit Mon 7 Dec** |
| 5 | 7 to 14 Dec | Submission, slides, demo script (live queries, with recorded fallback) | Slides done Sun 13 Dec |

## Explicitly deferred (future work in the paper)

SHACL shapes · real FITS/HDF5 crate payloads · full Fisher worked example with CosmicFishPie · LLM-assisted KG population · likelihood taxonomy · BFO/DOLCE alignment · full structural-realism redesign of the schema · `theoreticalFramework` class beyond a stub · OOPS!/ROBOT pitfall scan.

## Risks

- **Teaching load** eats the week 3 buffer. Mitigation: the 27 Nov full draft is the real checkpoint; if it slips, the SR subsection shrinks to two paragraphs.
- **Chain portals down or too large.** Mitigation: published values route in WP-B is the default, not the fallback.
- **arXiv moderation hold.** Mitigation: submitting on 7 Dec leaves a week.
- **Scope creep on the ontology.** Only terms exercised by WP-A to WP-C go into v0.3.

## Decisions needed

- **D1** Accept the OWL-for-structure, rule-for-threshold split in WP-A?
- **D2** Published values with DOIs as the default source, chains only where easy?
- **D3** Structural realism as one subsection plus a `structuralRole` stub, rest deferred?
- **D4** Venue after arXiv: Open Journal of Astrophysics (September decision) or Semantic Web Journal?
- **D5** Talk audience: mostly cosmologists, mostly semantic-web/FAIR, or mixed? This sets how much of the demo is SPARQL on screen.
