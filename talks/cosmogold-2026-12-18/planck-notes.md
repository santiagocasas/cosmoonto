# CosmoGold · 15 minutes + questions

## 01 · Towards the Ontology of Cosmology (0:45)

Put the chain name on screen before introducing the software. Ask: if I ask you for Planck plus BAO, would you ask me where I put the word post? Give people a moment. We already have a remarkably good language for specifying analyses. What would it take to ask questions in that language across releases?

*Santiago Casas   ·   TTK, RWTH Aachen University   ·   New numerical methods for cosmology*

## 02 · Which one is “Planck + lensing + BAO”? (1:00)

All three. These are real headings, with the shared CMB prefix factored out. Read the tags left to right. In the first row BAO comes after sampling. In the second both are sampled. In the third lensing comes last. The models differ too. These are not controlled reruns of one model. How would we retrieve the whole family without losing those distinctions?

*Planck 2018 · Cosmological Parameter Tables · 68% v2   ·   pp. 27, 106, 261*

## 03 · Planck already has a language (1:00)

Credit the Planck and CosmoMC teams. Start with the archive’s own 2018 vocabulary. Twenty short names are a glossary. A taxonomy groups BAO measurements as distance probes. For inference I also need the relationship between the tag, likelihoods, observations and release. BAO in the 2015 grid used DR11; in 2018 the BOSS component is DR12. The tag is stable; its referent changes.

*ESA · Planck Legacy Archive, Cosmological Parameters, rev. 14657   ·   CosmoMC batch3/BAO.ini*

## 04 · A constraint belongs to an analysis (1:05)

Start at the number and follow its provenance. A constraint has a parameter, statistic and interval. The inference process assumes a model and uses likelihoods, priors and data products. These are typed links, not a string search. We retain the paper coordinate. The graph records what was reported, not a rerun of the posterior.

*Planck 2018 · Cosmological Parameter Tables · 68% v2   ·   p. 27, §2.18, H₀ row   ·   arrows show relationships*

## 05 · How many analyses are in the table? (0:55)

Each page is a table. Split at post. Every one of the 260 post-processed headings has a corresponding source heading in this PDF. There are 72 distinct primary headings, not 72 statistically independent experiments. Restrict the claim to this baseline PDF, not all Planck products. The many-to-one relation is useful for finding matched comparisons.

*Planck 2018 · Cosmological Parameter Tables · 68% v2   ·   pp. 10–341   ·   counts from published headings, not chain files*

## 06 · The word “post” hides two operations (1:00)

The same primary heading has several descendants. A likelihood changes weights. A hard cut keeps samples above a threshold. A cut can be written as zero–one weighting, but it does not add a new observation. The grid applies zrei ≥ 6.5; the archive uses the shorthand greater than 6.5. Of 260 descendants, 66 have just the cut, 96 have both and 98 have only a reweighting step.

*Planck 2018 · Cosmological Parameter Tables · 68% v2   ·   pp. 26, 27, 30, 31   ·   CosmoMC zre_importance.filter*

## 07 · One query finds four routes (1:05)

Take page 27 as the reference. Require no missing component and no extra component. Then restore stage information. This finds 17 model configurations, but only four put lensing in the primary fit and add just BAO later. These route counts are a feature of this grid. We cannot measure an algorithmic effect by comparing different models.

*CosmoOnto · kg/pla/page27.rq   ·   exact component-set equality, including explicit priors*

## 08 · How far does BAO move H₀? (1:25)

For each model compare a primary chain to its own BAO reweighting. In flat ΛCDM the central value increases by 0.30. With the phenomenological lensing smoothing amplitude free it hardly moves, although the uncertainty shrinks from 0.70 to 0.49. A lensing reconstruction likelihood is present in all four. This is not a detection of a dependence on A lens. These are rounded, correlated summaries, not significances.

*Planck 2018 · Cosmological Parameter Tables · 68% v2   ·   pp. 26–27, 62–63, 282–283, 246–247   ·   central values, km s⁻¹ Mpc⁻¹*

## 09 · Which comparison is missing? (1:00)

Why is curvature absent from the previous slide? Page 268 has lensing in the primary run. Page 261 reaches the desired final data with the opposite operation: BAO in the fit, then post lensing. The two published summaries can still be compared, but one is not the BAO reweighting of the other. The gap is relative to the question and this PDF. Never infer that a chain cannot exist elsewhere.

