# How to present this to cosmologists

Working notes for the CosmoGold talk (18 Dec 2026) and the paper introduction.
Written 14 Nov 2026. The numbers quoted come from the unreviewed first-pass
compilation in `kg/constraints/` and must be rechecked before they go on a slide.

## The position

The ontology is a management tool, and presenting it as anything else will not
work with this audience. What can be presented as science is what is measured
with it. The talk should treat the knowledge graph as an instrument pointed at
the field, and show one number that comes out of it.

One-sentence version: *we record what each analysis assumed in a form that can
be queried, and then measure how much of the quoted tension depends on those
assumptions.*

## Three numbers the graph can produce

Ordered by how feasible each is before 18 December.

### 1. The analysis-choice floor (headline)

Collect pairs of analyses that use the same data and differ in one recorded
choice: calibration, likelihood version, prior, quoted statistic, or model.
Ask how far the result moves.

Pairs already in the compilation:

- DES supernovae with DESI DR2 and CMB: 4.2 sigma preference for w0wa with the
  original calibration, 3.2 sigma after recalibration (arXiv:2511.07517). The
  later analysis also changes the CMB data and the sampler, which the row records.
- SPT-3G + ACT + Planck: H0 = 67.24 +/- 0.35 in the preprint, 67.19 +/- 0.38 in
  the published version (arXiv:2506.20707).
- TDCOSMO 2025: H0 = 72.1 in arXiv v2, 71.6 in the published version
  (arXiv:2506.03023).
- P-ACT + lensing + DESI DR1: H0 = 68.22 +/- 0.36 in LCDM, 69.9 +0.8/-1.5 with
  early dark energy (arXiv:2503.14452, 2503.14454).
- DESI DR1 to DR2 at fixed supernova sample (two pairs).

Target statement, to be supported by ten to fifteen such pairs: tension
significances are quoted to 0.1 sigma, while recorded analysis choices move
them by an amount of order 1 sigma. The actual figure is not known yet.

Why it counts as science: it is a statement about the reliability of quoted
tensions, and it cannot be made without the pairing structure.

Needs: more rows, each pair differing in as few fields as possible. No new
machinery.

### 2. The effective number of independent measurements (supporting slide)

In the current graph, 12 of 29 analyses use DESI DR2 BAO, and the local
distance ladder forms a component that shares no data product with the CMB,
BAO and supernova block. "How many independent H0 determinations exist" is
usually argued from memory. The graph answers it by counting.

Precedent: the Local Distance Network (arXiv:2510.23823) did this for the local
rungs with a covariance-weighted network, and it was received as a science
result.

Open modelling decision that changes the answer: whether the SH0ES calibrator
supernovae and the Pantheon+ Hubble-flow sample are one data product or two.
Merged, the local ladder connects to the main block through Pantheon+. This
choice should be shown, not hidden.

Needs: the `depends_on` and dataset fields checked by hand; a definition of
"independent" that is stated on the slide.

### 3. Tension as a function, not a number (outlook)

N_sigma depends on the model, the priors and the data subset. The useful
question is which minimal set of assumptions has to be dropped for a tension
to disappear, since that locates where new physics or a systematic has to
live. In graph terms: which nodes have to be removed to reconcile two
constraints.

Needs: covariances between analyses and many more rows. Not ready for the
talk; one outlook slide at most.

## The precedent to name

The Particle Data Group. It is bookkeeping, and it is also where particle
physics gets its averages, its scale factors for discrepant measurements, and
its judgement of what counts as established. Cosmology has no equivalent;
every whisker plot is that work redone by hand. HEPData is the corresponding
precedent for machine-readable results.

## What not to claim

- None of the three numbers is a discovery. Presented as one, this audience
  will push back, correctly.
- The 1D Gaussian tensions in the graph ignore correlations and
  non-Gaussianity. They illustrate the query, they are not results.
- Some listeners will still file the work under infrastructure. That is
  acceptable if they remember the number.
- Keep OWL, RDF and SPARQL syntax off the slides. The word "ontology" is in
  the title, so it is explained at the start, through the question "is H0
  really H0?" (see `docs/TALK.md`). Structural realism gets one sentence in
  the talk; the full argument belongs in the paper.

## Recommendation

Build the talk around number 1, use number 2 as a supporting slide, and
mention number 3 as outlook. Both 1 and 2 need more rows and checked fields,
not new code.

## Two further requirements for the talk (added 14 Nov)

1. A short, pedagogical introduction to ontology in both senses. The opening
   question is whether the H0 of the distance ladder and the H0 of a model fit
   are the same quantity. The philosophical reading asks what the symbol
   refers to; the computational reading asks how to write the definitions so
   that software can tell them apart.
2. A case that there is room for a community effort, as in other fields:
   Gene Ontology, the CF conventions behind climate model intercomparison,
   PDG and HEPData, and IVOA within astronomy. The request to the audience
   should be small and specific.

Slide order and timings are in `docs/TALK.md`.

## Questions to expect

- *Why not a YAML file or a database?* Shared vocabulary across
  collaborations, provenance links that come with the standard, and queries
  across papers that nobody coordinated. The YAML file is in fact the input;
  the graph is what makes it joinable.
- *Who fills it in?* Cobaya and MontePython input files already contain most
  of the fields. The long-term route is export at analysis time, not
  transcription.
- *Is the floor not just known systematics?* Partly. The point is that it is
  currently not tabulated anywhere, so it cannot be propagated into a quoted
  significance.
