# CosmoOnto: 2-week plan (11 Sep → ~26 Sep 2026)

## Constraints this plan is built around

- ~2.5 h/day × ~11 working days ≈ **25–30 h total**. Ordered by "what must be true for a collaborator draft to be credible" first; everything else is explicitly deferred.
- Deliverable on 26 Sep: **LaTeX draft + one real, computed figure + a resolvable ontology IRI + a runnable repo**. RO-Crate real payloads, SHACL, and LLM population are v0.4 material and get a "future work" paragraph, not hours.
- Venue: **arXiv first, then Open Journal of Astrophysics (OJA)** — diamond OA, no APC, astro-ph.IM in scope. RASTI is OA but (as far as known) charges an APC after its initial waiver period; verify before deciding. OJA accepts standard astro LaTeX styles, so the draft is written in the **MNRAS/RASTI-compatible class** (`mnras.cls`, needs download; nothing astro-specific is installed in the current TeX tree) which ports to either journal with a one-line change.

## The three weak points that would sink the paper as-is

1. **Tension is asserted, not computed.** `kg/prototype-kg.ttl` hand-types `tensionSigma 2.5` and `inTensionWith`; `q3.sparql` just filters `> 2`. An ontologist reviewer will ask "so what does the ontology *do*?"; a cosmologist will ask "who computed 2.5σ?". This is the single highest-value fix.
2. **The ontology is not publishable.** IRI is `cosmo-onto.ttl#` (relative), no `owl:versionIRI`, no creator/license/`dcterms` metadata, tension terms missing from the JSON-LD context, no HTML docs. It cannot be cited.
3. **No provenance of the constraints themselves.** 14 constraints with no DOI/arXiv, no data release, no likelihood/code. For a paper whose thesis is FAIR provenance, that is self-undermining.

## What the ontology actually does (and doesn't) — write this early, for two audiences

An ontology by itself does nothing; it "does" something only paired with data and a query engine/reasoner. v0.2 is closer to a typed schema than an ontology (mostly subclass/subproperty axioms, no reasoning exercised anywhere in the repo). This has to be fixed in substance (WP1/WP2 below) *and* stated plainly in the paper, in two back-to-back passages:

**For cosmologists (plain language, near the top of the paper, before any OWL/RDF syntax):**
1. *Typed slots instead of prose.* "KiDS-1000: S8 = 0.759 (+0.024/−0.021), flat ΛCDM, COSEBIs Gaussian likelihood, CosmoSIS+CAMB+MultiNest" currently lives in a PDF table, a footnote, a README. Once it's a typed record, "all S8 constraints under flat ΛCDM from analyses that did not use a Planck prior" becomes a query across papers, not a literature review.
2. *One pipeline instead of one parser per survey.* The tension-detection demo (WP2) works because every constraint has the same shape. Without a shared vocabulary it needs bespoke code per survey; with it, one SPARQL query gathers all inputs.
3. *Interoperability for free.* Reusing PROV-O (`producedBy ⊑ prov:wasAttributedTo`, `InferenceProcess ⊑ prov:Activity`, …) means any provenance-aware tool understands the data without knowing cosmology — no custom integration code.
4. *What it does NOT do*: it does not compute tensions, does not validate physics, does not replace a likelihood. `compute_tensions.py` computes the numbers; the ontology only makes its inputs findable and its outputs attributable. Say this explicitly — it defuses the "so it's just a database schema" objection cosmologists will otherwise raise, and it's honest.

**For FAIR/metadata-ontology practitioners (a self-contained paragraph or boxed aside right after, not a separate theory section):**
1. Same four points, in their vocabulary: controlled vocabulary + typed relations (1), a machine-actionable contract that a downstream pipeline can rely on without per-source parsing (2), alignment/subsumption against PROV-O for tool interoperability (3), and an explicit non-goal statement bounding the ontology's scope (4).
2. Plus the one thing that *is* ontology-specific and must be demonstrated, not claimed: **inference**. With OWL-RL closure — `degenerateWith` symmetry surfaces the reverse edge; `S8` (a `DerivedCosmologicalParameter`) is returned by a query for `CosmologicalParameter`; and, most importantly, a property chain (`comparesConstraint` twice ⇒ `inTensionWith`) means `inTensionWith` is *derived*, never hand-asserted. Show one query's result set with and without reasoning turned on (a before/after row-count table). This is the artefact that answers "what does the ontology actually do" for a technical audience, and it costs about half a day (see WP1/WP2 additions below).
3. Name what's out of scope honestly: no SHACL shapes yet (enforcement of the contract is future work), no full BFO/DOLCE alignment, no likelihood-subclass taxonomy.

