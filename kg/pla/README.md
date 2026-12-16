# Worked example: the Planck Legacy Archive parameter table

The Planck Legacy Archive (PLA) page
[Cosmological Parameters](https://wiki.cosmos.esa.int/planck-legacy-archive/index.php?title=Cosmological_Parameters)
lists about twenty dataset tags (`plikHM`, `lowE`, `BAO`, `Riess18`, ...) and a grid of MCMC chains
whose names are built from them, for example `base_mnu_plikHM_TTTEEE_lowl_lowE_BAO_post_Pantheon18`.
The table is already a community glossary with a naming convention. This folder turns it into
CosmoOnto data, one rung at a time:

| rung | what it is here | file |
|---|---|---|
| glossary | the 20 tags with the table's own definitions, as SKOS concepts | `pla_2018.yaml` `tags` |
| taxonomy | tags grouped under broader concepts (Planck high-ℓ, BAO, priors, ...) | `pla_2018.yaml` `groups` |
| ontology | each tag mapped to likelihoods or priors, the data products they evaluate, releases, and which products share observations | `pla_2018.yaml` rest |
| convention | the chain-name grammar, parsed into an inference process with a data combination | `build_pla.py` `parse_chain_name` |

```bash
python kg/pla/build_pla.py      # writes pla-2018.ttl and results/shared-data.md
python -m pytest tests/test_pla.py
```

Sources: the tag definitions are copied verbatim from the PLA table. Everything else comes from
the CosmoMC script that generates the grid,
[`python/planck/settings_planck_2018.py`](https://github.com/cmbant/CosmoMC/blob/master/python/planck/settings_planck_2018.py),
and the `batch3/*.ini` files it uses. Text written by CosmoOnto carries a `skos:editorialNote`.

## How the tags map

| tag | CosmoOnto class | component(s) | data product | release |
|---|---|---|---|---|
| plikHM | Likelihood | plikHM_TT, plikHM_TTTEEE | plik half-mission spectra | Planck 2018 PR3 |
| CamSpecHM | Likelihood | CamSpecHM_TT, CamSpecHM_TTTEEE | CamSpec half-mission spectra | Planck 2018 PR3 |
| CleanedCamSpecHM | Likelihood | CleanedCamSpecHM_TT | CamSpec cleaned TT | Planck 2018 PR3 |
| lowl | Likelihood | lowl (Commander) | low-ℓ TT | Planck 2018 PR3 |
| lowE | Likelihood | lowE (SimAll) | low-ℓ EE | Planck 2018 PR3 |
| lensing | Likelihood | lensing **or** lensonly, by context | SMICA lensing reconstruction | Planck 2018 PR3 |
| zre6p5, reion | PriorSpecification | prior on z_re | | |
| theta | PriorSpecification | prior on θMC | | |
| lenspriors | PriorSpecification | priors on ns, Ωbh², H0, τ fixed | | |
| DESpriors | PriorSpecification | priors on Ωm, Ωb, H0, As, YP, Σmν | | |
| BAO | Likelihood (three) | BAO_DR12, BAO_MGS, BAO_6DF | three BAO products | BOSS DR12, SDSS DR7, 6dFGS |
| Pantheon18, JLA | Likelihood | one each | SN Ia samples | Pantheon, JLA |
| Riess18 | Likelihood | Riess18 (H0 = 73.45 ± 1.66) | local H0 | Riess et al. 2018a |
| BK15 | Likelihood | BK15 | B-mode spectra | BK15 |
| WMAP | Likelihood | WMAP | WMAP 9-year | WMAP 9-year |
| DES, DESlens, DESwt | Likelihood | one each | 3x2pt, shear, ggl+clustering | DES Y1 |

The spectra tags (TT, TE, EE, TTTEEE) and model tags (base, mnu, nnu, omegak, w, wa, r, nrun,
Alens, yhe) are in two further SKOS schemes. A chain becomes:

```
pla:chain/base_mnu_plikHM_TTTEEE_lowl_lowE_BAO_post_Pantheon18
    a cosmo:InferenceProcess ;
    cosmo:assumesModel        pla:model/base_mnu ;          # hasParameter Σmν
    cosmo:usesDataCombination pla:combination/... .
pla:combination/...  a cosmo:DataCombination ;
    cosmo:hasComponent               plikHM_TTTEEE, lowl, lowE, BAO_DR12, BAO_MGS, BAO_6DF ;
    cosmo:addedByImportanceSampling  Pantheon18 .
```

## New ontology terms (minimal)

`DataCombination`, `hasComponent`, `addedByImportanceSampling`, `usesDataCombination`, `priorOn`,
`hasTag` (subproperty of `dcterms:subject`, points at the SKOS tag), `subsetOf` (transitive,
implies `overlapsObservationsWith`) and `spectraSelection`. Shapes in `kg/shapes/pla-shapes.ttl`.

## What encoding the table showed (the gap, concretely)

1. **One tag, two likelihoods.** `lensing` means `lensing.ini` when CMB power spectra are in the
   fit and the CMB-marginalised `lensonly.ini` when they are not. The name alone does not say.
2. **Tags are not versioned.** In the 2015 grid `BAO` was DR11 + 6dF + MGS; in 2018 it is
   DR12 + 6dF + MGS. `plikHM` and `lensing` also changed between releases under the same name.
3. **A tag can be a bundle.** `BAO` is three likelihoods from three surveys and releases.
4. **The table's summary is not the selection.** `plikHM` says 30 ≤ ℓ ≤ 2508, which is the TT
   range; the per-spectrum and per-frequency cuts live in the likelihood files.
5. **Priors and data share one namespace.** `theta`, `lenspriors` and `DESpriors` sit in the
   data part of chain names; `lenspriors` also fixes τ = 0.055.
6. **Sampled versus reweighted.** Everything after `_post_` was importance sampled. That is
   recorded in the name but in no metadata a machine can query.
7. **Shared data is nowhere in the table.** plik, CamSpec and cleaned CamSpec use the same
   half-mission maps; DESlens and DESwt are subsets of DES and share source galaxies; Pantheon
   contains most of JLA; BK15 uses Planck and WMAP maps. See `results/shared-data.md`.
8. **Correlation without shared observations has no term yet.** Planck and WMAP see the same
   CMB sky; Planck lensing and DES see the same large-scale structure. `overlapsObservationsWith`
   correctly does not link them, and CosmoOnto has nothing else to say about them yet.

Open items for the author: re-check the definitions against the live wiki page (the sandbox
cannot reach it), confirm the overlap judgements in `overlap_groups`, decide on the
`not_asserted` pairs (Riess18 vs Pantheon in particular), and decide whether item 8 needs a term.
