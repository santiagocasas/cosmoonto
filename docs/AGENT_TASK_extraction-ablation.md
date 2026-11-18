# AGENT TASK: Extraction ablation (does an ontology make extracted constraints comparable?)

Repository: `github.com/santiagocasas/cosmoonto`
Branch: create `exp/extraction-ablation` from `main`. Do not commit to `main`.
Working directory for all new files: `experiments/extraction_ablation/`

## Repository context (read first)

- Follow `AGENTS.md`. In particular: the root `ro-crate-metadata.json` is the source of truth for crate membership, and any file registered there must be added to both the root `hasPart` list and the `@graph`.
- The ontology is `ontology/cosmo-onto.ttl` (262 triples at commit `412f2fb`). Its JSON-LD term mappings live in `ontology/cosmo-context.jsonld` and inline in the crate `@context`.
- Relevant existing classes: `cosmo:ParameterConstraint`, `cosmo:Likelihood`, `cosmo:CosmologicalModel`, `cosmo:CosmologicalParameter`, `cosmo:DerivedCosmologicalParameter`, `cosmo:DataRelease`, `cosmo:Survey`, `cosmo:TensionMetric`, `cosmo:TensionMethod`.
- `kg/tensions/extract_constraints.py` uses a mock extractor with a documented defect (it emits Planck central values under any survey label). Do not reuse `mock_extract`. `kg/tensions/compute_tensions.py` may be used as a cross-check for the tension metric in Stage 6.
- The experiment directory gets its own RO-Crate (Stage 7). Do not register experiment files in the root crate unless Santiago asks.

## 0. Goal and hypothesis

We want to measure what an ontology adds when cosmological constraints are extracted from papers by an LLM-based pipeline (Semantica).

Hypothesis: free extraction recovers many numbers but few constraints that can be compared with each other. A generic measurement schema helps a little. Extraction guided by CosmoOnto (required slots for model, data combination, parameter definition, statistic, CL) gives far more comparable constraints, fewer false tensions, and makes missing metadata explicit.

A zeroth baseline (P0, Stage 4b) asks general-purpose LLMs directly, with and without web search. We expect P0 to be accurate on canonical tensions but weak on citation validity, consistency and sensitivity to analysis choices.

The result we want is a measured gap between pipelines, not a demonstration that "pipeline 3 wins". If the gap is small or goes the other way, report it honestly. That is a valid outcome.

## Ground rules

- **Do not edit `ontology/cosmo-onto.ttl`.** If the ontology lacks something you need, write the proposal to `experiments/extraction_ablation/ONTOLOGY_PROPOSALS.md` and continue with a local extension file `cosmo-ext-ablation.ttl` that imports the main ontology.
- **Do not invent numerical values.** The truth set is curated by Santiago. You scaffold it; you never fill values from memory or from the extraction output.
- **Verify every arXiv ID** against arxiv.org (title and first author) before using it. IDs marked `VERIFY` below are not confirmed.
- **Do not commit PDFs or LaTeX sources** to the repo. Commit only the manifest and a fetch script. Downloaded papers go in `data/corpus/` which must be in `.gitignore`.
- **One controlled variable.** All three pipelines use the same LLM, same model version, temperature 0, same chunking, same corpus. Only the extraction schema differs.
- **Stop at each checkpoint** and report. Do not run ahead past a checkpoint marked STOP.
- If something conflicts with these instructions or with the existing repo, list it under "Conflicts" in your report rather than resolving it yourself.
- Pin all versions (`semantica`, `rdflib`, `pyshacl`, `ro-crate-py`, LLM model string) in `requirements-ablation.txt`.

---

## Stage 1: Setup and round-trip check

1. Install `semantica` in a fresh environment (Python 3.11+). Run `semantica doctor`. Record the version.
2. The demo RO-Crate is the repo root (`ro-crate-metadata.json`).
3. Load into Semantica:
   - `ontology/cosmo-onto.ttl`
   - the root `ro-crate-metadata.json` (as JSON-LD)
