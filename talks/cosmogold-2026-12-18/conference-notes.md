# CosmoGold 2026 notes (Santiago, from the talks)

Raw notes as given, in the order received. Analysis comes later. Program: `cosmogold-program.pdf`.

## Note 1 (Mon 14 Dec, François Bouchet, "Planck Legacy", 9:20)

> Francois Bouchet mentioned that the H0 tension really started or was visible when Planck13 came out, before that it was a curiosity! A good aplication of the Ontology would be to actually be able to capture provenance of tensions, like where is it coming from or at what point it is decided that it is a tension

## Note 2 (Mon 14 Dec, François Bouchet, "Planck Legacy", 9:20)

> then he also mentioned the tau-m_nu tension, which is not so well known, but he showed some nice plots, on how it moved depending on the analysis and the CMB experiment, so one could explore , by exploreing the whole literature, "how many tensions are there"?

## Note 3 (Mon 14 Dec, Giulio Fabbian, "Euclid and cross-correlations with CMB probes", 9:50)

> then Giulio said literally: "Is CMB  """`the CMB`"""  " notice the quotes. Meaning that for some people it is the TT spectrum, for others the foreground, for others the Polarization or whatever. Which means it goes nicely in an Ontology, but before that into something like a taxonomy

## Note 4 (Mon 14 Dec, Zachary Atkins, "The Simons Observatory: Status Update on the LAT Initial Science Observations", 10:10)

> Zahcary mentioned the Simons LAT observatory and he said that mcmcs, data, masks, constraints, would be public... Use these kind of things to say, we need to introduce the ROCrate convention to publish these things

## Note 5 (Mon 14 Dec, Julien Lesgourgues, "The Hubble world cup", 11:00)

> then Julien mentioned the H0DistanceNetwork (I really should read this paper) and the H0 World Cup paper (another paper I really need to read), what it is striking is how many models there are, but also what it is amazing is how they classified them, into groups by Early, Late, etc... So, this classification can as well go into an taxonomy of models and then maybe enter an Ontology

To read: H0 Distance Network paper; H0 World Cup paper.

## Note 6 (Mon 14 Dec, Julien Lesgourgues, "The Hubble world cup", 11:00)

> Also when he mentioned there is a tension between CMB and BAO  which means not only single experiments are in tension, but sometimes an entire observable (if all experiments agree with each other, like in CMB) are in tension with another observable

## Note 7 (Mon 14 Dec, Julien Lesgourgues, "The Hubble world cup", 11:00)

> and one final thing, he also mentioned Occam's razor... and that's great because maybe into the Ontology of models, one could speciffy the number of free aprameters, which would automatically help classify models by that

## Note 8 (Mon 14 Dec, Benjamin Wandelt, "Solving intractable problems with simulation-based inference", 11:30)

> Wandelt mentioned likelihood-free analysis, which is also nice, because maybe our ontology was focusing on likliehoods and its products and we might need to generalize

---

## Analysis (Claude, 15 Dec)

The eight notes come down to five requirements. Each one is either a gap in CosmoOnto or a claim the talk can make. Class names refer to `ontology/cosmo-onto.ttl`.

**1. Tensions have provenance (notes 1, 2, 6).**
- Today a tension is a derived edge: `inTensionWith`, at 2σ, from two stored constraints. That edge has no history.
- Bouchet's point means three more things should be recorded on the `TensionMetric`:
  - when it first crossed a threshold (which data release, e.g. Planck 2013),
  - whose threshold it was (2σ, 3σ, "above threshold"),
  - who first called it a tension.
- With that, "how many tensions are there?" becomes a count over the graph rather than a list kept from memory. Σm_ν–τ is a good test case: it moves with the likelihood and the CMB experiment.
- Note 6 adds a level. `comparesConstraint` relates two constraints, but "CMB vs BAO" is a tension between observables. It needs either an aggregate (a set of constraints that agree with each other, compared with another set) or a property on `Observable`.
- The SPT slide (CMB vs DESI giving 2.0σ to 3.7σ depending on the combination) shows that "the CMB agrees with itself" is itself a result. It needs its own threshold.

**2. Taxonomy before ontology (notes 3, 5, 7).**
- "Is the CMB *the CMB*?" is a vocabulary problem: TT/TE/EE, lensing (QE vs MUSE), likelihood (Plik, CamSpec, HiLLiPoP), low-ℓ (lowE, SRoll2), foregrounds, masks.
- `SurveyDataProduct` and `DataRelease` exist, but there is no controlled list of CMB data products. That list is a SKOS-style taxonomy, and it is the right first community deliverable because people can agree on words before they agree on axioms.
- Same for models. The Hubble World Cup classes (early / late / both) and the number of extra free parameters should be properties of `CosmologicalModel`. Then "rank by Occam" or "only early-time models with one extra parameter" are plain queries.
- To read: the H0 Distance Network paper and the H0 World Cup paper. Their model classes could seed the model taxonomy directly.

**3. Publishing is the bottleneck, and RO-Crate is the hook (note 4).**
- SO LAT plans to release chains, masks and constraints. If those come as RO-Crates (input file, chains, masks, README, linked to CosmoOnto terms), they enter the graph without anyone typing them in.
- This is the most concrete call to action for the community slide.

**4. Inference without a likelihood (note 8).**
- CosmoOnto's chain is data → `Likelihood` → code → sampler → posterior. That assumes an explicit likelihood.
- Simulation-based or implicit-likelihood inference (Wandelt's talk) replaces it with simulator + learned summary or density estimator + training set. The posterior is still a `PosteriorSummary`.
- Proposal: make `Likelihood` one subclass of a more general inference-model or comparison class, add an `ImplicitLikelihood` / `SimulationBasedInference` branch, and let `employsLikelihood` become a sub-property of something more general.
- This is an ontology change. It needs Santiago's decision, and it is not on the slides beyond "likelihood (explicit or learned)".

**6. Blinding (note 9).**
- Galli said Planck should have blinded. Today CosmoOnto cannot say whether a result was blind.
- Proposal: a `BlindingProcedure` (a `prov:Activity` or a plan attached to the `InferenceProcess`) with:
  - method (parameter shift, data or covariance scrambling, catalogue-level, none),
  - what was blinded,
  - when and by whom it was unblinded,
  - whether anything changed after unblinding.
- With that, "blind vs not blind" becomes a filter in the explorer. It also gives a way to ask whether tensions differ between blind and unblind analyses.
- **TOPO** (Casas & Fidler, *Time-Ordered Provable Outputs*, arXiv:2411.00072): a fork of Cobaya with four commands, `keygen / freeze / proof / verify`.
  - `freeze` signs an **Analysis-Hash**, built from the git commits of the codes plus the hashes of the input files, before the chains run.
  - `proof` publishes the Merkle roots of the time-ordered chain output, together with the data hash, the seed and the Analysis-Hash.
  - A verifier can re-run the analysis and stop early.
- **Mapping to CosmoOnto / PROV-O.** These are proposals, not yet in the ontology:
  - the frozen analysis is a `prov:Plan`;
  - `freeze` is a `prov:Activity`. It is associated with the prover (`prov:Agent`, identified by public key) and produces an `AnalysisCommitment` entity carrying the Analysis-Hash and a timestamp or publication pointer;
  - the `InferenceProcess` that made the chain `prov:used` the commitment and the data. The data is identified by its hash;
  - `proof` produces a `ProvableOutput` (Merkle roots, seed, signature) that is `prov:wasDerivedFrom` the chain;
  - `verify` is an Activity by another Agent, with outcome passed or failed and how many roots were checked.
  - A `BlindingProcedure` would then point to the commitment. "Committed before seeing the result" becomes a checkable fact (a timestamp before the unblinding), not a statement in the paper.
- **Why it matters for the paper:** TOPO is the cryptographic half and CosmoOnto the semantic half of the same idea. Together they give a result you can trace *and* verify. This fits §5 (analysis practice) and §7 (formalisation; TOPO is closer to "Lean for data" than OWL is, since it proves something about the run).
- On the slides it is one row of "Monday, in this room" (replacing the S8 whisker row, since S8 already appears on the LLM slide).

**5. What changes in the talk.**
- Slide 2 ("Monday, in this room") now carries notes 1, 2, 3, 5, 6, 7 and 8 as rows. It absorbed the old corpus slide, so there are 14 main slides.
- "One comparison, eight answers" keeps the SPT example.
- "Let's build it together" now has RO-Crate and SO LAT (note 4), and "is the CMB one thing?" as an issue to argue.
- "Where this goes" now lists provenance of tensions, counting tensions, and the model taxonomy / Occam.
- New backup slide "taxonomy before ontology" (notes 3, 5, 7). The RO-Crate backup mentions SO LAT.

Open ontology decisions for after the talk:
- observable-level tensions (aggregate class or property),
- tension provenance fields,
- the generalisation of `Likelihood`,
- a SKOS taxonomy for CMB data products and model classes; a blinding record (and its link to TOPO).

## Note 9 (Mon 14 Dec, Silvia Galli, "SPT overview", 14:00)

> Silvia mentioned that for PLANCK they really SHOULD HAVE blinded the data, maybe connect this with my TOPO cobaya code and make sure that there is some space in ontology for that.... somehow

## Note 10 (own idea, 15 Dec)

> and finally one thing that came to my mind, which might not be correct, but could express a bit of what I want:  maybe Ontology is for data what Lean is for maths?? Fornalizign some of the relationships so that one can reason over them??

---

## Talk or paper (Claude, 15 Dec, after Santiago's "too much for 15 min")

The talk keeps four of Monday's points plus the SPT example. Everything else goes into the single-author concept paper ("why cosmology needs an ontology, and why we should build it together").

Proposed concept-paper sections:
- §1 The problem: results are numbers plus prose assumptions
- §2 What a tension is
- §3 Taxonomy before ontology
- §4 Inference beyond likelihoods
- §5 Analysis practice: blinding and choices
- §6 Publishing: RO-Crate
- §7 Ontology as formalisation, the Lean/Mathlib analogy
- §8 AI and agents
- §9 Community

| Idea (note) | Talk | Paper section | Where it is in the deck |
|---|---|---|---|
| H0 "a curiosity" until Planck 2013: provenance of tensions (1) | **talk** | §2 | slide 2 row; "Where this goes" |
| Σmν–τ moves with likelihood and experiment; how many tensions exist? (2) | **talk** | §2 | slide 2 row; "Where this goes" |
| "Is the CMB *the CMB*?": a data-product taxonomy (3) | **talk** | §3 | slide 2 row; backup "taxonomy before ontology" |
| CMB vs BAO: tensions between observables (6) | **talk** | §2 | slide 2 row |
| SPT: CMB vs DESI from 2.0σ to 3.7σ by combination, lensing method, τ prior, 3σ threshold (photos) | **talk** | §2, §5 | slide "One comparison, eight answers" |
| SO LAT public chains and masks: RO-Crate as the publishing convention (4) | **talk** (one line) | §6 | "Let's build it together"; RO-Crate backup |
| H0 Distance Network as an implicit knowledge graph (11) | **talk** (one line + notes) | §1 or §2 (cosmology already builds such graphs, implicitly) | "Other fields built this as a community", last bullet |
| Ontology : data :: Lean/Mathlib : maths (10) | **talk** (one closing line) | §7 (framing; also intro) | "Where this goes", italic line |
| Hubble World Cup model classes, early/late (5) | paper (backup only) | §3 | backup "taxonomy before ontology" |
| Occam: number of free parameters as a model property (7) | paper (backup only) | §3 | backup "taxonomy before ontology" |
| Likelihood-free / simulation-based inference, generalise `Likelihood` (8) | paper (one word in deck) | §4 | CosmoOnto slide says "likelihood (explicit or learned)" |
| Blinding record, link to TOPO (9) | paper (maybe one Q&A answer) | §5, §7 | not in deck |
| Observable-level tension class; tension provenance fields | paper | §2 (plus an ontology appendix) | not in deck |

On note 10: "Lean for data" holds in spirit. The precise claim is that an ontology gives a shared formal vocabulary that results connect to and can be checked against for consistency and classification, the way Mathlib gives a shared library of definitions.
- It does not prove that numbers are correct: OWL reasoning is much weaker than Lean's type theory.
- The paper can push further: Lean could certify properties of tension metrics (see the earlier Lean note), while the ontology records the provenance. That makes two complementary layers.

## Note 11 (own idea, 15 Dec morning, on the H0 Distance Network paper, arXiv:2510.23823)

> this thing of the local distance network is essentially like the beginnings of a knowledge graph/ontology, no? I mean tracking the provenance of things, with interoperable and intercheangeable settings:  https://arxiv.org/html/2510.23823