**NovaCrate note (maintainability):** checked 2026-09-11 — `kit-data-manager/NovaCrate`, KIT Scientific Computing Center, 1300+ commits, Apache-2.0, Zenodo-DOI'd, CI (build+e2e), Renovate-managed deps, "in active development" but small community (13 stars, 2 forks). Bus-factor risk at one institute, not abandonment risk. Crucially, the crate does **not** depend on it: `ro-crate-metadata.json` is plain RO-Crate 1.2 JSON-LD, consumable by `ro-crate-py`, `rocrate-validator`, Describo, or any RDF tool. NovaCrate is used only for the editor screenshot/demo and should be cited in the paper as *one of several interchangeable RO-Crate editors*, not a dependency. The inline `@context` choice (kept for NovaCrate robustness per README) is also the more portable choice for everyone else, so no conflict.

## Work packages

### WP1 — Ontology v0.3 + publication (≈6 h, days 1–3)

`ontology/cosmo-onto.ttl`:
- Base IRI → `https://w3id.org/cosmo-onto#`, `owl:versionIRI <https://w3id.org/cosmo-onto/0.3>`, `dcterms:creator` (ORCID 0000-0002-4751-5138), `dcterms:license` CC-BY-4.0, `dcterms:created/modified`, `vann:preferredNamespacePrefix "cosmo"`, `rdfs:comment` on every term (pyLODE needs these).
- New terms needed by WP2: `TensionEstimation ⊑ prov:Activity`, `TensionMethod` (individuals: `gaussian-1d-difference`, `gaussian-nd-parameter-difference`), `usesTensionMethod`, `comparesConstraint` (TensionMetric → ParameterConstraint, replacing the ambiguous `quantifies`), `ParameterCorrelation` (reified: `correlates` ×2 + `correlationCoefficient`) so 2D tensions are derivable from the KG, `DataRelease`, and `dcterms:source`/`schema:citation` usage note on `InferenceProcess`.
- **Reasoning-bearing axioms (new — the "what does the ontology do" answer)**: a property chain `comparesConstraint ∘ comparesConstraint ⊑ inTensionWith` so `inTensionWith` is *derived* by an OWL-RL reasoner from `TensionMetric` facts, never hand-asserted; `derivedFrom` declared `owl:TransitiveProperty`; explicit `rdfs:domain`/`rdfs:range` on `constrains` (ParameterConstraint → CosmologicalParameter). These three axioms are cheap to add and are exactly what makes reasoning demonstrable rather than decorative.
- Minimal Fisher/forecast hook (cheap, ~30 min, and it's a personal-research niche): `ForecastProcess ⊑ InferenceProcess`, `FisherMatrix ⊑ PosteriorSummary`, `fiducialValue` already exists. Modeled, not exercised — one sentence in the paper.
- Fix the `xsd:decimal` vs draft `xsd:double` mismatch (keep decimal in TTL, fix draft).

`ontology/cosmo-context.jsonld` + inline context in `ro-crate-metadata.json`: add `inTensionWith`, `tensionQuantifiedBy`, `tensionSigma`, `parameterUnit`, `fiducialValue` and the new terms; update `@vocab`/prefix to the w3id IRI.

Publication:
- `pip install pylode` → `docs/index.html`; enable GitHub Pages from `docs/`.
- w3id PR: `cosmo-onto/.htaccess` with content negotiation (`text/turtle` → raw TTL on GitHub, HTML → Pages). Do this on day 2 so it's merged before the draft circulates.
- `CITATION.cff` + enable GitHub–Zenodo integration; tag `v0.3.0` at the end of week 2 → DOI to cite in the paper.

### WP2 — Machine-detectable tensions, for real (≈8.5 h, days 3–7)

Data (portals, no fabricated URLs — locate exact files at execution time):
- Planck 2018 `base_plikHM_TTTEEE_lowl_lowE_lensing` chains — Planck Legacy Archive.
- KiDS-1000 COSEBIs cosmic-shear chains (Asgari+21) — KiDS data release site.
- DES Y3 3×2pt ΛCDM chains — DES Y3 key-project data release.
- DESI DR1 BAO+CMB chains — DESI Zenodo record.
Storage: `data/chains/` gitignored, plus a `scripts/fetch_chains.sh` with checksums, so the repo stays light but the crate stays reproducible.

Code (`kg/tensions/`):
- `extract_constraints.py`: getdist → marginalised means/68% limits + 2×2 covariance in (Ωm, S8) and (Ωm, σ8) → writes `kg/constraints-<survey>.ttl` **with** `dcterms:source` (DOI + arXiv), `DataRelease`, likelihood, sampler, theory code where known. This replaces the hand-typed numbers and gives every constraint a bibliographic parent.
- `compute_tensions.py`: SPARQL the KG for all pairs of constraints on the same parameter under the same model → 1D Gaussian N_σ (using the error facing the other measurement for asymmetric cases) → 2D parameter-difference N_σ from the stored correlations → materialise `TensionMetric` triples with `prov:wasGeneratedBy` a `TensionEstimation` run (software agent = script + git hash, timestamp). Optionally `tensiometer` for a Gaussian-approx suspiciousness — only if it installs cleanly, otherwise skip.
- `q3.sparql` becomes genuinely interesting: "which pairs exceed 2σ, by which method, and which is the strongest 2D tension?" Add `q6`: "which tensions rest on constraints that share a data product?" (demonstrates the FAIR point: correlated data can't be treated as independent).
- **OWL-RL reasoning demo (new, ~0.5 h)**: `pip install owlrl`; in `kg/demo_reasoning.py`, run `owlrl.DeductiveClosure(OWLRL_Semantics).expand(graph)` before querying. Rewrite q2 (degenerate parameters) so it only returns the full, correct answer *with* closure applied (relies on `degenerateWith` symmetry + `derivedFrom` transitivity). Because `inTensionWith` is now derived via the property chain rather than hand-asserted, q3's tension edges also only appear post-reasoning. Record a before/after row-count table (no-reasoning vs. OWL-RL) — this is the figure/table that answers "what does the ontology actually do" for the FAIR/ontology-practitioner audience. **IMPLEMENTED (revised)**: `kg/demo_reasoning.py` shows sound entailments only (symmetry, subclass): q2 1→2, q8 5→6, q7 2→4 directed edges. `inTensionWith` is NOT transitive (the earlier DES↔KiDS inference was false physics) and is materialised from `tensionSigma` by `kg/rules/in-tension.sparql`, not derived by a property chain.
- Small `tests/test_kg.py` (pytest: TTL parses, query row counts pre- and post-reasoning, no `TensionMetric` without `wasGeneratedBy`, no `inTensionWith` asserted directly in source TTL — it must only appear after closure) + a GitHub Action running it. Replaces the aiprov workflows.

### WP3 — Figures (≈4 h, days 7–8)

1. `fig_class_hierarchy.pdf` — generated from the TTL via rdflib → graphviz `dot` (available locally). Script in `scripts/plot_ontology.py`, so it never goes stale.
2. `fig_kg_network.pdf` + interactive `docs/kg.html` (pyvis) — constraint network coloured by survey, tension edges weighted by N_σ. This is the "visualise the graph" ask.
3. `fig_s8_omegam.pdf` — getdist 2D contours for Planck/KiDS/DES with the computed N_σ annotated. The one plot cosmologists will actually look at.
4. NovaCrate screenshot — manual capture, captioned as one of several compatible RO-Crate editors (see maintainability note above), not a dependency.

### WP4 — Paper in LaTeX (≈10 h, days 4–11, interleaved)

- New `paper/` (drop the IEEEtran skeleton): `main.tex` (mnras class), `sections/`, `references.bib`. Single author: Santiago Casas, DLR. No pandoc installed locally, so the Markdown draft is ported section by section — this is also the pass where it gets tightened.
- Structure change vs. the draft: promote the tension demo from "prototype KG" to a **Section 5: Worked example — detecting dataset tensions from the knowledge graph**, with the pipeline figure, the computed table (1D and 2D N_σ for the Ωm–S8 pair), and a short "what a human would have had to do by hand" contrast. Related work stays but gets the two `[TODO]` citations resolved (IVOA ProvDM, UAT; plus OBO/BFO, SOSA/SSN, and recent astro-KG/LLM-extraction papers).
- **Audience structure for "what does the ontology do" (near the front, before §4's OWL/RDF detail)**: a cosmologist-facing passage (plain language: typed slots vs. prose, one pipeline vs. one parser per survey, PROV-O interoperability for free, explicit non-goals) immediately followed by a short FAIR/ontology-practitioner passage (same four points in their vocabulary, plus the OWL-RL reasoning demo — property-chain-derived `inTensionWith`, before/after row counts — as the one ontology-specific capability that is *shown*, not claimed). See the "What the ontology actually does" section of this plan for the exact content to adapt. Framed as two audiences in sequence, not a separate theory section — keeps it accessible to conservative cosmologist readers while still giving practitioners what they check for first. **UPDATED**: Draft section 6.2 Query 5 now states that tension is computed, not inferred, and tabulates the sound before/after entailments.
- Ontology detail (§4) keeps competency questions (CQ1–CQ6 mapped to q1–q6) and design decisions (why PROV-O, why not full BFO alignment, why reified correlations) but without a separate "for ontologists" framing — folded into the audience-structured passage above instead.
- Discussion: honest limitations (Gaussian tension only, no full-likelihood combination, marginalisation caveats, dummy payloads, no SHACL yet), Fisher/forecast extension, LLM-assisted population roadmap.
- NovaCrate mentioned only as an interchangeable RO-Crate editor used for the screenshot (see maintainability note above) — not framed as infrastructure the work depends on.
- Meta-touch: since `provenance.ttl` + `scripts/` (aiprov) are kept, one sentence in the data-availability section notes the paper's own AI-assisted authorship is PROV-tracked with the same ontology stack. Cheap, on-message.

### WP5 — Repo hygiene (≈3 h, spread)

- Commit `provenance.ttl`, `scripts/`, `references/`, `assets/aiprov-schema.ttl`; delete `paper/` (IEEEtran), `dashboard.html`, `SKILL.md`, `.github/workflows/aiprov-*` (replace with the test workflow), `scripts/__pycache__`.
- `ro-crate-metadata.json`: root `citation` → paper arXiv, `ontology`-style link to the w3id IRI, `hasPart` for new KG files, `mentions` for computed TensionMetrics; keep inline context (NovaCrate rule).
- `README.md`: rewrite as "what this is / how to run the tension pipeline / how to cite".
- Fix the `ara/trace/pm_reasoning_log.yaml` indentation glitch.

## Day-by-day

| Day | Date | Focus | Output |
|---|---|---|---|
| 1 | Thu 11 | WP5 cleanup commit; WP1 ontology metadata + IRI | v0.3 TTL parses; aiprov pruned |
| 2 | Fri 12 | WP1 new terms + context sync; pyLODE docs; **open w3id PR** | `docs/index.html`, PR open |
| 3 | Mon 15 | WP2 fetch chains; `extract_constraints.py` (Planck, KiDS) | 2 surveys with DOIs in KG — **IN PROGRESS: scripts/fetch_chains.sh and kg/tensions/extract_constraints.py created** |
| 4 | Tue 16 | WP2 DES, DESI; correlations into KG | 4 surveys, correlations |
| 5 | Wed 17 | WP2 `compute_tensions.py` 1D + 2D; materialised TensionMetrics; OWL-RL reasoning demo in `run_queries.py` | q3/q6 give real numbers, reasoning before/after table — **kg/tensions/compute_tensions.py skeleton created** |
| 5 | Wed 17 | **COMPLETED (revised)**: OWL-RL demo in `kg/demo_reasoning.py`. Transitive `inTensionWith` was removed as statistically false; `inTensionWith` is now materialised from `tensionSigma` by `kg/rules/in-tension.sparql`, and closure adds only sound entailments (symmetry, subclass) | q2 1→2, q8 5→6, q7 2→4 (directed), q3 2→2 |
| 6 | Thu 18 | WP2 tests + CI; WP4 `main.tex` skeleton, §1–§2 + "what the ontology does" (both audiences) ported | CI green |
| 7 | Fri 19 | WP3 figs 1–2; WP4 §3 related work + citations | 2 figures |
| 8 | Mon 22 | WP3 fig 3; WP4 §4 ontology + ontologist box | S8–Ωm figure |
| 9 | Tue 23 | WP4 §5 worked example (table + pipeline) | core section done |
| 10 | Wed 24 | WP4 §6–7 discussion, conclusion, abstract; crate + README | full draft |
| 11 | Thu 25 | Tag `v0.3.0` → Zenodo DOI; insert DOI; read-through | draft PDF |
| — | Fri 26 | Buffer / circulate to collaborators | |

## Explicitly deferred (goes in "future work")

Real FITS/HDF5 crate payloads · SHACL shapes (contract enforcement — named explicitly in the paper as the next step) · full Fisher-matrix worked example with CosmicFishPie (`../dev-cosmicfishpie` — a v0.4 candidate) · LLM-assisted KG population · likelihood subclass taxonomy · full BFO/DOLCE alignment · OOPS!/ROBOT pitfall scan (needs Java tools not installed locally; could be done in a Docker container if time appears).

## Risks

- **Chain downloads**: Planck full grid is multi-GB; fetch only the single needed chain. If a portal is down, fall back to published 1σ values + tabulated correlation from the paper (the KG still records the provenance either way).
- **w3id PR latency**: usually merged in days, but if not by day 11 the paper cites the GitHub Pages IRI with a footnote.
- **Scope creep on the ontology**: hold v0.3 to the terms WP2 actually exercises + the Fisher stub.

## Decisions (resolved 2026-09-11)

1. Delete the untracked IEEEtran `paper/` skeleton and aiprov `dashboard.html`/workflows/`SKILL.md` on day 1 — confirmed, nothing lost from git.
2. Single-author paper: Santiago Casas (DLR).
3. Headline 2D tension pair: Ωm–S8.