4. Export both back to Turtle and compare with an `rdflib` load of the originals:
   - triple counts (ontology should be 262 at commit `412f2fb`; report if not)
   - graph isomorphism (`rdflib.compare.isomorphic`)
   - list any lost or altered triples
5. Check whether Semantica preserves RO-Crate structure (`@graph`, root dataset, `hasPart`). If not, note it; we will keep `ro-crate-py` for crate I/O.

**Checkpoint 1 report:** Semantica version, round-trip results, any losses. Continue unless the ontology does not round-trip cleanly; in that case STOP.

---

## Stage 2: Corpus

Create `corpus/manifest.yaml` with one entry per paper:

```yaml
- id: planck2018_params
  arxiv: "1807.06209"
  first_author: Planck Collaboration (Aghanim)
  probe: CMB
  status: confirmed   # confirmed | VERIFY
  sha256_pdf: null    # filled by fetch script
```

Candidate list (status as of task writing):

| key | arXiv | paper | probe | status |
|---|---|---|---|---|
| planck2018_params | 1807.06209 | Planck 2018 VI, cosmological parameters | CMB | confirmed |
| shoes2022 | 2112.04510 | Riess et al. 2022, SH0ES | distance ladder (Cepheids) | confirmed |
| cchp_trgb2019 | 1907.05922 | Freedman et al. 2019, TRGB | distance ladder (TRGB) | confirmed |
| cchp_jwst2024 | 2408.06153 | Freedman et al. 2024, CCHP JWST status | distance ladder (TRGB/JAGB) | VERIFY |
| desi_dr1_bao | 2404.03002 | DESI 2024 VI, BAO cosmology | BAO | confirmed |
| desi_dr2_bao | 2503.14738 | DESI DR2 results II, BAO cosmology | BAO | VERIFY |
| act_dr6 | 2503.14452 | ACT DR6 power spectra and ΛCDM parameters | CMB | VERIFY |
| spt3g_d1 | (find) | SPT-3G D1 cosmological constraints | CMB | VERIFY |
| h0licow2020 | 1907.04869 | Wong et al. 2020, H0LiCOW XIII | time-delay lensing | confirmed |
| tdcosmo2020 | 2007.02941 | Birrer et al. 2020, TDCOSMO IV | time-delay lensing | confirmed |
| megamasers2020 | 2001.09213 | Pesce et al. 2020, MCP | megamasers | confirmed |
| gw170817_h0 | 1710.05835 | LVC et al. 2017, standard siren H0 | GW siren | confirmed |
| pantheonplus | 2202.04077 | Brout et al. 2022, Pantheon+ cosmology | SNe Ia | confirmed |
| desy5_sn | 2401.02929 | DES Collaboration 2024, DES-SN5YR | SNe Ia | confirmed |
| union3 | 2311.12098 | Rubin et al. 2023, Union3/UNITY1.5 | SNe Ia | confirmed |
| kids1000_cs | 2007.15633 | Asgari et al. 2021, KiDS-1000 cosmic shear | weak lensing | confirmed |
| kids1000_3x2 | 2007.15632 | Heymans et al. 2021, KiDS-1000 3x2pt | weak lensing | confirmed |
| desy3_3x2 | 2105.13549 | DES Y3 3x2pt | weak lensing | confirmed |
| kids_legacy | 2503.19441 | Wright et al. 2025, KiDS-Legacy | weak lensing | VERIFY |

Why this list: it spans the H₀ tension (CMB vs ladder vs independent probes), the DESI dynamical dark energy signal (BAO+CMB+SNe combinations), and S₈ (CMB vs weak lensing, with differing S₈ definitions). It deliberately contains the cases that break naive comparison: same parameter under different models, different likelihood combinations of the same experiment, and different parameter definitions.

Tasks:
1. Verify all IDs. For `VERIFY` rows, report the confirmed ID and title or mark as "not found".
2. Write `scripts/fetch_corpus.py`: downloads PDF and, where available, LaTeX source from arXiv into `data/corpus/<key>/`, fills `sha256_pdf`. Prefer LaTeX source for extraction (tables are far more reliable); fall back to PDF text.
3. Start with a **pilot subset of 5 papers**: `planck2018_params`, `shoes2022`, `desi_dr2_bao`, `kids1000_cs`, `h0licow2020`. Full corpus only after Checkpoint 4.