*Planck 2018 · Cosmological Parameter Tables · 68% v2   ·   ΩK free, pp. 268 and 261   ·   all rows also use Plik TTTEEE + lowl + lowE*

## 10 · Across papers, even the baseline moves (1:05)

Now leave the Planck archive. How much did DESI DR2 move H0 in flat ΛCDM with CMB? Using the main results gives +0.20. Retrieving the CamSpec alternative from the DR1 appendix gives +0.44 instead. The Planck and ACT lensing implementation also changed. Neither comparison isolates BAO. The ontology tells us what to hold fixed and which differences remain.

*DESI 2024 VI · arXiv:2404.03002, main + CamSpec appendix   /   DESI DR2 · arXiv:2503.14738v3, Table V*

## 11 · When is a tension calculation justified? (1:00)

A naive comparison of 67.36 and 68.17 gives 1.33 if we set the covariance to zero. But both inferences use Planck observations. Different likelihoods and release identifiers can mask the overlap. In a Gaussian approximation we need the covariance of the estimates. An overlap edge is a reason to investigate, not an estimate of covariance. Even no recorded overlap is not evidence of independence.

*Planck 2018 VI · Table 2   /   DESI DR2 · Table V   /   illustrative Gaussian calculation only*

## 12 · What would we publish with a chain? (1:00)

Switch from reconstructing Planck to producing a record at run time. This is the joint weak-lensing and 21 cm intensity-mapping demo from the abstract. Its survey products and outputs are placeholders. Ask which prior file produced an S8 result. The JSON-LD CreateAction connects both input summaries, the CLASS configuration, priors and sampler to the outputs. RO-Crate packages the files and identifiers; CosmoOnto supplies the domain relations. The same record could also point to a parent chain.

*CosmoOnto · ro-crate-metadata.json · #joint-lss-inference-run   /   illustrative files, no survey result*

## 13 · Which parts can we automate today? (0:55)

The values are read deterministically from the PDF layout, not generated by a language model. We keep raw tokens and bounding boxes. Only eight explicitly mapped symbols enter this numerical projection. Eight H0 lower limits are separate, not Gaussian points. Agents can suggest symbol mappings or missing provenance; a human must evaluate the science. Shapes check structure; they cannot establish scientific independence.

*CosmoOnto · 2018 baseline tables only   /   SHACL structure checks   /   local, reproducible queries*

## 14 · What should travel with a number? (0:45)

Return to the first question. The word post told us how to find four matched updates and one missing path. My request: when you publish a constraint, also publish its parent and what changed. Which relation would your pipeline need that our record misses? The QR is the separate public H0 literature explorer, not the new local Planck grid.

*Santiago Casas   ·   CosmoGold 2026   ·   IAP Paris   ·   18 December*

## 15 · All 17 models at the same endpoint (Q&A)

Each point is a published summary with its 68% interval. The graph query selects by final components, without matching the workflow. The rows have different models and priors. Do not average them.

*Planck 2018 · Cosmological Parameter Tables · 68% v2   ·   H₀ in km s⁻¹ Mpc⁻¹   ·   common final components; correlated results*

## 16 · One tag, two lensing likelihoods (Q&A)

These are grid examples, not both in the baseline PDF. The distinction is conditional on the presence of CMB spectra; check the configuration for unusual combinations. The lensing reconstruction is not an independent second measurement merely because the likelihood changes.

*ESA · Cosmological Parameters, 2018 notes   /   CosmoMC settings_planck_2018.py*

## 17 · What exactly was matched? (Q&A)

The executable query uses two NOT EXISTS clauses to implement set equality. Then it checks membership in the post stage. Seven likelihoods: Plik, Commander, SimAll, lensing, BOSS DR12, MGS, 6dFGS. This does not resolve implicit model priors or estimate the effective sample size after reweighting.

*kg/pla/page27.rq   ·   kg/pla/results/baseline.ttl   ·   the published baseline PDF defines the search space*

## 18 · Where does the evidence stop? (Q&A)

The baseline PDF is one product of a larger archive. The 16 illustrative configurations are distinct from the 332 documented headings. Detailed overlaps and per-run settings need expert confirmation. Double-check any new mapping before using it for scientific inference.

*ESA Planck Legacy Archive   ·   CosmoMC 83f00ac   ·   DESI 2024 VI and DESI DR2 cosmology*
