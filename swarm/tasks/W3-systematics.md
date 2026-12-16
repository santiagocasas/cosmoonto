# W3: tension systematics catalogue, one topic per output file

Job item: one topic from the list below. Read the corpus papers named in the job (those in the
compilation that touch the topic). Write `swarm/out/W3/<topic>.yaml`.

Topics:
- `sn-calibrators`: Cepheid, TRGB, JAGB, Mira calibration of SN Ia; which hosts are shared.
- `geometric-anchors`: NGC 4258, LMC detached eclipsing binaries, Milky Way parallaxes.
- `sn-samples`: Pantheon+, Union3, DES-SN5YR: which supernovae are shared between samples, and
  whether calibrator SNe and Hubble-flow SNe are one data product or two (the open slide-5 question).
- `bbn-prior`: omega_b priors from BBN (which code, which D/H measurement, which nuclear rates).
- `bao-assumptions`: fiducial cosmology, sound horizon (rd) treatment, theta* prior.
- `cmb-likelihoods`: Plik vs CamSpec vs HiLLiPoP, lensing likelihood, multipole cuts.
- `neutrinos`: fixed 0.06 eV vs free sum mnu, and its effect on H0 and w0, wa.

## Format

```yaml
topic: sn-calibrators
entries:
  - choice: "Cepheid vs TRGB calibration of the SN Ia absolute magnitude"
    options: [cepheid, trgb, jagb]
    used_by: {cepheid: [shoes-2022], trgb: [cchp-2025-trgb]}   # analysis ids from h0_w0wa.yaml
    shared_data: "<what the options have in common, e.g. same Hubble-flow SNe>"
    reported_shifts:
      - parameter: H0
        delta: <number or null>
        claims: [<claim in the shared format, with quote>]
    data_product_view: "<one sentence: should these be one data product or two in the graph, and why>"
claims: []          # any further claims, shared format
```

Keep `data_product_view` to what the papers support; mark your own judgement as such.

{{RULES}}