**Checkpoint 2 report:** verified manifest, fetch success per paper, source format used.

---

## Stage 3: Truth set scaffold (human-curated)

Create `truth/constraints.yaml` with this schema and **empty values**:

```yaml
- constraint_id: planck2018_H0_baseline
  paper: planck2018_params
  location: "Table 2, column 'TT,TE,EE+lowE+lensing'"   # table/eq/section
  parameter: H0                 # cosmo-onto individual
  parameter_definition: null    # e.g. S8 = sigma8 (Om/0.3)^0.5
  sampled_or_derived: derived
  model: FlatLCDM               # theoretical framework
  fixed_params: {mnu_eV: 0.06}  # priors or fixed values that matter
  data_combination: [Planck2018_TTTEEE, Planck2018_lowE, Planck2018_lensing]
  calibration_chain: null       # for ladder: anchors, calibrators
  statistic: marginalised_mean  # marginalised_mean | best_fit | profile | median
  cl: 0.68
  value: 67.36
  err_minus: 0.54
  err_plus: 0.54
  unit: km/s/Mpc
  curator_notes: ""
```

The single filled entry above is a worked example for format only. Santiago will check and fill the rest.

Also create `truth/comparisons.yaml`, where the curator labels pairs:

```yaml
- pair: [planck2018_H0_baseline, shoes2022_H0_baseline]
  comparable: true
  expected_tension: true
  notes: "canonical H0 tension"
- pair: [planck2018_H0_baseline, planck2018_H0_wCDM]
  comparable: false
  notes: "same data, different model; not a tension"
```

Generate a pre-filled list of `constraint_id` stubs per pilot paper (paper key, table/section pointers only, no values) to speed up curation.

**Checkpoint 3: STOP.** Report the stubs. Wait for Santiago to fill the truth set for the pilot subset.

---

## Stage 4: Three extraction pipelines

All three go through Semantica (`semantica.ingest`, `semantica.split`, `semantica.semantic_extract`, LLM via `semantica.llms`). Same chunks, same LLM, temperature 0.

**P1: free extraction.** Semantica's default triplet/relation extraction, no schema. Output as-is.

**P2: generic measurement schema.** Each extracted item must fill:
`quantity, value, err_minus, err_plus, unit, source_paper, source_location, context_text` (free text).
This is the fair baseline: structure without domain semantics.

**P3: CosmoOnto-guided.** Extraction schema derived from cosmo-onto classes:
- `cosmo:ParameterConstraint` with slots for parameter (linked to a `cosmo:CosmologicalParameter` individual), parameter definition, model (a `cosmo:CosmologicalModel` individual), data combination (as `Likelihood` individuals), fixed parameters, statistic, CL, value, errors, unit, provenance.
- Generate SHACL shapes for these slots in `shapes/constraint_shape.ttl`. Validate P3 output with `pyshacl`. Missing slots must be recorded as explicitly missing (not silently dropped). This is the "analysis-choice floor" measurement.
- If the needed `cosmo:CosmologicalModel` individuals (e.g. `FlatLCDM`, `wCDM`, `w0waCDM`) or properties for fixed parameters, statistic and CL are missing, define them in `cosmo-ext-ablation.ttl` and add them to `ONTOLOGY_PROPOSALS.md`. Do not decide how model extensions are structured in the main ontology.

Fairness notes to record in the report:
- P3 prompts are longer and carry more domain hints. Report prompt token counts per pipeline.
- Optionally run **P2+**: P2 with the list of P3 slot names added as hints but no ontology linking or validation. This separates "telling the LLM what to look for" from "having an ontology". Do this if budget allows; it strengthens the result considerably.

Outputs per pipeline: `runs/<pipeline>/<timestamp>/extracted.ttl` plus `extracted.jsonl`.

**Checkpoint 4 report:** pilot run outputs, counts per pipeline, prompt sizes, any Semantica failures. STOP before running the full corpus.

---

## Stage 4b: Oracle baseline (P0, asking LLMs directly)

Purpose: measure what happens when a user simply asks general-purpose LLMs about tensions, with no extraction, no schema and no ontology. P1 to P3 also use an LLM, so P0 is the same kind of model with no structure at all. The point is not to show that LLMs are wrong on canonical cases (they will often be right), but to measure what an answer without provenance can and cannot support.

**Models.** Configured in `oracle/models.yaml`, one entry per model with the exact model string, provider and date of the run. Initial set: Claude, GPT, Gemini, Kimi (current flagship of each). Route through the team LiteLLM gateway if available (one OpenAI-compatible endpoint, logging and spend cap); otherwise call providers directly. Record which route was used.

**Modes.** Each model runs in two modes:
- `closed`: no tools.
- `web`: the provider's own web search enabled. Record which search tool. Skip and report if a provider has none.

The oracle is never given the corpus. Feeding it the papers would be retrieval-augmented extraction, a different pipeline, out of scope here.

**Questions.** Generated from `truth/comparisons.yaml` and `truth/constraints.yaml`. Constraints are described in natural language as a cosmologist would write them (e.g. "Planck 2018 TT,TE,EE+lowE+lensing, flat ΛCDM"), never by `constraint_id`. Three question types:
- `Q-verdict`: "Are A and B in tension? If so, at how many σ?"
- `Q-value`: "What is the constraint on X from data combination Y in model M?"
- `Q-setup`: the same pair under an alternative model or data combination, using truth pairs labelled `comparable: false` or differing in model. This tests whether the answer changes with analysis choices.

Include agreeing pairs (e.g. DES Y3 vs KiDS-1000) and not only canonical tensions.

**Prompt.** One shared template for all models, in `oracle/prompt_template.md`, no per-model tuning. The model must answer in JSON:

```json
{
  "verdict": "tension | no_tension | not_comparable | unknown",
  "sigma": null,
  "side_a": {"value": null, "err_minus": null, "err_plus": null, "model": "", "data_combination": ""},
  "side_b": {"value": null, "err_minus": null, "err_plus": null, "model": "", "data_combination": ""},
  "sources": [{"id": "arXiv or DOI", "location": "table/section"}],
  "confidence": "low | medium | high"
}
```

`not_comparable` and `unknown` are offered explicitly, as an expert would have those options. Malformed JSON is recorded as such and counted, not repaired by hand.

**Protocol.**
- 5 repeats per question at the provider default temperature, plus 1 run at temperature 0 where the API allows it.
- 2 paraphrases per question, written in advance into `oracle/paraphrases.yaml`. Santiago reviews them at the checkpoint.
- Store every raw response with timestamp, model string, mode and prompt hash in `runs/P0/<timestamp>/`. Treat responses as untrusted data.

**Citation check** (`oracle/check_citations.py`). For each cited source, assign the highest level reached:
1. `nonexistent`: ID or DOI does not resolve (arXiv API, Crossref).
2. `wrong_paper`: resolves, but title or authors do not match the claimed result.
3. `number_absent`: right paper, but the quoted value (within rounding) does not appear in its LaTeX source or tables.
4. `number_found`: value found in the paper.

**Pilot first.** Run the 5 pilot papers' pairs only. Before the full run, report the call count (pairs × question types × paraphrases × repeats × models × modes) and estimated cost.

**Checkpoint 4b: STOP.** Report pilot results, call count, cost estimate and the paraphrases for review.

---

## Stage 5: Normalisation and entity resolution

For each pipeline, using only the information that pipeline extracted:
1. Run Semantica deduplication / entity resolution on parameters, datasets and likelihoods.
2. Report the **duplicate entity rate**: number of distinct strings referring to the same truth entity (e.g. "Planck", "Planck 2018", "Planck TT,TE,EE+lowE", "PR3"), measured against the truth set.

Do not hand-normalise one pipeline more than another.

---

## Stage 6: Metrics

Implement in `analysis/metrics.py`. All metrics computed against the curated truth set.

1. **Recall:** fraction of truth constraints that each pipeline extracted (value matches within rounding, same paper).
2. **Precision:** fraction of extracted constraints that match a truth constraint.
3. **Comparability rate:** a constraint is comparable if model, data combination, parameter definition, statistic and CL are all known. Report the fraction of extracted constraints that are comparable, and the fraction of truth-comparable pairs a pipeline can actually evaluate.
4. **Tension calls.** For each pipeline, compute pairwise tension for constraints on the same parameter:
   `T = |μ1 − μ2| / sqrt(σ1² + σ2²)` with symmetrised errors, flag `T > 3`.
   - P1 and P2 compare everything that shares a parameter name (that is what a user without semantics would do).
   - P3 compares only pairs that are comparable by the definition above.
   Against `truth/comparisons.yaml`, report: spurious tensions (flagged but not comparable or not expected), missed tensions, correct calls.
   Use Semantica's conflict detection as well and report whether it agrees with this simple metric. Keep the simple metric as the reference; it is transparent.
5. **Missing-metadata rate (P3 only):** per slot, fraction of constraints where the paper text does not specify it (per SHACL report, cross-checked with the truth curator notes). This is a scientific result in itself, not a pipeline failure.

6. **Oracle metrics (P0), per model and mode:**
   - verdict accuracy against `truth/comparisons.yaml`, and σ error where both are numeric;
   - value accuracy for `Q-value`;
   - citation validity: distribution over the four levels;
   - consistency: fraction of repeats sharing the modal verdict, and spread of σ;
   - paraphrase sensitivity: verdict changes across paraphrases;
   - setup sensitivity: whether `Q-setup` answers change when the model or data combination changes (they should);
   - `not_comparable` recognition on pairs labelled non-comparable;
   - cross-model agreement on the same question.
   Report canonical pairs (e.g. Planck vs SH0ES H₀) separately from non-canonical ones, and papers before vs after each model's stated training cutoff separately. Report accuracy and auditability (citations, consistency) as separate axes; do not merge them into one score.

---

## Stage 7: Figure, report, packaging

1. `analysis/make_figure.py`: one main figure, grouped bars per pipeline (P1, P2, [P2+], P3) for: extracted, matched to truth, comparable, correct tension calls, spurious tensions. Grayscale, serif font, journal style (consistent with the CosmoGold schematic). Output PDF and PNG.
2. Secondary figure: per-slot missing-metadata rate (P3).
3. Oracle figure: per model and mode, verdict accuracy next to citation validity and consistency, split into canonical and non-canonical pairs.
4. `REPORT.md`: setup, versions, corpus, results table, figures, fairness caveats, conflicts, ontology proposals. No em-dashes. Written so a cosmologist unfamiliar with semantic web can follow it; introduce terms through the cosmology.
5. Package each run as an RO-Crate (`ro-crate-py`) inside `experiments/extraction_ablation/`: inputs (manifest, not PDFs), configs, prompts, outputs, metrics, figures, with provenance linking each run to the software versions and LLM model string.
6. `run_all.sh` reproduces the full experiment from a clean checkout plus API key.

7. Record the work in `provenance.ttl` as `AGENTS.md` describes (one human-direction entity, one AI-assistance activity, the substantial files). Do not invent token counts or costs.

**Final report:** results table, both figures, a short statement of whether the hypothesis held, conflicts, and the ontology proposals list.

---

## Open items for Santiago (do not resolve)

- How model variants (`FlatLCDM`, `wCDM`, `w0waCDM`, free curvature, varying neutrino mass) are represented under `cosmo:CosmologicalModel`: flat individuals, or a base model plus extensions.
- How to represent S₈ variants: one parameter with a definition annotation, or distinct parameters linked by a relation?
- Whether `DerivedCosmologicalParameter` vs sampled status should be a class split or a property, given that the same parameter is sampled in one analysis and derived in another.
- Truth set size for the full run: pilot 5 papers first, then decide.
