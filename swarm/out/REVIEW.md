# Swarm review

Status legend: OK = quote found in paper and value in quote. Anything else needs a look before ticking.

## W1: compilation rows checked against papers

### act-dr6-ede

- constraints.H0.value: check verbatim quote/length
- constraints.H0.err_plus: check verbatim quote/length
- constraints.H0.err_minus: check verbatim quote/length
- cl: check verbatim quote/length
- statistic: VALUE_NOT_IN_QUOTE
- datasets: QUOTE_NOT_FOUND
- to_verify.dataset combination for the EDE fit: BAD_FIELD
- to_verify.EDE priors: null
- to_verify.codes: check agreement
- to_verify.codes: BAD_FIELD

| ok? | field | in yaml | agent | status | where | quote |
|---|---|---|---|---|---|---|
| [ ] | constraints.H0.value | 69.9 | 69.9 | OK | Section 5.2 (Early Dark Energy), Eq. 14 | `H_0 &=& 69.9^{+0.8}_{-1.5} \quad (68\%, \pactlb)`  |
| [ ] | constraints.H0.err_plus | 0.8 | 0.8 | OK | Section 5.2 (Early Dark Energy), Eq. 14 | `H_0 &=& 69.9^{+0.8}_{-1.5} \quad (68\%, \pactlb)`  |
| [ ] | constraints.H0.err_minus | 1.5 | 1.5 | OK | Section 5.2 (Early Dark Energy), Eq. 14 | `H_0 &=& 69.9^{+0.8}_{-1.5} \quad (68\%, \pactlb)`  |
| [ ] | cl |  | 68 | OK | Section 5.2 (Early Dark Energy), Eq. 14 | `H_0 &=& 69.9^{+0.8}_{-1.5} \quad (68\%, \pactlb)`  |
| [ ] | statistic | posterior | posterior | VALUE_NOT_IN_QUOTE | Section 4 (Analysis methodology) | `Marginalized confidence intervals (for two-tailed limits) are calculated with the standard credible-interval approach, i.e., the interval between the two points with highest equal marginalized probability density.` The paper defines the reported intervals as marginalized credible intervals (posterior). |
| [ ] | datasets | ['act-dr6-ttteee', 'planck-large-scale'… | ['ACT DR6 TT/TE/EE', 'Planck large-scal… | QUOTE_NOT_FOUND | Section 3 (Data) and Section 5.2 (Early Dark Energy) | `labeled \pactlb... include ACT and \Planck\ CMB lensing data and baryon acoustic oscillation data from DESI Year-1` The label \pactlb corresponds to the combination of ACT DR6, Planck legacy, CMB lensing (ACT+Planck), and DESI BAO. |
| [ ] | to_verify.dataset combination for the EDE fit |  | \pactlb | BAD_FIELD | Section 5.2 (Early Dark Energy) | `When we also include CMB lensing and BAO data, we obtain... H_0 &=& 69.9^{+0.8}_{-1.5} \quad (68\%, \pactlb)` The specific fit yielding H0=69.9 uses the \pactlb dataset combination. |
| [ ] | to_verify.EDE priors |  |  | BAD_FIELD | Section 5.2 (Early Dark Energy) | `not stated` The provided excerpts do not explicitly list the prior ranges for EDE parameters (e.g., f_EDE, z_c) in the text, though they are likely in the full paper or appendices. The YAML lists external_priors as empty, which is consistent with the … |
| [ ] | to_verify.codes |  | {'sampler': 'Cobaya', 'boltzmann': 'cam… **differs** | BAD_FIELD | Section 4 (Analysis methodology) | `coupled to \href{https://cobaya.readthedocs.io/en/latest/}{\texttt{Cobaya}}... coupled to the Einstein-Boltzmann codes... \texttt{camb}... or... \texttt{class}... likelihood, \texttt{MFLike}, and a CMB-only... likelihood, \texttt{ACT-lite}` The YAML has empty codes, but the paper explicitly states Cobaya, camb/class, and MFLike/ACT-lite are used. The YAML field 'codes' is empty, so agrees_with_yaml is false if we consider the presence of codes in the paper vs empty in YAML, b… |

### act-dr6-pact-lb

- statistic: null
- cl: null
- neutrinos.sum_mnu: VALUE_NOT_IN_QUOTE
- codes.sampler: check agreement
- codes.boltzmann: check agreement
- codes.likelihood: check agreement
- codes.likelihood: check agreement
- codes.likelihood: VALUE_NOT_IN_QUOTE
- codes.likelihood: check agreement
- datasets: VALUE_NOT_IN_QUOTE
- statistic: first pass reported ['posterior-mean']; compare attempts
- datasets: first pass reported ['P-ACT+CMB lensing from ACT and Planck+BAO data from DESI DR1']; compare attempts
- cl: first pass reported [68]; compare attempts
- neutrinos.sum_mnu: first pass reported [0.06]; compare attempts
- model: first pass reported ['flat-LCDM']; compare attempts
- to_verify.neutrinos: omitted by verifier; compare attempts
- to_verify.codes: omitted by verifier; compare attempts
- to_verify.exact Planck multipole cut in P-ACT: omitted by verifier; compare attempts

| ok? | field | in yaml | agent | status | where | quote |
|---|---|---|---|---|---|---|
| [ ] | statistic | posterior-mean |  **differs** | NULL_STATED | Joint results from ACT and Planck, line 1046; main-table caption, line 974 | `The marginalized constraints for these data are given in Table \ref{tab:lcdm_params}, and in Appendix \ref{apx:param_tables}.` not stated: the paper calls these marginalized constraints but does not identify the quoted central value as a posterior mean, median, best fit/MAP, or profile maximum. Thus posterior-mean is unconfirmed. |
| [ ] | datasets | ['act-dr6-ttteee', 'planck-large-scale'… | ['P-ACT-LB', 'ACT', '\\Planck\\ Sroll2 … | OK | Table tab:lcdm_params caption, line 974; dataset definitions, lines 840 and 854 | `from the ACT data (including the \Planck\ Sroll2 large-scale EE data to constrain the optical depth), and its combination with \WMAP\ (W-ACT), $\ell<1000$ \Planck\ data (P-ACT), and CMB lensing from ACT and Planck and BAO data from DESI DR1 (P-ACT-LB).` P-ACT uses ACT DR6 TT/TE/EE, Planck_cut PR3 plik_lite, low-ell Planck temperature, and Sroll2 low-ell polarization. LB adds the joint ACT DR6 and Planck PR4 lensing bandpowers and DESI DR1 BAO, matching the YAML components. |
| [ ] | cl |  |  **differs** | NULL_STATED | P-ACT-LB main-table caption and joint-results discussion, lines 974 and 1046 | `The marginalized constraints for these data are given in Table \ref{tab:lcdm_params}, and in Appendix \ref{apx:param_tables}.` not stated in the supplied text for this P-ACT-LB H0 constraint. The explicit 68% caption at line 1060 concerns separate P-ACT TT/TE/EE splits, so no confidence interval is inferred by convention. |
| [ ] | constraints.H0.value | 68.22 | 68.22 | OK | Implications for cosmological tensions, displayed P-ACT-LB equation, line 1082; also abstract line … | `H_0=68.22\pm0.36~{\rm km/s/Mpc} \ (\pactlb)` The abstract, summary, and displayed result agree to the same digits. The main results table is an embedded PDF in text.txt, so its numeric row cannot be read independently. Other numbers are different combinations: P-ACT gives 67.62+/-0.5… |
| [ ] | constraints.H0.err_plus | 0.36 | 0.36 | OK | Implications for cosmological tensions, displayed P-ACT-LB equation, line 1082; symmetric published… | `H_0=68.22\pm0.36~{\rm km/s/Mpc} \ (\pactlb)` The paper publishes a symmetric +/-0.36 error; the positive magnitude is recorded. The abstract and summary repeat the same precision. |
| [ ] | constraints.H0.err_minus | 0.36 | 0.36 | OK | Implications for cosmological tensions, displayed P-ACT-LB equation, line 1082; symmetric published… | `H_0=68.22\pm0.36~{\rm km/s/Mpc} \ (\pactlb)` The paper publishes a symmetric +/-0.36 error; the positive magnitude is recorded. The abstract and summary repeat the same precision. |
| [ ] | model | flat-LCDM | spatially flat universe | OK | Methods, The lensed CMB theory, line 862 | `We assume a spatially flat universe with adiabatic power-law scalar fluctuations, including three neutrinos species with a total mass sum of $0.06$~eV carried by one massive eigenstate` The same methods paragraph identifies the baseline theoretical model as \LCDM, so this agrees with flat-LCDM. |
| [ ] | neutrinos.sum_mnu | fixed | fixed | VALUE_NOT_IN_QUOTE | Methods, The lensed CMB theory, line 862 | `We assume a spatially flat universe with adiabatic power-law scalar fluctuations, including three neutrinos species with a total mass sum of $0.06$~eV carried by one massive eigenstate` The total neutrino mass is assumed rather than sampled; three species are included, with the total mass carried by one massive eigenstate. |
| [ ] | neutrinos.value_eV | 0.06 | 0.06 | OK | Methods, The lensed CMB theory, line 862; unscaled value in eV | `including three neutrinos species with a total mass sum of $0.06$~eV carried by one massive eigenstate` Published total mass sum is 0.06 eV, with no parameter rescaling. |
| [ ] | codes.sampler |  | Cobaya **differs** | OK | Methods, Parameter extraction and priors, line 870 | `To extract parameter constraints we run MCMC chains with \texttt{Cobaya}` The paper explicitly uses Cobaya for MCMC parameter extraction, whereas YAML codes is empty. |
| [ ] | codes.boltzmann |  | camb **differs** | OK | Methods, The lensed CMB theory, line 862 | `The lensed theory spectra are computed as part of the \texttt{Cobaya}~\citep{Cobaya} software, which calls \texttt{camb}~\citep{Lewis_camb}` Cobaya calls camb for the lensed theory spectra; this is absent from YAML codes. |
| [ ] | codes.likelihood |  | MFLike **differs** | OK | Methods, Multi-frequency likelihood, line 666; parameter tables, line 1754 | `we use a Gaussian likelihood to describe the multi-frequency power spectra, implemented in the \texttt{MFLike}` MFLike is the ACT multi-frequency likelihood. The appendix states that the reported estimated parameters use the multi-frequency likelihood; YAML codes is empty. |
| [ ] | codes.likelihood |  | plik_lite **differs** | VALUE_NOT_IN_QUOTE | Methods, Combination with Planck or WMAP, line 840 | `We use the \Planck\ {\texttt{plik\_lite}} likelihood which combines the 100, 143 and 217~GHz data and uses the full multipole range of the \Planck\ data to pre-marginalize over foreground contamination.` This is the Planck PR3 likelihood used for the Planck_cut component of P-ACT; it is absent from YAML codes. |
| [ ] | codes.likelihood |  | Sroll2 **differs** | OK | Methods, Combination with Planck or WMAP, lines 838 and 840 | `substituting in the Sroll2 likelihood for low-ell polarization.` P-ACT uses Sroll2 for low-ell polarization. The simplified Gaussian tau prior mentioned at line 838 belongs to the separate ACT+tau-prior combination, not a necessary replacement here. |
| [ ] | datasets | ['act-dr6-ttteee', 'planck-large-scale'… | ['\\Planck$_{\\rm cut}$ high-$\\ell$ TT… | VALUE_NOT_IN_QUOTE | Methods, Combination with Planck or WMAP, line 840 | `includes a ``\Planck$_{\rm cut}$" dataset using \Planck\ high-$\ell$ data at $\ell<1000$ in TT and $\ell<600$ in TE/EE from the \citep{planck_spectra:2019} PR3 likelihood, as well as the low-$\ell$ \Planck\ temperature likelihood and substituting in the Sroll2 likelihood for low-ell polarization.` The exact P-ACT Planck high-ell cuts are ell<1000 in TT and ell<600 in TE/EE. These are upper cuts on the Planck data, distinct from the ACT array-dependent minimum-multipole cuts. |

### act-dr6-pact-lb2

- statistic: null
- datasets: VALUE_NOT_IN_QUOTE
- cl: null
- neutrinos.sum_mnu: VALUE_NOT_IN_QUOTE
- codes.sampler: check agreement
- codes.boltzmann: check agreement
- codes.likelihood: check agreement
- codes.likelihood: check agreement
- codes.likelihood: VALUE_NOT_IN_QUOTE
- statistic: first pass reported ['posterior-mean']; compare attempts
- datasets: first pass reported ['P-ACT-LB2']; compare attempts
- cl: first pass reported [68]; compare attempts
- neutrinos.sum_mnu: first pass reported [0.06]; compare attempts

| ok? | field | in yaml | agent | status | where | quote |
|---|---|---|---|---|---|---|
| [ ] | statistic | posterior-mean |  **differs** | NULL_STATED | Main cosmological-results table caption, Table tab:lcdm_params | `Marginalized constraints on the \LCDM\ sampled and derived parameters from the ACT data` not stated: the text calls these marginalized constraints but does not identify the P-ACT-LB2 H0 central value as a posterior mean or median. MAP best-fitting parameter values are discussed separately and reported on LAMBDA, so the YAML po… |
| [ ] | datasets | ['act-dr6-ttteee', 'planck-large-scale'… | ['P-ACT', 'CMB lensing from ACT and Pla… | VALUE_NOT_IN_QUOTE | Appendix Updates with DESI DR2 data, Figure fig:LCDM_DR2 caption | `for P-ACT combined with CMB lensing from ACT and \Planck, and baryon acoustic oscillation data from DESI DR2 (P-ACT-LB2).` P-ACT is ACT DR6 TT/TE/EE plus Planck_cut PR3 high-ell TT at ell<1000 and TE/EE at ell<600, Planck low-ell temperature, and Sroll2 low-ell polarization. The lensing input is the joint ACT DR6 and Planck PR4 likelihood. This matches the fiv… |
| [ ] | cl |  |  | NULL_STATED | Implications for cosmological tensions, P-ACT-LB2 H_0 equation | `H_0=68.43\pm0.27~{\rm km/s/Mpc} \ (\pactlbb)` not stated: no confidence level is explicitly attached to this P-ACT-LB2 value in text.txt. The explicit 68% statements elsewhere concern ACT subsets or P-ACT TT/TE/EE splits, so no interval is inferred from the symmetric-error convention. |
| [ ] | constraints.H0.value | 68.43 | 68.43 | OK | Implications for cosmological tensions, P-ACT-LB2 H_0 equation, lines 1085-1088 | `H_0=68.43\pm0.27~{\rm km/s/Mpc} \ (\pactlbb)` Units are km/s/Mpc. The abstract, summary footnote, and this main-text equation give identical digits. Other values are for different combinations: 68.22±0.36 for P-ACT-LB with DESI DR1 and 67.62±0.50 for P-ACT; they are not conflicting P-… |
| [ ] | constraints.H0.err_plus | 0.27 | 0.27 | OK | Implications for cosmological tensions, P-ACT-LB2 H_0 equation, lines 1085-1088 | `H_0=68.43\pm0.27~{\rm km/s/Mpc} \ (\pactlbb)` Positive magnitude of the published symmetric uncertainty, in km/s/Mpc; the abstract and summary give the same precision. |
| [ ] | constraints.H0.err_minus | 0.27 | 0.27 | OK | Implications for cosmological tensions, P-ACT-LB2 H_0 equation, lines 1085-1088 | `H_0=68.43\pm0.27~{\rm km/s/Mpc} \ (\pactlbb)` Positive magnitude of the published symmetric uncertainty, in km/s/Mpc; the abstract and summary give the same precision. |
| [ ] | neutrinos.sum_mnu | fixed | fixed | VALUE_NOT_IN_QUOTE | The lensed CMB theory, baseline model assumptions | `including three neutrinos species with a total mass sum of $0.06$~eV carried by one massive eigenstate` The baseline model assumes this total mass while varying the six basic LCDM parameters; it is therefore fixed, as in the YAML. |
| [ ] | neutrinos.value_eV | 0.06 | 0.06 | OK | The lensed CMB theory, baseline model assumptions; mass in eV | `including three neutrinos species with a total mass sum of $0.06$~eV carried by one massive eigenstate` The paper specifies three neutrino species, with the total 0.06 eV carried by one massive eigenstate. |
| [ ] | codes.sampler |  | Cobaya **differs** | OK | Parameter extraction and priors | `To extract parameter constraints we run MCMC chains with \texttt{Cobaya}` The sampler is Cobaya MCMC, with R-1<0.01; codes is empty in the YAML. |
| [ ] | codes.boltzmann |  | camb **differs** | OK | The lensed CMB theory | `The lensed theory spectra are computed as part of the \texttt{Cobaya}~\citep{Cobaya} software, which calls \texttt{camb}~\citep{Lewis_camb}` Cobaya calls camb for the theory spectra; codes is empty in the YAML. |
| [ ] | codes.likelihood |  | MFLike **differs** | OK | Multi-frequency likelihood, Section likelihood | `we use a Gaussian likelihood to describe the multi-frequency power spectra, implemented in the \texttt{MFLike}` The reported parameter tables use the multi-frequency likelihood; the text identifies LAT_MFLike version 1.0.0. This likelihood is absent from the empty YAML codes mapping. |
| [ ] | codes.likelihood |  | plik_lite **differs** | VALUE_NOT_IN_QUOTE | Combination with Planck or WMAP, baseline P-ACT definition | `We use the \Planck\ {\texttt{plik\_lite}} likelihood which combines the 100, 143 and 217~GHz data` This is the Planck PR3 component likelihood used in P-ACT; Sroll2 supplies the low-ell polarization constraint. Neither is recorded in the empty YAML codes mapping. |

### cchp-2025-jwst-jagb

- statistic: check agreement
- datasets: check agreement
- cl: null
- statistic: first pass reported ['best-fit']; compare attempts
- datasets: first pass reported ['jwst-jagb+sn-ia-calibrators']; compare attempts
- cl: first pass reported [68]; compare attempts
- ladder.anchors: first pass reported ['ngc4258-maser']; compare attempts

| ok? | field | in yaml | agent | status | where | quote |
|---|---|---|---|---|---|---|
| [ ] | statistic | best-fit | peak marginalized \ho distributions **differs** | OK | Section \ref{sec:mcmc}, paragraph introducing Table \ref{tab:mcmc} | `Using B-band \csp \sn data and the new \jwst data, we obtained the following peak marginalized \ho distributions: 68.81 $\pm$ 1.79 \hounits for the TRGB and 67.80 $\pm$ 1.49 \hounits for JAGB (statistical errors).` The paper calls the central result a peak of the marginalized posterior, not a best fit. It separately states that marginalized parameter fits use the 16th, 50th and 84th percentiles. The 1.49 value here is the unscaled statistical error; … |
| [ ] | datasets | ['jwst-jagb', 'sn-ia-calibrators'] | ['JAGB + \\csp B band', '8 SN calibrato… **differs** | OK | Table \ref{tab:hovalues}, JAGB section, row for 67.80 | `67.80 & +1.50 -1.48 & JAGB + \csp B band ; 8 SN calibrators\tablenotemark{c}, z$>$0.01 & {\ttfamily pymc} \\` The number belongs to JWST JAGB distances tied to the CSP B-band sample, with eight SN calibrators and z>0.01; the YAML dataset labels omit the CSP B-band and sample-selection details. The separate Pantheon+ comparison uses eight calibrato… |
| [ ] | cl |  |  **differs** | NULL_STATED | Section \ref{sec:mcmc}, description of marginalized parameter uncertainties | `The adopted parameter fits are given by the marginalized distributions and uncertainties quoted are 16th, 50th and 84th percentiles.` not stated as a numeric confidence-level percent. Only the percentile convention is given, so no CL percentage is inferred. |
| [ ] | constraints.H0.value | 67.8 | 67.8 | OK | Table \ref{tab:mcmc}, header JAGB$_{JWST}$, H$_0$ row | `H$_0$ (\hounits) & 70.39 $\pm$ 1.22 & 68.81 $\pm$ 1.80 & 67.80 $\pm$ 2.17\tablenotemark{a} & 69.02 $\pm$ 1.56` The main pymc MCMC table and abstract both give 67.80 for JWST-only JAGB; YAML 67.8 is the same value at reduced displayed precision. The separate Pantheon+ JAGB comparison gives 68.80, and the conclusions emphasize the overall adopted TRG… |
| [ ] | constraints.H0.err_stat | 2.17 | 2.17 | OK | Table \ref{tab:mcmc}, header JAGB$_{JWST}$, H$_0$ row and table note a | `H$_0$ (\hounits) & 70.39 $\pm$ 1.22 & 68.81 $\pm$ 1.80 & 67.80 $\pm$ 2.17\tablenotemark{a} & 69.02 $\pm$ 1.56` The main MCMC table gives the adopted scaled statistical error 2.17, matching the abstract and YAML. Conflicting unscaled values appear elsewhere: the Section MCMC text gives 1.49 and Table hovalues gives +1.50/-1.48. The text says the inf… |
| [ ] | constraints.H0.err_sys | 1.64 | 1.64 | OK | Abstract, JWST-only JAGB result | `and \ho = 67.80 $\pm$ 2.17 (stat) $\pm$ 1.64 (sys) \hounits for the JAGB method.` The explicit systematic error in H0 units is 1.64. Table hoerrors instead tabulates the JWST JAGB systematic component as 2.4% and lists an additional sigma_SN term of 1% separately; the YAML field matches the abstract's explicitly named (… |
| [ ] | ladder.anchors | ['ngc4258-maser'] | ['\\ngc~4258'] | OK | Section \ref{sec:overview}, description of Cycle 1 JWST observations and absolute calibration | `In addition, we obtained observations of \ngc~4258, a galaxy that is host to H$_2$O megamasers, and which provides a geometric distance and our absolute calibration.` The quoted main JWST JAGB result is anchored to the NGC 4258 megamaser geometric distance alone. Appendix A describes preliminary Milky Way, LMC and SMC zero-point comparisons, not additional anchors for this quoted main-text H0 value. |

### cchp-2025-jwst-trgb

- statistic: check agreement
- datasets: check agreement
- cl: check agreement
- cl: VALUE_NOT_IN_QUOTE
- constraints.H0.err_stat: check agreement
- ladder.anchors: VALUE_NOT_IN_QUOTE
- constraints.H0.err_stat: first pass reported [1.79]; compare attempts
- statistic: first pass reported ['best-fit']; compare attempts
- datasets: first pass reported ['jwst-trgb+sn-ia-calibrators']; compare attempts
- ladder.anchors: first pass reported ['ngc4258-maser']; compare attempts

| ok? | field | in yaml | agent | status | where | quote |
|---|---|---|---|---|---|---|
| [ ] | statistic | best-fit | peak marginalized \ho distributions **differs** | OK | Section Markov Chain Monte Carlo Analysis, text.txt line 632 | `Using B-band \csp \sn data and the new \jwst data, we obtained the following peak marginalized \ho distributions: 68.81 $\pm$ 1.79 \hounits for the TRGB` The paper calls this the peak of a marginalized distribution, not a best fit. The methods also describe adopted parameter fits using 16th, 50th and 84th percentiles, but the sentence attached to this value explicitly says 'peak marginalize… |
| [ ] | datasets | ['jwst-trgb', 'sn-ia-calibrators'] | ['TRGB + \\csp B band', '11 SN calibrat… **differs** | OK | Table Summary of \ho Values and Statistical Uncertainties, TRGB JWST-only row, text.txt line 701 | `68.81 & +1.80 -1.77 & TRGB + \csp B band ; 11 SN calibrators, \jwst distances only, z$>$0.01 & {\ttfamily pymc} \\` The YAML identifies JWST TRGB and SN-Ia calibrators but omits the CSP B-band data, the 11-calibrator count, and the redshift cut. The conclusions instead emphasize the adopted full HST+JWST sample, which is a different data combination. |
| [ ] | cl |  | 68 **differs** | VALUE_NOT_IN_QUOTE | Section Markov Chain Monte Carlo Analysis, text.txt line 626; percentile endpoints define the centr… | `The adopted parameter fits are given by the marginalized distributions and uncertainties quoted are 16th, 50th and 84th percentiles.` The YAML has no confidence-level field. The explicitly quoted 16th and 84th percentile endpoints define a central 68% interval; the paper does not separately print '68%'. |
| [ ] | constraints.H0.value | 68.81 | 68.81 | OK | Table pymc MCMC Parameter Output, TRGB$_{JWST}$ column, H$_0$ row, text.txt line 667 | `H$_0$ (\hounits) & 70.39 $\pm$ 1.22 & 68.81 $\pm$ 1.80 & 67.80 $\pm$ 2.17\tablenotemark{a} & 69.02 $\pm$ 1.56` The abstract and MCMC prose also give 68.81. The conclusions quote a different adopted result for the full HST+JWST sample, not for this JWST-only analysis. |
| [ ] | constraints.H0.err_stat | 1.79 | 1.8 **differs** | OK | Table pymc MCMC Parameter Output, TRGB$_{JWST}$ column, H$_0$ row, text.txt line 667 | `H$_0$ (\hounits) & 70.39 $\pm$ 1.22 & 68.81 $\pm$ 1.80 & 67.80 $\pm$ 2.17\tablenotemark{a} & 69.02 $\pm$ 1.56` The preferred main MCMC table gives 1.80, whereas the YAML, abstract, and MCMC prose give 1.79. The separate summary of H0 values gives asymmetric statistical errors of +1.80 and -1.77 for this row. |
| [ ] | constraints.H0.err_sys | 1.32 | 1.32 | OK | Abstract, text.txt line 99 | `Based on our new \jwst data only, and tying into \sne, we find values of \ho = 68.81 $\pm$ 1.79 (stat) $\pm$ 1.32 (sys) for the TRGB` The absolute systematic uncertainty of 1.32 is quoted in the abstract. The Error Budget separately lists a 1.9% systematic error for JWST TRGB; no alternative absolute JWST-only systematic value is stated there. |
| [ ] | ladder.anchors | ['ngc4258-maser'] | ['ngc4258-maser'] | VALUE_NOT_IN_QUOTE | Section The Chicago-Carnegie Hubble Program: An Overview, text.txt line 163 | `In addition, we obtained observations of \ngc~4258, a galaxy that is host to H$_2$O megamasers, and which provides a geometric distance and our absolute calibration.` The JWST-only calibration uses NGC 4258 alone, with its geometric maser distance. Other anchors discussed elsewhere in the paper belong to external checks or the earlier HST calibration, not this analysis. |

### cchp-2025-trgb

- statistic: VALUE_NOT_IN_QUOTE
- datasets: VALUE_NOT_IN_QUOTE
- cl: VALUE_NOT_IN_QUOTE
- ladder.anchors: VALUE_NOT_IN_QUOTE
- SN Ia sample used in the Hubble flow: check agreement
- SN Ia sample used in the Hubble flow: BAD_FIELD

| ok? | field | in yaml | agent | status | where | quote |
|---|---|---|---|---|---|---|
| [ ] | statistic | best-fit | best-fit | VALUE_NOT_IN_QUOTE | abstract | `Our current best (highest precision) estimate is \ho = 70.39 $\pm$ 1.22 (stat) $\pm$ 1.33 (sys) $\pm$ 0.70 ($\sigma_{SN})$, based on the TRGB method alone` The paper describes this as the "best (highest precision) estimate" and "best current estimate". |
| [ ] | datasets | ['hst-trgb', 'jwst-trgb', 'sn-ia-calibr… | ['hst-trgb', 'jwst-trgb', 'sn-ia-calibr… | VALUE_NOT_IN_QUOTE | abstract | `based on the TRGB method alone, with a total of 24 \sn calibrators from both \hst and \jwst data.` The paper specifies the combination of HST and JWST TRGB data with 24 SN calibrators. |
| [ ] | cl |  | 68 | VALUE_NOT_IN_QUOTE | sec:mcmc | `The adopted parameter fits are given by the marginalized distributions and uncertainties quoted are 16th, 50th and 84th percentiles.` 16th-84th percentiles correspond to 1-sigma (68%) confidence level. |
| [ ] | constraints.H0.value | 70.39 | 70.39 | OK | tab:mcmc | `H$_0$ (\hounits) & 70.39 $\pm$ 1.22` Value matches the main results table (Table 1) and abstract. |
| [ ] | constraints.H0.err_stat | 1.22 | 1.22 | OK | tab:mcmc | `H$_0$ (\hounits) & 70.39 $\pm$ 1.22` Statistical error matches the main results table (Table 1) and abstract. |
| [ ] | constraints.H0.err_sys | 1.33 | 1.33 | OK | abstract | `\ho = 70.39 $\pm$ 1.22 (stat) $\pm$ 1.33 (sys) $\pm$ 0.70 ($\sigma_{SN})$` Systematic error is stated in the abstract and summary text, not explicitly in the MCMC table which lists only statistical error. |
| [ ] | constraints.H0.err_other | 0.7 | 0.7 | OK | abstract | `\ho = 70.39 $\pm$ 1.22 (stat) $\pm$ 1.33 (sys) $\pm$ 0.70 ($\sigma_{SN})$` The third error term is labeled $\sigma_{SN}$ in the abstract. |
| [ ] | ladder.anchors | ['ngc4258-maser'] | ngc4258-maser | VALUE_NOT_IN_QUOTE | abstract | `It also includes the galaxy \ngc 4258, whose geometric distance provides the zero-point calibration.` NGC 4258 is identified as the geometric anchor. |
| [ ] | SN Ia sample used in the Hubble flow |  | Carnegie Supernova Program (CSP) **differs** | BAD_FIELD | sec:h0 | `In this paper, we apply our independent TRGB and JAGB star distances to two samples of distant supernovae: 1) the (\csp) \citep{uddin_2024} and 2) the Pantheon+ sample` The primary result (70.39) is based on the CSP sample (specifically B-band CSP). Pantheon+ is used for comparison. The YAML does not specify the SN sample, but the paper explicitly uses CSP for the main H0 determination. |

### cmb-spa

- statistic: VALUE_NOT_IN_QUOTE
- datasets: VALUE_NOT_IN_QUOTE
- neutrinos.sum_mnu: VALUE_NOT_IN_QUOTE
- codes.sampler: check agreement
- codes.boltzmann: check agreement
- codes.boltzmann: VALUE_NOT_IN_QUOTE
- codes.likelihood: check agreement
- codes.likelihood: VALUE_NOT_IN_QUOTE
- model: VALUE_NOT_IN_QUOTE
- unanswered: neutrinos
- unanswered: codes
- unanswered: datasets

| ok? | field | in yaml | agent | status | where | quote |
|---|---|---|---|---|---|---|
| [ ] | statistic | posterior-mean | posterior mean | VALUE_NOT_IN_QUOTE | Section 5.1 (Initial cosmological results) / Figure 10 caption | `The black bar indicates the mean value of the posterior` The paper explicitly states that the black bar in the parameter plots indicates the mean value of the posterior. The abstract and text report values as $H_0 = 67.19 \pm 0.38$, which corresponds to the mean and standard deviation. |
| [ ] | datasets | ['spt3g-d1-ttteee', 'act-dr6-ttteee', '… | ['SPT-3G D1 TTTEEE', 'SPT-3G D1 PP (len… | VALUE_NOT_IN_QUOTE | Table 1 (Summary of data sets used in the analysis) | `{\cmball} & \cmball{} \T\&\E{} + \cmball{} \PP{}\\` The YAML lists `spt3g-d1-ttteee`, `act-dr6-ttteee`, `planck-2018-ttteee`, and `cmb-lensing`. The paper defines `\cmball` as the combination of SPT, ACT, and Planck primary (TTTEEE) and lensing (PP) data. The YAML `cmb-lensing` likely refer… |
| [ ] | cl |  | 68 | OK | Figure 10 caption / Section 5.1 | `We show the 68\% and 95\% confidence regions as the filled contours and whiskers, respectively.` The standard reporting convention in this paper for the quoted error bars (e.g., $67.19 \pm 0.38$) is the 68% confidence level (1 sigma). |
| [ ] | constraints.H0.value | 67.19 | 67.19 | OK | Abstract / Section 5.1 | `The combination of these three CMB experiments yields the tightest CMB constraints to date, with $H_0=\replace{67.24\pm0.35}{67.19\pm0.38}\,\kmsmpc$` The abstract contains a LaTeX `\replace` command indicating the published version uses 67.19, while the previous version (v1) used 67.24. The YAML correctly uses the published value 67.19. |
| [ ] | constraints.H0.err_plus | 0.38 | 0.38 | OK | Abstract / Section 5.1 | `with $H_0=\replace{67.24\pm0.35}{67.19\pm0.38}\,\kmsmpc$` The error is symmetric in the published version. |
| [ ] | constraints.H0.err_minus | 0.38 | 0.38 | OK | Abstract / Section 5.1 | `with $H_0=\replace{67.24\pm0.35}{67.19\pm0.38}\,\kmsmpc$` The error is symmetric in the published version. |
| [ ] | neutrinos.sum_mnu | fixed | 0.06 | VALUE_NOT_IN_QUOTE | Section 5.1 (Initial cosmological results) / Table 1 context | `We impose a Gaussian prior on $\taureio \sim \mathcal{N}(0.051, 0.006)$ based on~\citep{planck20-57} unless stated otherwise.` Value 0.06 not explicitly stated in provided excerpts, though standard for this analysis. |
| [ ] | codes.sampler |  | cobaya **differs** | OK | Section 5 (Cosmological constraints) | `For the analyses presented here, we explore parameter posteriors via a Markov Chain Monte Carlo (MCMC) approach using \cobaya{}~\citep{torrado21}.` The YAML `codes` field is empty `{}`. The paper explicitly names `cobaya`. This is a discrepancy. |
| [ ] | codes.boltzmann |  | class, camb **differs** | VALUE_NOT_IN_QUOTE | Section 5 (Cosmological constraints) | `We used \class\ v3.2.3~\citep{blas11} and \camb\ v1.5.8~\citep{lewis11b}` The YAML `codes` field is empty `{}`. The paper explicitly names `class` and `camb`. This is a discrepancy. |
| [ ] | codes.likelihood |  | sptlite, clipy, ACT-lite **differs** | VALUE_NOT_IN_QUOTE | Section 5.1 / Section 5.2 | `Almost all of the SPT results in this section are run with the \sptlite{} likelihood` The YAML `codes` field is empty `{}`. The paper explicitly names `sptlite`, `clipy` (for Planck), and `ACT-lite`. This is a discrepancy. |
| [ ] | model | flat-LCDM | flat-LCDM | VALUE_NOT_IN_QUOTE | Abstract | `we find parameters for the standard \lcdm\ model consistent with \planck\ and ACT DR6` The paper refers to the "standard \lcdm\ model". The YAML specifies `flat-LCDM`. This is consistent. |

### des-all-desi-dr2-cmb-w0wa

- source.arxiv: null
- neutrinos.sum_mnu: check agreement
- codes.sampler: check agreement
- codes.boltzmann: null
- codes.likelihood: null
- model: check agreement
- model: VALUE_NOT_IN_QUOTE
- external_priors: null
- datasets: first pass reported ['3x2pt+SN+DES BAO+DESI BAO+CMB']; compare attempts
- codes.sampler: first pass reported ['Nautilus']; compare attempts
- external_priors: first pass reported [[]]; compare attempts
- model: first pass reported ['flat-w0waCDM']; compare attempts
- to_verify.arXiv id: omitted by verifier; compare attempts
- to_verify.which CMB datasets: omitted by verifier; compare attempts
- to_verify.neutrinos: omitted by verifier; compare attempts
- to_verify.codes: omitted by verifier; compare attempts

| ok? | field | in yaml | agent | status | where | quote |
|---|---|---|---|---|---|---|
| [ ] | statistic | posterior | posterior mean | OK | Results, general parameter-estimation convention preceding the reported constraints | `Unless otherwise stated, all parameter constraints are quoted as the posterior mean in each parameter with the 68\% credible level (C.L.) of posterior volume.` The YAML value posterior is consistent but less specific. The table also reports MAP values in parentheses; those are not the quoted constraints. |
| [ ] | datasets | ['des-dovekie', 'des-y6-bao', 'des-y6-3… | ['All DES', 'DESI BAO', 'CMB'] | OK | Results, dataset label attached to the baseline w0-wa constraint | `{All DES + DESI BAO + CMB\\(68\% C.L.),}` All DES means 3x2pt + SN + DES BAO; SN is DES-Dovekie. When combined with DESI DR2 BAO, DES BAO excludes the overlapping area. CMB means the primary-CMB combination detailed in the separate CMB claim. No CMB lensing is included. |
| [ ] | cl |  | 68 | OK | Results, general credible-level convention | `Unless otherwise stated, all parameter constraints are quoted as the posterior mean in each parameter with the 68\% credible level (C.L.) of posterior volume.` The reported central values and error magnitudes use the 68 percent credible level. |
| [ ] | constraints.w0.value | -0.82 | -0.82 | OK | Supplemental Material, Table tab:full_params, All data (All DES + DESI BAO + CMB) row, w0 column; p… | `$-0.82 \pm 0.05$ \\ $(-0.78)$` The main table, abstract, Results equation, and conclusions agree. The parenthetical -0.78 is the MAP, not the posterior mean. The alternative varying-neutrino-mass test reports w0=-0.80 with symmetric 0.06 errors and is not the baseline. |
| [ ] | constraints.w0.err_plus | 0.05 | 0.05 | OK | Supplemental Material, Table tab:full_params, All data row, w0 column; positive magnitude of the sy… | `$-0.82 \pm 0.05$ \\ $(-0.78)$` The symmetric table uncertainty gives equal positive error magnitudes; the abstract, Results equation, and conclusions agree. |
| [ ] | constraints.w0.err_minus | 0.05 | 0.05 | OK | Supplemental Material, Table tab:full_params, All data row, w0 column; magnitude of the symmetric 6… | `$-0.82 \pm 0.05$ \\ $(-0.78)$` The symmetric table uncertainty gives equal positive error magnitudes; the abstract, Results equation, and conclusions agree. |
| [ ] | constraints.wa.value | -0.63 | -0.63 | OK | Supplemental Material, Table tab:full_params, All data (All DES + DESI BAO + CMB) row, wa column; p… | `$-0.63^{+0.21}_{-0.18}$ \\ $(-0.75)$` The main table, abstract, Results equation, and conclusions agree. The parenthetical -0.75 is the MAP. The alternative varying-neutrino-mass test reports wa=-0.74 with errors +0.25/-0.21 and is not the baseline. |
| [ ] | constraints.wa.err_plus | 0.21 | 0.21 | OK | Supplemental Material, Table tab:full_params, All data row, wa column; upper 68 percent error magni… | `$-0.63^{+0.21}_{-0.18}$ \\ $(-0.75)$` Matches the abstract, Results equation, conclusions, and main parameter table. |
| [ ] | constraints.wa.err_minus | 0.18 | 0.18 | OK | Supplemental Material, Table tab:full_params, All data row, wa column; lower 68 percent error magni… | `$-0.63^{+0.21}_{-0.18}$ \\ $(-0.75)$` Matches the abstract, Results equation, conclusions, and main parameter table. |
| [ ] | source.arxiv | 2605.27221 |  **differs** | NULL_STATED | Paper header and preprint identifiers | `\preprint{DES-2026-0979}` not stated: the supplied text contains DES and Fermilab preprint identifiers but no arXiv identifier. |
| [ ] | datasets | ['des-dovekie', 'des-y6-bao', 'des-y6-3… | ['\\textit{Planck} collaboration Public… | OK | Datasets, External Data, primary-CMB combination | `Additionally, we consider CMB temperature and polarization (TT, EE and TE) anisotropy power spectra from the \textit{Planck} collaboration Public Release 3 (PR3)~\cite{Planck2020_cosmo}, the Atacama Cosmology Telescope DR6~\cite{ACTDR6}, and South Pole Telescope SPT-3G DR1~\cite{SPT3G-DR1}.` These TT, EE, and TE spectra comprise cmb-primary. CMB lensing is explicitly excluded. |
| [ ] | neutrinos.sum_mnu |  | 0.06 **differs** | OK | Datasets, DES 3x2pt methods; fixed baseline sum of neutrino masses in eV, not a Gaussian prior mean | `(4) we fix the sum of neutrino masses to $\sum m_\nu = 0.06\,\mathrm{eV}$, to reduce projection effects in the marginalized posteriors.` The baseline fixes sum_mnu at 0.06 eV; the YAML does not record this. A separate robustness test varies sum_mnu with a uniform prior above 0.06 eV and obtains an upper bound of 0.18 eV at 95 percent CL, with different w0 and wa values. |
| [ ] | codes.sampler |  | Nautilus nested sampler **differs** | OK | Results, parameter-inference method | `We use the Nautilus nested sampler \cite{Lange2023} for all parameter inference reported here.` Nautilus is explicitly identified; the YAML codes mapping is empty. |
| [ ] | codes.boltzmann |  |  **differs** | NULL_STATED | Results, parameter-inference method; no Boltzmann code is identified in the supplied text | `We use the Nautilus nested sampler \cite{Lange2023} for all parameter inference reported here.` not stated: only the sampler is explicitly identified in the analysis text. |
| [ ] | codes.likelihood |  |  **differs** | NULL_STATED | Results, parameter-inference method; no likelihood code is identified in the supplied text | `We use the Nautilus nested sampler \cite{Lange2023} for all parameter inference reported here.` not stated: CosmoLike and CosmoSIS macro definitions alone do not establish that either code was used. |
| [ ] | model | flat-w0waCDM | $w_0 w_a$CDM (CPL) **differs** | VALUE_NOT_IN_QUOTE | Introduction, dark-energy parameterization | `Going beyond that, a commonly used framework to capture such dynamics at low redshifts is the Chevallier–Polarski–Linder (CPL) parameterization~\cite{chevallier_polarski, linder_w0wa} (referred to as $w_0 w_a$CDM):` The CPL w0waCDM model is explicit, but spatial flatness is not stated. The word flat in the methods describes the w0 and wa priors, so flat-w0waCDM cannot be fully verified from this text. |
| [ ] | external_priors | [] |  **differs** | NULL_STATED | Datasets, DES 3x2pt methods, cosmological-prior statement | `and we adopt the same cosmological parameter priors as in Ref. \citepalias{y6-3x2pt}, except for the additional flat priors $w_0 \in [-3, -0.33]$ and $w_a \in [-3, 3]$, with $w_0 + w_a < 0$.` not stated: no external-prior set is enumerated. The paper specifies flat w0 and wa ranges and inherits other cosmological priors by reference; this does not verify an empty external_priors list. |

### des-all-desi-dr2-w0wa

- preference_over_lcdm_sigma: BAD_FIELD
- source.arxiv: null
- datasets: expected list
- datasets: VALUE_NOT_IN_QUOTE
- neutrinos.sum_mnu: check agreement
- codes.sampler: check agreement
- codes.boltzmann: null
- codes.likelihood: null

| ok? | field | in yaml | agent | status | where | quote |
|---|---|---|---|---|---|---|
| [ ] | statistic | posterior | posterior mean | OK | Results, parameter-estimation convention, lines 151-152 | `Unless otherwise stated, all parameter constraints are quoted as the posterior mean in each parameter with the 68\% credible level (C.L.) of posterior volume.` The quoted constraints are posterior means, not the parenthesized MAP values in the full-parameter table. |
| [ ] | datasets | ['des-dovekie', 'des-y6-bao', 'des-y6-3… | ['3$\\times$2pt', 'SN', 'DES BAO', 'DES… | OK | Figure fig:w0wa caption, line 144; dataset definitions in lines 116, 124 and 132 | `from all DES probes combined with DESI BAO (3$\times$2pt + SN + DES BAO + DESI BAO; blue filled)` The corresponding full-table row is All DES + DESI BAO (All except CMB). SN is the DES Dovekie recalibrated sample, DESI is DR2 BAO, and DES BAO excludes the DESI overlap in this combination. |
| [ ] | cl |  | 68 | OK | Results, All DES + DESI BAO constraint, line 174; percent credible level | `{All DES + DESI BAO\\(68\% C.L.),}` The errors define the 68 percent credible level of posterior volume. |
| [ ] | constraints.w0.value | -0.84 | -0.84 | OK | Supplemental Material, Table tab:full_params, All DES + DESI BAO (All except CMB) row, w_0 column, … | `\makecell{$-0.84^{+0.06}_{-0.07}$ \\ $(-0.87)$}` The main results table is used. The abstract, Results equation and Conclusion have identical posterior-mean digits; the parenthesized -0.87 is the MAP value. |
| [ ] | constraints.w0.err_plus | 0.06 | 0.06 | OK | Supplemental Material, Table tab:full_params, All DES + DESI BAO (All except CMB) row, w_0 column, … | `\makecell{$-0.84^{+0.06}_{-0.07}$ \\ $(-0.87)$}` The main table, abstract, Results and Conclusion agree; the positive error magnitude is recorded. |
| [ ] | constraints.w0.err_minus | 0.07 | 0.07 | OK | Supplemental Material, Table tab:full_params, All DES + DESI BAO (All except CMB) row, w_0 column, … | `\makecell{$-0.84^{+0.06}_{-0.07}$ \\ $(-0.87)$}` The main table, abstract, Results and Conclusion agree; the positive error magnitude is recorded. |
| [ ] | constraints.wa.value | -0.53 | -0.53 | OK | Supplemental Material, Table tab:full_params, All DES + DESI BAO (All except CMB) row, w_a column, … | `\makecell{$-0.53^{+0.33}_{-0.28}$ \\ $(-0.43)$}` The main results table is used. The abstract, Results equation and Conclusion have identical posterior-mean digits; the parenthesized -0.43 is the MAP value. |
| [ ] | constraints.wa.err_plus | 0.33 | 0.33 | OK | Supplemental Material, Table tab:full_params, All DES + DESI BAO (All except CMB) row, w_a column, … | `\makecell{$-0.53^{+0.33}_{-0.28}$ \\ $(-0.43)$}` The main table, abstract, Results and Conclusion agree; the positive error magnitude is recorded. |
| [ ] | constraints.wa.err_minus | 0.28 | 0.28 | OK | Supplemental Material, Table tab:full_params, All DES + DESI BAO (All except CMB) row, w_a column, … | `\makecell{$-0.53^{+0.33}_{-0.28}$ \\ $(-0.43)$}` The main table, abstract, Results and Conclusion agree; the positive error magnitude is recorded. |
| [ ] | preference_over_lcdm_sigma | 2.3 | 2.3 | BAD_FIELD | Table table:significance, All DES + DESI BAO (All except CMB) row, line 213 | `All DES + DESI BAO ({All except CMB}) & $2.3$ & {$2.2$} & $110$ \\` The 2.3 value is the posterior-distance significance. The same row gives 2.2 for the distinct MAP-based Delta-chi-squared metric; this is not a conflicting value of the same statistic. |
| [ ] | source.arxiv | 2605.27221 |  **differs** | NULL_STATED | Title and preprint block, lines 51-70; identifier absent from supplied text.txt | `\title{Constraints on Dynamical Dark Energy from Multiple Probes in the Full Dark Energy Survey}` not stated |
| [ ] | datasets | ['des-dovekie', 'des-y6-bao', 'des-y6-3… | DES BAO excluding the overlap region wh… | VALUE_NOT_IN_QUOTE | Datasets, Baryon Acoustic Oscillations, line 124; overlap-excluded distance measurement | `Since the DES footprint overlaps with DESI by $\sim$1,000~deg$^2$, a separate analysis excluding this overlap region yields $D_M(z_\mathrm{eff})/r_d = 19.74 \pm 0.60$~\cite{Mena26}, which we use when combining with DESI BAO to avoid double-counting information.` The overlap-excluded DES BAO measurement avoids double-counting. The full DES BAO dataset is used only when DESI BAO is absent. |
| [ ] | neutrinos.sum_mnu |  | 0.06 **differs** | OK | Datasets, DES Y6 3x2pt methodology, line 110; fixed sum of neutrino masses in eV | `(4) we fix the sum of neutrino masses to $\sum m_\nu = 0.06\,\mathrm{eV}$, to reduce projection effects in the marginalized posteriors.` The baseline fixes the mass sum rather than sampling it; the YAML has no neutrinos entry. The later varying-mass robustness test is separate from this baseline result. |
| [ ] | codes.sampler |  | Nautilus nested sampler **differs** | OK | Results, inference methods, line 151 | `We use the Nautilus nested sampler \cite{Lange2023} for all parameter inference reported here.` Nautilus is explicitly identified, but the YAML codes mapping is empty. |
| [ ] | codes.boltzmann |  |  | NULL_STATED | Results inference methods and remainder of supplied text.txt; no Boltzmann solver identified | `We use the Nautilus nested sampler \cite{Lange2023} for all parameter inference reported here.` not stated |
| [ ] | codes.likelihood |  |  | NULL_STATED | Results inference methods and remainder of supplied text.txt; no likelihood code identified | `We use the Nautilus nested sampler \cite{Lange2023} for all parameter inference reported here.` not stated |

### des-all-w0wa

- codes.sampler: check agreement
- codes.boltzmann: null
- codes.likelihood: null
- model: QUOTE_NOT_FOUND
- external_priors: VALUE_NOT_IN_QUOTE
- to_verify.arXiv id (taken from a DES talk slide, not from arXiv itself): BAD_FIELD
- to_verify.SN sample is Dovekie: BAD_FIELD
- to_verify.neutrinos: BAD_FIELD
- to_verify.codes: check agreement
- to_verify.codes: BAD_FIELD
- unanswered: arXiv id (taken from a DES talk slide, not from arXiv itself)
- unanswered: SN sample is Dovekie
- unanswered: neutrinos
- unanswered: codes

| ok? | field | in yaml | agent | status | where | quote |
|---|---|---|---|---|---|---|
| [ ] | statistic | posterior | posterior mean | OK | sec:results | `Unless otherwise stated, all parameter constraints are quoted as the posterior mean in each parameter with the 68\% credible level (C.L.) of posterior volume.` The YAML specifies 'posterior', which aligns with the paper's statement that constraints are quoted as the posterior mean. |
| [ ] | datasets | ['des-dovekie', 'des-y6-bao', 'des-y6-3… | ['3$\\times$2pt', 'DES BAO', 'SN'] | OK | sec:results | `All DES (68\% C.L.)\\(3$\times$2pt + DES BAO + SN),` The paper names the combination "All DES" consisting of 3x2pt, DES BAO, and SN. The YAML lists des-dovekie (SN), des-y6-bao (BAO), and des-y6-3x2pt. |
| [ ] | cl |  | 68 | OK | sec:results | `All DES (68\% C.L.)` The constraints are reported at 68% C.L. |
| [ ] | constraints.w0.value | -0.84 | -0.84 | OK | sec:results | `w_0 &= -0.84 \pm 0.10` Matches the value in the main results section and abstract. |
| [ ] | constraints.w0.err_plus | 0.1 | 0.1 | OK | sec:results | `w_0 &= -0.84 \pm 0.10` The error is symmetric $\pm 0.10$. |
| [ ] | constraints.w0.err_minus | 0.1 | 0.1 | OK | sec:results | `w_0 &= -0.84 \pm 0.10` The error is symmetric $\pm 0.10$. |
| [ ] | constraints.wa.value | -0.44 | -0.44 | OK | sec:results | `w_a &= -0.44^{+0.60}_{-0.55}` Matches the value in the main results section and abstract. |
| [ ] | constraints.wa.err_plus | 0.6 | 0.6 | OK | sec:results | `w_a &= -0.44^{+0.60}_{-0.55}` Matches the upper error bound. |
| [ ] | constraints.wa.err_minus | 0.55 | 0.55 | OK | sec:results | `w_a &= -0.44^{+0.60}_{-0.55}` Matches the lower error bound. |
| [ ] | neutrinos.sum_mnu |  | 0.06 | OK | sec:methodology | `we fix the sum of neutrino masses to $\sum m_\nu = 0.06\,\mathrm{eV}$, to reduce projection effects in the marginalized posteriors.` The paper states the sum of neutrino masses is fixed to 0.06 eV. The YAML does not explicitly list this in external_priors but implies it via the model setup or omission. Since the YAML `external_priors` is empty, this might be considered … |
| [ ] | codes.sampler |  | Nautilus **differs** | OK | sec:results | `We use the Nautilus nested sampler \cite{Lange2023} for all parameter inference reported here.` The YAML `codes` field is empty `{}`. The paper explicitly states Nautilus is used. |
| [ ] | codes.boltzmann |  |  | NULL_STATED | sec:methodology | `The analysis described in this Letter largely follows the methodology in Ref.~\citep[][hereafter \citetalias{y6-3x2pt}]{y6-3x2pt}` The specific Boltzmann code (e.g., CLASS or CAMB) is not explicitly named in the provided excerpts, only referenced via the methodology of the Y6-3x2pt paper. The YAML is empty, which is consistent with "not stated" in the excerpt. |
| [ ] | codes.likelihood |  |  | NULL_STATED | sec:methodology | `The analysis described in this Letter largely follows the methodology in Ref.~\citep[][hereafter \citetalias{y6-3x2pt}]{y6-3x2pt}` The specific likelihood code is not explicitly named in the provided excerpts. |
| [ ] | model | flat-w0waCDM | flat-w0waCDM | QUOTE_NOT_FOUND | abstract | `assuming a time-dependent equation of state $w(a)=w_0+w_a(1-a)$... (referred to as $w_0 w_a$CDM)` The paper uses the CPL parameterization, referred to as w0waCDM. Flatness is implied by the standard DES Y6 analysis context and the parameter list in Table S1 (no curvature parameter listed). |
| [ ] | external_priors | [] | [] | VALUE_NOT_IN_QUOTE | sec:methodology | `we adopt the same cosmological parameter priors as in Ref. \citepalias{y6-3x2pt}, except for the additional flat priors $w_0 \in [-3, -0.33]$ and $w_a \in [-3, 3]$` The YAML lists `external_priors: []`. The paper mentions priors on w0 and wa, but these are model priors, not external data priors (like BAO or CMB priors). The combination "All DES" does not use external CMB or DESI BAO priors. Thus, an e… |
| [ ] | to_verify.arXiv id (taken from a DES talk slide, not from arXiv itself) |  | 2605.27221 | BAD_FIELD | header | `arXiv:2605.27221` The arXiv ID in the source matches the job item. |
| [ ] | to_verify.SN sample is Dovekie |  | True | BAD_FIELD | sec:sne | `In this work, we use DES-Dovekie~\cite{Popovic2025a}, a reanalysis of the original DES SNe data with updated photometric cross-calibration.` The paper explicitly states the use of DES-Dovekie. |
| [ ] | to_verify.neutrinos |  | fixed to 0.06 eV | BAD_FIELD | sec:methodology | `we fix the sum of neutrino masses to $\sum m_\nu = 0.06\,\mathrm{eV}$` Neutrino mass is fixed, not varied. |
| [ ] | to_verify.codes |  | Nautilus **differs** | BAD_FIELD | sec:results | `We use the Nautilus nested sampler \cite{Lange2023} for all parameter inference reported here.` The YAML `codes` field is empty, but the paper specifies Nautilus. |

### des-dovekie-cmb-desi-dr2-w0wa

- datasets: check agreement
- codes.boltzmann: null
- neutrinos.sum_mnu: check agreement
- codes.likelihood: check agreement
- codes.likelihood: VALUE_NOT_IN_QUOTE
- codes.likelihood: check agreement
- codes.likelihood: check agreement
- codes.likelihood: VALUE_NOT_IN_QUOTE
- codes.likelihood: check agreement
- codes.likelihood: check agreement
- codes.likelihood: VALUE_NOT_IN_QUOTE
- statistic: first pass reported ['posterior']; compare attempts
- datasets: first pass reported ['DES-Dovekie+Planck+ACT+SPT+DESI DR2']; compare attempts
- cl: first pass reported [68]; compare attempts
- codes.likelihood: first pass reported [None]; compare attempts
- model: first pass reported ['flat-w0waCDM']; compare attempts
- to_verify.neutrinos: omitted by verifier; compare attempts
- to_verify.exact CMB likelihood combination: omitted by verifier; compare attempts

| ok? | field | in yaml | agent | status | where | quote |
|---|---|---|---|---|---|---|
| [ ] | statistic | posterior | medians of the marginalised posterior | OK | Table \ref{tab:cosmology} caption | `\caption{Results for our different cosmological models, sorted into sections of different combinations of probes. We present the medians of the marginalised posterior with 68.27\% integrated uncertainties. }` The quoted parameter constraints are posterior medians, not MAP values. MAP values are used separately for the frequentist model-preference calculation. |
| [ ] | cl |  | 68.27 | OK | Table \ref{tab:cosmology} caption; confidence level in percent | `We present the medians of the marginalised posterior with 68.27\% integrated uncertainties.` The body text equivalently describes the error bars as the 16\% and 84\% percentiles. The YAML does not separately record a confidence-level field. |
| [ ] | datasets | ['des-dovekie', 'planck-2018-ttteee', '… | ['DES-Dovekie', 'CMB', 'BAO'] **differs** | OK | Table \ref{tab:cosmology}, section heading for the quoted full-combination row | `\multicolumn{6}{l&#124;}{\textbf{DES-Dovekie} + CMB + BAO} \\` For this row, CMB means Planck, ACT and SPT TTTEEE plus lensing reconstruction, while BAO means DESI DR2. The YAML records the TTTEEE components and DESI DR2 but omits ACT+Planck and SPT-3G lensing, so it is not the exact full data combina… |
| [ ] | constraints.w0.value | -0.803 | -0.803 | OK | Table \ref{tab:cosmology}, DES-Dovekie + CMB + BAO, Flat-$w_0w_a$CDM row | `Flat-$w_0w_a$CDM & $0.313 \pm 0.005$ & $67.47 \pm 0.55$ & - & $-0.803 \pm 0.054$ & $-0.72 \pm 0.21$ & 2230.5 & -1153.9 \\` Main-table value and precision. The abstract and Section \ref{sec:Cosmo:subsec:w0waCDM} report the same numbers; no conflicting value for this model and data combination was found. |
| [ ] | constraints.w0.err_plus | 0.054 | 0.054 | OK | Table \ref{tab:cosmology}, DES-Dovekie + CMB + BAO, Flat-$w_0w_a$CDM row; positive magnitude of sym… | `Flat-$w_0w_a$CDM & $0.313 \pm 0.005$ & $67.47 \pm 0.55$ & - & $-0.803 \pm 0.054$ & $-0.72 \pm 0.21$ & 2230.5 & -1153.9 \\` Published as the symmetric uncertainty $\pm 0.054$; the abstract reports the same digits. |
| [ ] | constraints.w0.err_minus | 0.054 | 0.054 | OK | Table \ref{tab:cosmology}, DES-Dovekie + CMB + BAO, Flat-$w_0w_a$CDM row; positive magnitude of sym… | `Flat-$w_0w_a$CDM & $0.313 \pm 0.005$ & $67.47 \pm 0.55$ & - & $-0.803 \pm 0.054$ & $-0.72 \pm 0.21$ & 2230.5 & -1153.9 \\` Positive magnitude taken directly from the published symmetric $\pm 0.054$ uncertainty; the abstract reports the same digits. |
| [ ] | constraints.wa.value | -0.72 | -0.72 | OK | Table \ref{tab:cosmology}, DES-Dovekie + CMB + BAO, Flat-$w_0w_a$CDM row | `Flat-$w_0w_a$CDM & $0.313 \pm 0.005$ & $67.47 \pm 0.55$ & - & $-0.803 \pm 0.054$ & $-0.72 \pm 0.21$ & 2230.5 & -1153.9 \\` Main-table value and precision, matching the abstract and the main-text full-combination result. Other $w_a$ values in the paper belong to different data combinations or DES-SN5YR tests. |
| [ ] | constraints.wa.err_plus | 0.21 | 0.21 | OK | Table \ref{tab:cosmology}, DES-Dovekie + CMB + BAO, Flat-$w_0w_a$CDM row; positive magnitude of sym… | `Flat-$w_0w_a$CDM & $0.313 \pm 0.005$ & $67.47 \pm 0.55$ & - & $-0.803 \pm 0.054$ & $-0.72 \pm 0.21$ & 2230.5 & -1153.9 \\` Published as the symmetric uncertainty $\pm 0.21$; the abstract reports the same digits. |
| [ ] | constraints.wa.err_minus | 0.21 | 0.21 | OK | Table \ref{tab:cosmology}, DES-Dovekie + CMB + BAO, Flat-$w_0w_a$CDM row; positive magnitude of sym… | `Flat-$w_0w_a$CDM & $0.313 \pm 0.005$ & $67.47 \pm 0.55$ & - & $-0.803 \pm 0.054$ & $-0.72 \pm 0.21$ & 2230.5 & -1153.9 \\` Positive magnitude taken directly from the published symmetric $\pm 0.21$ uncertainty; the abstract reports the same digits. |
| [ ] | model | flat-w0waCDM | Flat $w_0w_a$CDM | OK | Section \ref{sec:Cosmo:subsec:w0waCDM} | `Finally, we present our cosmological fits to Flat $w_0w_a$CDM cosmology.` This is the paper’s flat linear $w(a)=w_0+w_a(1-a)$ model, corresponding to the YAML flat-w0waCDM label. |
| [ ] | codes.sampler | Nautilus | Nautilus | OK | Section \ref{sec:CosmoMethods}, nominal cosmology sampling | `For our nominal cosmology, we use the \texttt{Cosmosis}\footnote{\url{https://github.com/joezuntz/cosmosis}} package from \cite{zuntz} with the \texttt{Nautilus}\footnote{\url{https://github.com/johannesulf/nautilus}} nested sampler \citep{nautilus}.` Nautilus is explicitly identified as the nested sampler used with Cosmosis. |
| [ ] | codes.boltzmann |  |  | NULL_STATED | Section \ref{sec:CosmoMethods}; nominal cosmology software description | `For our nominal cosmology, we use the \texttt{Cosmosis}\footnote{\url{https://github.com/joezuntz/cosmosis}} package from \cite{zuntz} with the \texttt{Nautilus}` not stated |
| [ ] | neutrinos.sum_mnu |  | 0.06 **differs** | OK | Section \ref{sec:CosmoMethods}, CMB assumptions; fixed value in eV, not a sampled Gaussian-prior me… | `For the CMB, we adopt $\Omega_{\rm b} \in (0.03,0.07)$, $\tau \in (0.01,0.2)$, $10^9 A_s \in (0.5,5.0)$ and we fix the sum of neutrino masses at $\Sigma m_{\nu} = 0.06$ eV.` The sum of neutrino masses is fixed at 0.06 eV, not sampled. No prior sigma is stated. This assumption is absent from the YAML. |
| [ ] | codes.likelihood |  | Planck simall + Commander for $\ell < 3… **differs** | VALUE_NOT_IN_QUOTE | Section \ref{sec:CosmoMethods}, CMB likelihoods; $\ell$ values are angular multipole cutoffs | `Specifically, we combine the \texttt{simall} and \texttt{Commander} likelihoods for $\ell < 30$, with the \texttt{Plik-lite} likelihood for $\ell < 1000, 600$ (TT, and TE, EE respectively) as wrapped in the Python implementation \texttt{Planck-py}` Detailed Planck likelihood combination is not recorded in the YAML. |
| [ ] | codes.likelihood |  | ACT-DR6-Lite **differs** | OK | Section \ref{sec:CosmoMethods}, ACT TTTEEE likelihood | `To this we add TTTEEE data implemented in the \texttt{ACT-DR6-Lite}\footnote{\url{https://github.com/ACTCollaboration/DR6-ACT-lite}} likelihood \citep{ActDr6maps, ActDr6like}` ACT TTTEEE enters through ACT-DR6-Lite; this likelihood implementation is not recorded in the YAML. |
| [ ] | codes.likelihood |  | SPT-3G via candl **differs** | VALUE_NOT_IN_QUOTE | Section \ref{sec:CosmoMethods}, SPT-3G power-spectrum likelihood | `and SPT-3G data \citep{Camphuis2025} as wrapped in the \texttt{candl} likelihood \citep{Balkenhol2024}` SPT-3G data are wrapped in candl; this implementation detail is not recorded in the YAML. |
| [ ] | codes.likelihood |  | actplanck-baseline **differs** | OK | Section \ref{sec:CosmoMethods}, combined ACT and Planck lensing likelihood | `Our lensing likelihoods are the \texttt{actplanck-baseline}` The actplanck-baseline option uses combined ACT and Planck lensing reconstruction maps. Neither this likelihood nor its lensing dataset is recorded in the YAML. |
| [ ] | codes.likelihood |  | SPT-3G lensing via candl **differs** | VALUE_NOT_IN_QUOTE | Section \ref{sec:CosmoMethods}, SPT-3G lensing likelihood | `together with SPT-3G lensing \citep{Pan2023} again implemented in \texttt{candl}` The exact CMB combination also includes SPT-3G lensing through candl, which is absent from the YAML dataset and likelihood descriptions. |

### des-y6-all-cmb-lcdm

- statistic: VALUE_NOT_IN_QUOTE
- datasets: check agreement
- datasets: QUOTE_NOT_FOUND
- constraints.H0.value: check agreement
- constraints.H0.value: VALUE_NOT_IN_QUOTE
- constraints.H0.err_plus: check agreement
- constraints.H0.err_plus: VALUE_NOT_IN_QUOTE
- constraints.H0.err_minus: check agreement
- constraints.H0.err_minus: VALUE_NOT_IN_QUOTE
- neutrinos.sum_mnu: VALUE_NOT_IN_QUOTE
- codes.sampler: check agreement
- codes.boltzmann: check agreement
- codes.likelihood: check agreement
- model: VALUE_NOT_IN_QUOTE
- external_priors: VALUE_NOT_IN_QUOTE
- to_verify.neutrinos: BAD_FIELD
- to_verify.which CMB datasets: check agreement
- to_verify.which CMB datasets: BAD_FIELD
- to_verify.SN sample: check agreement
- to_verify.SN sample: BAD_FIELD

| ok? | field | in yaml | agent | status | where | quote |
|---|---|---|---|---|---|---|
| [ ] | statistic | posterior | posterior mean | VALUE_NOT_IN_QUOTE | Section 5, paragraph 1 | `For all constraints, we report the mean in each parameter, along with the 68\% credible level (CL) of posterior volume around the mean and the MAP in parentheses.` The YAML specifies 'posterior', which aligns with the paper's reporting of the mean. |
| [ ] | datasets | ['des-y6-3x2pt', 'desi-dr2-bao', 'des-d… | ['DES Y6 3x2pt', 'DESI DR2 BAO', 'DES B… **differs** | QUOTE_NOT_FOUND | Table 2 caption | ```DES all probes' stands for the data combination used in Section~\ref{sec:des_probes}: DES Y6 3$\times$2pt, DES BAO, DES SN, DES CL. ``CMB' stands for the CMB combination described in Section~\ref{sec:ext}: \textit{Planck} 2018, ACT DR6, SPT-3G DR1 {(only primary probes, we do not include CMB lens…` The YAML lists 'des-y6-3x2pt', 'desi-dr2-bao', 'des-dovekie', 'spt-clusters', 'cmb-primary'. The paper defines the combination 'DES all probes' + 'CMB' (which is 'All Ext.' in the table context if combined, or separate). The YAML 'des-dove… |
| [ ] | cl |  | 68 | OK | Section 5, paragraph 1 | `For all constraints, we report the mean in each parameter, along with the 68\% credible level (CL) of posterior volume around the mean` The YAML does not explicitly state CL in the constraint block, but the standard reporting is 68%. The prompt asks for CL in claims. |
| [ ] | constraints.H0.value | 68.3 | 68.3 **differs** | VALUE_NOT_IN_QUOTE | Section 5.4, paragraph 4 | `When adding DES $3\times2$pt measurements, we also find a slightly more constraining and higher value of $h = 0.684 \pm 0.006$.` The paper reports h = 0.684 for the combination of BAO+BBN+3x2pt. It does not report H0 = 68.3 for the 'DES all probes + CMB' combination in the text provided. The text mentions 'DES all probes' in Table 2 caption but the specific H0 value… |
| [ ] | constraints.H0.err_plus | 0.3 | 0.3 **differs** | VALUE_NOT_IN_QUOTE | Section 5.4, paragraph 4 | `When adding DES $3\times2$pt measurements, we also find a slightly more constraining and higher value of $h = 0.684 \pm 0.006$.` The paper reports symmetric error 0.006 on h, which is 0.6 on H0. The YAML has asymmetric errors 0.3/-0.2. This does not match the text. |
| [ ] | constraints.H0.err_minus | 0.2 | 0.2 **differs** | VALUE_NOT_IN_QUOTE | Section 5.4, paragraph 4 | `When adding DES $3\times2$pt measurements, we also find a slightly more constraining and higher value of $h = 0.684 \pm 0.006$.` The paper reports symmetric error 0.006 on h, which is 0.6 on H0. The YAML has asymmetric errors 0.3/-0.2. This does not match the text. |
| [ ] | neutrinos.sum_mnu | varied | varied | VALUE_NOT_IN_QUOTE | Section 4.1, paragraph 2 | `Our nominal $\Lambda$CDM model has the 6 free parameters $A_s, \Omega_{\rm m}, h, \Omega_b, n_s$ and $\sum m_\nu$.` The parameter is listed as a free parameter. |
| [ ] | codes.sampler |  | Nautilus **differs** | OK | Section 4.2, paragraph 2 | `We sample $\mathcal{L}$ in Equation~\ref{eq:likeli} using the \textsc{Nautilus} sampler \citep{Lange2023}.` The YAML has empty codes. The paper explicitly names Nautilus. |
| [ ] | codes.boltzmann |  | CAMB **differs** | OK | Section 4.1, paragraph 1 | `The linear matter power spectrum is computed with CAMB \citep{Lewis2000, Lewis2002}, while the nonlinear power spectrum is based on \textsc{HMCode2020} \citep{Mead2021}.` The YAML has empty codes. The paper names CAMB. |
| [ ] | codes.likelihood |  | CosmoSIS **differs** | OK | Section 4, paragraph 1 | `We use the \textsc{CosmoSIS} \citep{Zuntz2015} package to perform the inference of parameters $\mathbf{p}$ from the observed 3$\times$2pt data $\mathbf{D}.$` The YAML has empty codes. The paper names CosmoSIS. |
| [ ] | model | flat-LCDM | flat-LCDM | VALUE_NOT_IN_QUOTE | Section 4.1, paragraph 2 | `Our nominal $\Lambda$CDM model has the 6 free parameters $A_s, \Omega_{\rm m}, h, \Omega_b, n_s$ and $\sum m_\nu$.` The model is LambdaCDM. |
| [ ] | external_priors | [] | [] | VALUE_NOT_IN_QUOTE | Table 1 | `Table~\ref{tab:params} lists all the parameters used in the model $\mathbf{M}(\mathbf{p})$ for the likelihood in Equation~\ref{eq:likeli} of our 3$\times$2pt data.` The YAML lists no external priors. The paper uses priors on nuisance parameters but these are part of the model definition, not external data priors like BAO or SN. The combination 'DES all probes + CMB' uses external data, not just priors… |
| [ ] | to_verify.neutrinos |  | varied | BAD_FIELD | Section 4.1, paragraph 2 | `Our nominal $\Lambda$CDM model has the 6 free parameters $A_s, \Omega_{\rm m}, h, \Omega_b, n_s$ and $\sum m_\nu$.` Neutrino mass is a free parameter. |
| [ ] | to_verify.which CMB datasets |  | Planck 2018, ACT DR6, SPT-3G DR1 **differs** | BAD_FIELD | Table 2 caption | ```CMB' stands for the CMB combination described in Section~\ref{sec:ext}: \textit{Planck} 2018, ACT DR6, SPT-3G DR1 {(only primary probes, we do not include CMB lensing)}.` The YAML lists 'cmb-primary'. The paper specifies Planck 2018, ACT DR6, SPT-3G DR1. |
| [ ] | to_verify.SN sample |  | DES SN **differs** | BAD_FIELD | Table 2 caption | ```DES all probes' stands for the data combination used in Section~\ref{sec:des_probes}: DES Y6 3$\times$2pt, DES BAO, DES SN, DES CL.` The YAML lists 'des-dovekie'. The paper says 'DES SN'. Dovekie is the internal name for the DES SN sample, but the paper text uses 'DES SN'. |

### desi-dr1-bbn-thetastar

- external_priors.omega_b.mean: check agreement
- external_priors.omega_b.sigma: check agreement
- external_priors.theta_star.mean: check agreement
- external_priors.theta_star.mean: paper quotes 100 theta_star; check scaling before use
- external_priors.theta_star.sigma: check agreement
- external_priors.theta_star.sigma: paper quotes 100 theta_star; check scaling before use
- codes.sampler: check agreement
- codes.boltzmann: check agreement
- codes.likelihood: check agreement
- statistic: first pass reported ['posterior-mean']; compare attempts
- datasets: first pass reported ['DESI BAO+BBN+$\\theta_\\ast$']; compare attempts
- to_verify: omitted by verifier; compare attempts

| ok? | field | in yaml | agent | status | where | quote |
|---|---|---|---|---|---|---|
| [ ] | statistic | posterior-mean | marginalised means | OK | Table tab:parameter_table1 caption | `Results are quoted for the marginalised means and 68\% credible intervals in each case, including for upper limits.` The table caption identifies the quoted statistic as marginalised means, consistent with YAML posterior-mean; it is not a median, best fit, MAP, or profile-likelihood maximum. |
| [ ] | datasets | ['desi-dr1-bao'] | ['DESI+BBN+$\\theta_\\ast$'] | OK | Table tab:parameter_table1, Flat Lambda CDM block, DESI+BBN+theta_star row | `DESI+BBN+$\theta_\ast$ & $0.2948\pm 0.0074$ & $68.52\pm 0.62$ &---&---&---\\` This is the paper’s full label for the combination. YAML lists the DESI DR1 BAO dataset under datasets and BBN and theta_star under external_priors. The table caption identifies DESI as DESI DR1 BAO data. |
| [ ] | cl |  | 68 | OK | Table tab:parameter_table1 caption; confidence level in percent | `Results are quoted for the marginalised means and 68\% credible intervals in each case, including for upper limits.` The quoted symmetric constraint is associated with the table’s 68% credible-interval convention; the methods also describe the symmetric case using the posterior mean and sample standard deviation. |
| [ ] | constraints.H0.value | 68.52 | 68.52 | OK | Table tab:parameter_table1, Flat Lambda CDM, DESI+BBN+theta_star, H0 column in km s^-1 Mpc^-1 | `DESI+BBN+$\theta_\ast$ & $0.2948\pm 0.0074$ & $68.52\pm 0.62$ &---&---&---\\` The main table, abstract, main-text equation, H0 discussion, and conclusions agree at the same precision. Other H0 values elsewhere belong to different data combinations or model extensions, not conflicting baseline results. |
| [ ] | constraints.H0.err_plus | 0.62 | 0.62 | OK | Table tab:parameter_table1, Flat Lambda CDM, DESI+BBN+theta_star, symmetric H0 uncertainty | `DESI+BBN+$\theta_\ast$ & $0.2948\pm 0.0074$ & $68.52\pm 0.62$ &---&---&---\\` Positive magnitude of the upper symmetric uncertainty; the abstract and conclusions use the same digits. |
| [ ] | constraints.H0.err_minus | 0.62 | 0.62 | OK | Table tab:parameter_table1, Flat Lambda CDM, DESI+BBN+theta_star, symmetric H0 uncertainty | `DESI+BBN+$\theta_\ast$ & $0.2948\pm 0.0074$ & $68.52\pm 0.62$ &---&---&---\\` Positive magnitude of the lower symmetric uncertainty; the abstract and conclusions use the same digits. |
| [ ] | external_priors.omega_b.mean |  | 0.02218 **differs** | OK | Section Big Bang Nucleosynthesis and Omega_b h^2, eq:BBN_LCDM; mean of physical baryon density omeg… | `\Ob h^2= 0.02218 \pm 0.00055` The YAML identifies the BBN omega_b prior but does not record its numerical mean. The paper immediately afterward gives a different prior for the additional-light-relics model; that is a separate case, not a conflict. |
| [ ] | external_priors.omega_b.sigma |  | 0.00055 **differs** | OK | Section Big Bang Nucleosynthesis and Omega_b h^2, eq:BBN_LCDM; sigma in omega_b = Omega_b h^2 units… | `\Ob h^2= 0.02218 \pm 0.00055` The YAML does not record the numerical sigma. This is the standard-LCDM BBN constraint adopted as a prior; the separate additional-light-relics constraint must not be substituted for this analysis. |
| [ ] | external_priors.theta_star.mean |  | 1.0411 **differs** | OK | Section Cosmic Microwave Background; implemented Gaussian prior mean for the scaled quantity 100 th… | `To achieve this, we implement a Gaussian external prior on the quantity $100\theta_\ast$ with mean $1.04110$ and variance $0.00053^2$.` The YAML does not record the numerical mean. The nearby temperature-and-polarisation-only Planck measurement has different digits and a smaller uncertainty; the implemented prior uses the lensing-included mean and a conservatively increase… |
| [ ] | external_priors.theta_star.sigma |  | 0.00053 **differs** | OK | Section Cosmic Microwave Background; paper quotes variance 0.00053^2 for 100 theta_star, so sigma i… | `To achieve this, we implement a Gaussian external prior on the quantity $100\theta_\ast$ with mean $1.04110$ and variance $0.00053^2$.` The YAML does not record the numerical sigma. This is the implemented conservative prior width, distinct from the smaller uncertainty in the preceding temperature-and-polarisation-only Planck measurement. |
| [ ] | codes.sampler |  | Metropolis-Hastings MCMC sampler **differs** | OK | Section Cosmological inference | `All Bayesian inference is performed using the Metropolis-Hastings MCMC sampler \cite{LewisMCMC:2002, LewisMCMC:2013} in \texttt{cobaya}.` The paper states the sampler and identifies cobaya as its host code; YAML codes is empty. |
| [ ] | codes.boltzmann |  | CAMB **differs** | OK | Section Cosmological inference | `When running \texttt{cobaya}, we rely on the Boltzmann code \texttt{CAMB}~\cite{LewisCAMB:2000, HowlettCAMB:2012} for theoretical cosmology calculations.` The Boltzmann code is explicitly stated; YAML codes is empty. |
| [ ] | codes.likelihood |  | our new DESI BAO likelihoods **differs** | OK | Section Cosmological inference; DESI BAO likelihoods included in cobaya | `We included in the cosmological inference code \texttt{cobaya} \cite{Torrado:2019,Torrado:2021} the PantheonPlus, Union3 and DESY5 SN~Ia likelihoods, as well as our new DESI BAO likelihoods.` The DESI BAO likelihood is included in cobaya; no separate likelihood-package name is stated. YAML codes is empty. |

### desi-dr1-cmb-desy5-w0wa

- model: VALUE_NOT_IN_QUOTE
- codes.sampler: VALUE_NOT_IN_QUOTE
- codes.likelihood: VALUE_NOT_IN_QUOTE
- preference_over_lcdm_sigma: BAD_FIELD
- statistic: first pass reported ['posterior-mean']; compare attempts
- datasets: first pass reported ['DESI BAO+CMB+DESY5']; compare attempts
- codes.sampler: first pass reported ['Metropolis-Hastings MCMC']; compare attempts
- codes.likelihood: first pass reported ['cobaya']; compare attempts
- to_verify.neutrinos: omitted by verifier; compare attempts
- to_verify.codes: omitted by verifier; compare attempts
- to_verify.which Planck likelihood (DR1 analysis): omitted by verifier; compare attempts

| ok? | field | in yaml | agent | status | where | quote |
|---|---|---|---|---|---|---|
| [ ] | statistic | posterior-mean | marginalised means | OK | Table 3 caption | `Results are quoted for the marginalised means and 68\% credible intervals in each case, including for upper limits.` Section 5.2 explicitly introduces these numbers with "We find marginalised posterior means". They are posterior means, not the MAP/best-fit values reported elsewhere. |
| [ ] | datasets | ['desi-dr1-bao', 'planck-2018-ttteee', … | ['DESI', 'CMB', 'DESY5'] | OK | Table 3, flat w0waCDM block, DESI+CMB+DESY5 row | `DESI+CMB+DESY5 & $0.3160\pm 0.0065$ & $67.24\pm 0.66$ &---& $-0.727\pm 0.067$ & $-1.05^{+0.31}_{-0.27}$ \\` DESI is DESI DR1 BAO. The caption defines CMB as Planck temperature/polarisation plus Planck+ACT CMB lensing. Section 2.4 defines DESY5 as the concise label for DES-SN5YR. |
| [ ] | cl |  | 68 | OK | Table 3 caption; credible-interval percentage | `Results are quoted for the marginalised means and 68\% credible intervals in each case, including for upper limits.` The tabulated errors are 68% credible intervals, not the 95% contours also shown in figures. |
| [ ] | model | flat-w0waCDM | flat-w0waCDM | VALUE_NOT_IN_QUOTE | Section 5.2 heading and Table 3 model block | `\subsection{Flat $w_0w_a$CDM model}` This is the flat w0waCDM block, not the following w0waCDM+curvature block. |
| [ ] | constraints.w0.value | -0.727 | -0.727 | OK | Table 3, flat w0waCDM block, DESI+CMB+DESY5 row | `DESI+CMB+DESY5 & $0.3160\pm 0.0065$ & $67.24\pm 0.66$ &---& $-0.727\pm 0.067$ & $-1.05^{+0.31}_{-0.27}$ \\` Table 3 and the corresponding main-text displayed constraint agree exactly. |
| [ ] | constraints.w0.err_plus | 0.067 | 0.067 | OK | Table 3, flat w0waCDM block, DESI+CMB+DESY5 row | `DESI+CMB+DESY5 & $0.3160\pm 0.0065$ & $67.24\pm 0.66$ &---& $-0.727\pm 0.067$ & $-1.05^{+0.31}_{-0.27}$ \\` The published symmetric \pm error supplies both error magnitudes. |
| [ ] | constraints.w0.err_minus | 0.067 | 0.067 | OK | Table 3, flat w0waCDM block, DESI+CMB+DESY5 row | `DESI+CMB+DESY5 & $0.3160\pm 0.0065$ & $67.24\pm 0.66$ &---& $-0.727\pm 0.067$ & $-1.05^{+0.31}_{-0.27}$ \\` The published symmetric \pm error supplies both error magnitudes. |
| [ ] | constraints.wa.value | -1.05 | -1.05 | OK | Table 3, flat w0waCDM block, DESI+CMB+DESY5 row | `DESI+CMB+DESY5 & $0.3160\pm 0.0065$ & $67.24\pm 0.66$ &---& $-0.727\pm 0.067$ & $-1.05^{+0.31}_{-0.27}$ \\` The central value and published precision match the main-text displayed constraint. |
| [ ] | constraints.wa.err_plus | 0.31 | 0.31 | OK | Table 3, flat w0waCDM block, DESI+CMB+DESY5 row | `DESI+CMB+DESY5 & $0.3160\pm 0.0065$ & $67.24\pm 0.66$ &---& $-0.727\pm 0.067$ & $-1.05^{+0.31}_{-0.27}$ \\` Positive magnitude of the published upper error. |
| [ ] | constraints.wa.err_minus | 0.27 | 0.27 | OK | Table 3, flat w0waCDM block, DESI+CMB+DESY5 row | `DESI+CMB+DESY5 & $0.3160\pm 0.0065$ & $67.24\pm 0.66$ &---& $-0.727\pm 0.067$ & $-1.05^{+0.31}_{-0.27}$ \\` Positive magnitude of the published lower error. Appendix B also gives MAP values w0=-0.733 and wa=-1.010; these are a different statistic, not conflicting posterior means. |
| [ ] | neutrinos.sum_mnu | fixed | fixed | OK | Section 7.1, comparison with the fixed-neutrino-mass w0waCDM results | `obtained with fixed $\sumnu=0.06$ eV.` The priors-table caption further specifies one massive neutrino and two massless ones for this baseline assumption. |
| [ ] | neutrinos.value_eV | 0.06 | 0.06 | OK | Section 7.1; sum of neutrino masses in eV | `obtained with fixed $\sumnu=0.06$ eV.` This is the fixed sum of neutrino masses in eV, not a sampled constraint or upper limit. |
| [ ] | codes.sampler |  | Metropolis-Hastings MCMC sampler in cob… | VALUE_NOT_IN_QUOTE | Section 2.5, Cosmological inference | `All Bayesian inference is performed using the Metropolis-Hastings MCMC sampler \cite{LewisMCMC:2002, LewisMCMC:2013} in \texttt{cobaya}.` This describes the main posterior chains. Section 5.2 also used auxiliary PolyChord nested-sampling chains for Bayesian evidence and verified their posteriors against the main MCMC chains. |
| [ ] | codes.boltzmann |  | CAMB | OK | Section 2.5, Cosmological inference | `When running \texttt{cobaya}, we rely on the Boltzmann code \texttt{CAMB}~\cite{LewisCAMB:2000, HowlettCAMB:2012} for theoretical cosmology calculations.` Higher precision settings recommended by ACT were used with the combined Planck+ACT lensing likelihood. |
| [ ] | codes.likelihood |  | ['DESI BAO', 'DESY5 SN~Ia'] | OK | Section 2.5, Cosmological inference | `We included in the cosmological inference code \texttt{cobaya} \cite{Torrado:2019,Torrado:2021} the PantheonPlus, Union3 and DESY5 SN~Ia likelihoods, as well as our new DESI BAO likelihoods.` For this entry the relevant likelihoods implemented in cobaya are DESI BAO and DESY5 SN Ia, alongside the CMB likelihoods. |
| [ ] | codes.likelihood |  | ['simall', 'Commander', 'plik'] | OK | Section 2.3.2, baseline Planck PR3 TT/TE/EE likelihoods | `as incorporated in the \texttt{simall}, \texttt{Commander} (for multipoles $\ell<30$) and \texttt{plik} (for $\ell\geq30$) likelihoods from the official PR3 release` The baseline high-ell TTTEEE likelihood is official Planck PR3 plik, with Commander and simall at low ell. PR4 CamSpec/HiLLiPoP are alternatives tested in an appendix, not the main-analysis baseline. |
| [ ] | codes.likelihood |  | actplanck_baseline | VALUE_NOT_IN_QUOTE | Section 2.3.2, Planck NPIPE PR4 plus ACT DR6 CMB-lensing likelihood footnote | `\footnote{The likelihood is available from \url{https://github.com/ACTCollaboration/act_dr6_lenslike}; we use the \texttt{actplanck\_baseline} option.}` This is the baseline combined Planck+ACT CMB-lensing likelihood included in the table label CMB. |
| [ ] | preference_over_lcdm_sigma | 3.9 | 3.9 | BAD_FIELD | Section 5.2, MAP-based significance for DESI+CMB+DESY5 | `These correspond to preferences for a \wowacdm\ model over \lcdm\ model at the $2.5\sigma$, $3.5\sigma$ and $3.9\sigma$ significance levels, respectively.` The DESY5 value is consistently 3.9 sigma in the abstract, figure caption and main text. Elsewhere, DESI+CMB without SN is about 2.6 sigma in the main text but about 2.2 sigma in the conclusions; that separate-combination discrepancy does … |

### desi-dr1-cmb-union3-w0wa

- model: VALUE_NOT_IN_QUOTE
- neutrinos.sum_mnu: VALUE_NOT_IN_QUOTE
- codes.sampler: check agreement
- codes.sampler: VALUE_NOT_IN_QUOTE
- codes.boltzmann: check agreement
- codes.likelihood: check agreement
- codes.likelihood: VALUE_NOT_IN_QUOTE
- statistic: first pass reported ['posterior-mean']; compare attempts
- neutrinos.value_eV: first pass reported [None]; compare attempts
- codes.sampler: first pass reported ['Metropolis-Hastings MCMC']; compare attempts
- codes.likelihood: first pass reported ['cobaya']; compare attempts
- external_priors: omitted by verifier; compare attempts
- model: first pass reported ['flat-w0waCDM']; compare attempts

| ok? | field | in yaml | agent | status | where | quote |
|---|---|---|---|---|---|---|
| [ ] | statistic | posterior-mean | marginalised means | OK | Table 3 caption (tab:parameter_table1) | `Results are quoted for the marginalised means and 68\% credible intervals in each case, including for upper limits.` The YAML posterior-mean designation agrees with the table caption. These are marginalised posterior results, not best-fit or MAP values. |
| [ ] | datasets | ['desi-dr1-bao', 'planck-2018-ttteee', … | ['DESI', 'CMB', 'Union3'] | OK | Table 3, flat w0waCDM block, DESI+CMB+Union3 row | `DESI+CMB+Union3 & $0.3230\pm 0.0095$ & $66.53\pm 0.94$ &---& $-0.65\pm 0.10$ & $-1.27^{+0.40}_{-0.34}$ \\` The table caption defines CMB as Planck temperature and polarisation data plus CMB lensing from combined Planck and ACT data. Thus the YAML expansion to DESI DR1 BAO, Planck TTTEEE, Planck+ACT lensing, and Union3 agrees. |
| [ ] | cl |  | 68 | OK | Table 3 caption (tab:parameter_table1) | `Results are quoted for the marginalised means and 68\% credible intervals in each case, including for upper limits.` Confidence level in percent. The methods specify mean and standard deviation for symmetric one-dimensional marginal posteriors and the 68% minimal credible interval otherwise. |
| [ ] | constraints.w0.value | -0.65 | -0.65 | OK | Table 3, flat w0waCDM block, DESI+CMB+Union3 row, w or w0 column | `DESI+CMB+Union3 & $0.3230\pm 0.0095$ & $66.53\pm 0.94$ &---& $-0.65\pm 0.10$ & $-1.27^{+0.40}_{-0.34}$ \\` Table 3 is retained as requested. The flat-model body equation eq:DESI_CMB_Union3_w0waCDM instead reports w0=-0.64 +/- 0.11 for the same named combination, so the body and table conflict. |
| [ ] | constraints.w0.err_plus | 0.1 | 0.1 | OK | Table 3, flat w0waCDM block, DESI+CMB+Union3 row, w or w0 column | `DESI+CMB+Union3 & $0.3230\pm 0.0095$ & $66.53\pm 0.94$ &---& $-0.65\pm 0.10$ & $-1.27^{+0.40}_{-0.34}$ \\` Positive magnitude of the symmetric Table 3 uncertainty. The flat-model body equation instead gives w0=-0.64 +/- 0.11. |
| [ ] | constraints.w0.err_minus | 0.1 | 0.1 | OK | Table 3, flat w0waCDM block, DESI+CMB+Union3 row, w or w0 column | `DESI+CMB+Union3 & $0.3230\pm 0.0095$ & $66.53\pm 0.94$ &---& $-0.65\pm 0.10$ & $-1.27^{+0.40}_{-0.34}$ \\` Positive magnitude of the symmetric Table 3 uncertainty. The flat-model body equation instead gives w0=-0.64 +/- 0.11. |
| [ ] | constraints.wa.value | -1.27 | -1.27 | OK | Table 3, flat w0waCDM block, DESI+CMB+Union3 row, wa column | `DESI+CMB+Union3 & $0.3230\pm 0.0095$ & $66.53\pm 0.94$ &---& $-0.65\pm 0.10$ & $-1.27^{+0.40}_{-0.34}$ \\` The flat-model body equation eq:DESI_CMB_Union3_w0waCDM gives the same wa central value and asymmetric uncertainties. |
| [ ] | constraints.wa.err_plus | 0.4 | 0.4 | OK | Table 3, flat w0waCDM block, DESI+CMB+Union3 row, wa column | `DESI+CMB+Union3 & $0.3230\pm 0.0095$ & $66.53\pm 0.94$ &---& $-0.65\pm 0.10$ & $-1.27^{+0.40}_{-0.34}$ \\` Positive magnitude of the published upper uncertainty; the body equation agrees. |
| [ ] | constraints.wa.err_minus | 0.34 | 0.34 | OK | Table 3, flat w0waCDM block, DESI+CMB+Union3 row, wa column | `DESI+CMB+Union3 & $0.3230\pm 0.0095$ & $66.53\pm 0.94$ &---& $-0.65\pm 0.10$ & $-1.27^{+0.40}_{-0.34}$ \\` Positive magnitude of the published lower uncertainty; the body equation agrees. |
| [ ] | model | flat-w0waCDM | flat w0waCDM | VALUE_NOT_IN_QUOTE | Section 5.3 subsection heading and Table 3 model block | `\subsection{Flat $w_0w_a$CDM model}` The selected Table 3 row is in the w0waCDM block without free spatial curvature; the following block separately adds Omega_k. |
| [ ] | neutrinos.sum_mnu | fixed | fixed | VALUE_NOT_IN_QUOTE | Priors table caption (tab:priors), baseline fixed-neutrino assumption | `A single massive neutrino of mass $\sumnu = 0.06 \; \eV$ is assumed, except in the $\Lambda$CDM+$m_\nu$ model, for which we consider three degenerate massive neutrino species ($N_{\nu}=3$ in \texttt{CAMB}).` For this w0waCDM analysis the sum is fixed, using one massive eigenstate; the three-degenerate-species exception applies to the LambdaCDM+m_nu extension. |
| [ ] | neutrinos.value_eV | 0.06 | 0.06 | OK | Priors table caption (tab:priors), sum_mnu expressed in eV | `A single massive neutrino of mass $\sumnu = 0.06 \; \eV$ is assumed, except in the $\Lambda$CDM+$m_\nu$ model, for which we consider three degenerate massive neutrino species ($N_{\nu}=3$ in \texttt{CAMB}).` The value is the sum of neutrino masses in eV, not the mass of each of three degenerate species. |
| [ ] | codes.sampler |  | Metropolis-Hastings MCMC sampler in cob… **differs** | VALUE_NOT_IN_QUOTE | Section 4.3, Cosmological inference | `All Bayesian inference is performed using the Metropolis-Hastings MCMC sampler \cite{LewisMCMC:2002, LewisMCMC:2013} in \texttt{cobaya}.` The paper explicitly states the sampler, but the YAML codes mapping is empty. Additional nested-sampling chains used PolyChord for Bayesian evidence, not the main MCMC constraints. |
| [ ] | codes.boltzmann |  | CAMB **differs** | OK | Section 4.3, Cosmological inference | `When running \texttt{cobaya}, we rely on the Boltzmann code \texttt{CAMB}~\cite{LewisCAMB:2000, HowlettCAMB:2012} for theoretical cosmology calculations.` The paper explicitly states the Boltzmann code, but the YAML codes mapping is empty. |
| [ ] | codes.likelihood |  | Planck official PR3 simall, Commander, … **differs** | VALUE_NOT_IN_QUOTE | Section 4.2, Cosmic Microwave Background; baseline Planck DR1-analysis likelihoods | `We use as our baseline the temperature (TT) and polarisation (EE) auto-spectra, plus their cross-spectra (TE), as incorporated in the \texttt{simall}, \texttt{Commander} (for multipoles $\ell<30$) and \texttt{plik} (for $\ell\geq30$) likelihoods from the official PR3 release` The baseline high-multipole likelihood is official PR3 plik, not the PR4 CamSpec or HiLLiPoP alternatives examined in the appendix. The YAML codes mapping does not record this information. |

### desi-dr2-bbn-thetastar

- datasets: check agreement
- cl: check agreement
- external_priors.theta_star.mean: check agreement
- external_priors.theta_star.mean: paper quotes 100 theta_star; check scaling before use
- external_priors.theta_star.sigma: check agreement
- external_priors.theta_star.sigma: paper quotes 100 theta_star; check scaling before use
- datasets: first pass reported ['DESI BAO+BBN+θ* (Planck)']; compare attempts

| ok? | field | in yaml | agent | status | where | quote |
|---|---|---|---|---|---|---|
| [ ] | statistic | posterior-mean | marginalized posterior means | OK | Table V caption (tab:cosmo_constraints) | `Results quoted for all parameters are the marginalized posterior means and 68\% credible intervals in each case where two-sided constraints are possible, or the 68\% upper limits when only one-sided constraints are possible.` The table caption explicitly identifies the two-sided results as marginalized posterior means, not best-fit or MAP values. |
| [ ] | datasets | ['desi-dr2-bao'] | ['DESI', 'BBN', '$\\theta_*$'] **differs** | OK | Table V, flat \LambdaCDM block, H0 result row | `DESI+BBN+$\theta_*$ & $0.2967\pm 0.0045$ & $68.45\pm 0.47$` The paper labels DESI as DESI DR2 BAO, but this constraint also uses the BBN and CMB acoustic-scale priors. The YAML datasets list containing only desi-dr2-bao is incomplete. The conclusions likewise name DESI BAO, BBN, and the Planck thet… |
| [ ] | cl |  | 68 **differs** | OK | Table V caption; credible-interval percentage | `Results quoted for all parameters are the marginalized posterior means and 68\% credible intervals in each case where two-sided constraints are possible, or the 68\% upper limits when only one-sided constraints are possible.` The two-sided H0 constraint has a 68% credible interval. The YAML entry has no cl field. |
| [ ] | constraints.H0.value | 68.45 | 68.45 | OK | Table V (tab:cosmo_constraints), flat \LambdaCDM block, DESI+BBN+$\theta_*$ row | `DESI+BBN+$\theta_*$ & $0.2967\pm 0.0045$ & $68.45\pm 0.47$` Table V, Eq. 20, and the conclusions all give 68.45 for this combination. A separate DESI+BBN result conflicts elsewhere in the paper, 68.51 in Table V and Eq. 19 versus 68.50 in the conclusions, but that is not this dataset combination. T… |
| [ ] | constraints.H0.err_plus | 0.47 | 0.47 | OK | Table V, DESI+BBN+$\theta_*$ row; symmetric published uncertainty | `DESI+BBN+$\theta_*$ & $0.2967\pm 0.0045$ & $68.45\pm 0.47$` The paper publishes a symmetric uncertainty of 0.47; the positive magnitude is recorded here. |
| [ ] | constraints.H0.err_minus | 0.47 | 0.47 | OK | Table V, DESI+BBN+$\theta_*$ row; symmetric published uncertainty | `DESI+BBN+$\theta_*$ & $0.2967\pm 0.0045$ & $68.45\pm 0.47$` The paper publishes a symmetric uncertainty of 0.47; the positive magnitude is recorded here. |
| [ ] | external_priors.theta_star.mean |  | 1.0411 **differs** | OK | Equation labelled eq:thetastar_prior; mean of the published scaled parameter 100\theta_\ast | `100\theta_\ast = 1.04110 \pm 0.00053.` The published mean is for 100 theta*, not unscaled theta*. The YAML does not provide a numerical mean. The surrounding text identifies this as a Gaussian prior whose mean matches the Planck LCDM result. |
| [ ] | external_priors.theta_star.sigma |  | 0.00053 **differs** | OK | Equation labelled eq:thetastar_prior; standard deviation of the published scaled parameter 100\thet… | `100\theta_\ast = 1.04110 \pm 0.00053.` The published sigma is for 100 theta*, not unscaled theta*. The YAML does not provide a numerical sigma. The text states that this width was conservatively increased by approximately 75% over the Planck-reported uncertainty. |

### desi-dr2-bbn


| ok? | field | in yaml | agent | status | where | quote |
|---|---|---|---|---|---|---|
| [ ] | statistic | posterior-mean | marginalized posterior means | OK | Table V caption (`tab:cosmo_constraints`), text.txt:791 | `Results quoted for all parameters are the marginalized posterior means and 68\% credible intervals in each case where two-sided constraints are possible, or the 68\% upper limits when only one-sided constraints are possible.` The quoted H0 result is a marginalized posterior mean, not a best-fit or MAP value. |
| [ ] | datasets | ['desi-dr2-bao'] | ['DESI', 'BBN'] | OK | Table V, $\Lambda$CDM block, DESI+BBN row, text.txt:747 | `DESI+BBN & $0.2977\pm 0.0086$ & $68.51\pm 0.58$ & --- & --- & --- \\` The paper names the combination DESI+BBN. The caption defines DESI as DESI DR2 BAO, while BBN is the external $\Ob h^2$ prior. This agrees with the YAML dataset plus BBN prior. The separate DESI+BBN+$\theta_*$ combination is not included. |
| [ ] | cl |  | 68 | OK | Table V caption (`tab:cosmo_constraints`), two-sided constraints, text.txt:791 | `Results quoted for all parameters are the marginalized posterior means and 68\% credible intervals in each case where two-sided constraints are possible, or the 68\% upper limits when only one-sided constraints are possible.` The H0 constraint is two-sided, so the table caption specifies a 68% credible interval. |
| [ ] | constraints.H0.value | 68.51 | 68.51 | OK | Table V, $\Lambda$CDM block, DESI+BBN row, $H_0$ [km s$^{-1}$ Mpc$^{-1}$] column, text.txt:747 | `DESI+BBN & $0.2977\pm 0.0086$ & $68.51\pm 0.58$ & --- & --- & --- \\` Table V and Eq. (19) give 68.51. The Conclusions instead report 68.50 with the same $\pm0.58$ uncertainty, a 0.01 central-value discrepancy; the main-table value is retained. The abstract does not quote this H0 value. |
| [ ] | constraints.H0.err_plus | 0.58 | 0.58 | OK | Table V, $\Lambda$CDM block, DESI+BBN row, symmetric $H_0$ uncertainty, text.txt:747 | `DESI+BBN & $0.2977\pm 0.0086$ & $68.51\pm 0.58$ & --- & --- & --- \\` Published symmetric positive error magnitude. Eq. (19) and the Conclusions also give $\pm0.58$. |
| [ ] | constraints.H0.err_minus | 0.58 | 0.58 | OK | Table V, $\Lambda$CDM block, DESI+BBN row, symmetric $H_0$ uncertainty, text.txt:747 | `DESI+BBN & $0.2977\pm 0.0086$ & $68.51\pm 0.58$ & --- & --- & --- \\` Published symmetric negative error magnitude, recorded as positive. Eq. (19) and the Conclusions also give $\pm0.58$. |
| [ ] | external_priors[0].mean | 0.02218 | 0.02218 | OK | Eq. (14) (`eq:BBN_LCDM`), standard $\Lambda$CDM; unscaled prior mean for $\omega_b=\Ob h^2$, text.t… | `\Ob h^2= 0.02218 \pm 0.00055,` The prior is on the physical baryon density $\Ob h^2$, not on $\Ob$ alone; no parameter rescaling is applied. |
| [ ] | external_priors[0].sigma | 0.00055 | 0.00055 | OK | Eq. (14) (`eq:BBN_LCDM`), standard $\Lambda$CDM; unscaled $\pm$ term for $\omega_b=\Ob h^2$, text.t… | `\Ob h^2= 0.02218 \pm 0.00055,` The published $\pm$ term is 0.00055 in the same $\Ob h^2$ scaling as the prior mean; no rescaling is applied. |

### desi-dr2-cmb-desy5-w0wa

- statistic: VALUE_NOT_IN_QUOTE
- preference_over_lcdm_sigma: BAD_FIELD
- w0, wa prior ranges: null
- later DES-SN5YR recalibration not included: null

| ok? | field | in yaml | agent | status | where | quote |
|---|---|---|---|---|---|---|
| [ ] | statistic | posterior-mean | posterior-mean | VALUE_NOT_IN_QUOTE | Section IV, paragraph 2 | `For 1D marginalized posterior results we quote the mean and standard deviation when the distributions are symmetric and the 68\% minimal credible interval when they are not.` The paper explicitly states that means are quoted for symmetric distributions. The values in Table V are presented with symmetric errors for w0 and asymmetric for wa, consistent with this statement. |
| [ ] | datasets | ['desi-dr2-bao', 'planck-camspec-ttteee… | ['DESI', 'CMB', 'DESY5'] | OK | Table V, row 'DESI+CMB+DESY5' | `DESI+CMB+DESY5 & $0.3191\pm 0.0056$ & $66.74\pm 0.56$ & --- & $-0.752\pm 0.057$ & $-0.86^{+0.23}_{-0.20}$` The YAML lists specific likelihood components (planck-camspec-ttteee, etc.) which constitute the 'CMB' dataset in the paper's table labels. The paper defines 'CMB' as using CamSpec, simall, Commander, and Planck+ACT lensing. |
| [ ] | cl |  | 68 | OK | Table V caption | `Results quoted for all parameters are the marginalized posterior means and 68\% credible intervals in each case where two-sided constraints are possible` The YAML does not explicitly state the confidence level, but the values match the 68% credible intervals reported in the paper. |
| [ ] | constraints.w0.value | -0.752 | -0.752 | OK | Table V, row 'DESI+CMB+DESY5', column w0 | `DESI+CMB+DESY5 & $0.3191\pm 0.0056$ & $66.74\pm 0.56$ & --- & $-0.752\pm 0.057$ & $-0.86^{+0.23}_{-0.20}$` Matches the value in Table V. |
| [ ] | constraints.w0.err_plus | 0.057 | 0.057 | OK | Table V, row 'DESI+CMB+DESY5', column w0 | `DESI+CMB+DESY5 & $0.3191\pm 0.0056$ & $66.74\pm 0.56$ & --- & $-0.752\pm 0.057$ & $-0.86^{+0.23}_{-0.20}$` Matches the error in Table V. |
| [ ] | constraints.w0.err_minus | 0.057 | 0.057 | OK | Table V, row 'DESI+CMB+DESY5', column w0 | `DESI+CMB+DESY5 & $0.3191\pm 0.0056$ & $66.74\pm 0.56$ & --- & $-0.752\pm 0.057$ & $-0.86^{+0.23}_{-0.20}$` Matches the error in Table V. |
| [ ] | constraints.wa.value | -0.86 | -0.86 | OK | Table V, row 'DESI+CMB+DESY5', column wa | `DESI+CMB+DESY5 & $0.3191\pm 0.0056$ & $66.74\pm 0.56$ & --- & $-0.752\pm 0.057$ & $-0.86^{+0.23}_{-0.20}$` Matches the value in Table V. |
| [ ] | constraints.wa.err_plus | 0.23 | 0.23 | OK | Table V, row 'DESI+CMB+DESY5', column wa | `DESI+CMB+DESY5 & $0.3191\pm 0.0056$ & $66.74\pm 0.56$ & --- & $-0.752\pm 0.057$ & $-0.86^{+0.23}_{-0.20}$` Matches the error in Table V. |
| [ ] | constraints.wa.err_minus | 0.2 | 0.2 | OK | Table V, row 'DESI+CMB+DESY5', column wa | `DESI+CMB+DESY5 & $0.3191\pm 0.0056$ & $66.74\pm 0.56$ & --- & $-0.752\pm 0.057$ & $-0.86^{+0.23}_{-0.20}$` Matches the error in Table V. |
| [ ] | preference_over_lcdm_sigma | 4.2 | 4.2 | BAD_FIELD | Section IV, paragraph 3 | `The $\dchisq$ values are $-10.7$, $-17.4$, and $-21.0$, corresponding to preferences for the \wowacdm\ model over \lcdm\ at the $2.8\sigma$, $3.8\sigma$, and $4.2\sigma$ levels, for combination with Pantheon+, Union3 and DESY5 respectively.` The text explicitly states 4.2 sigma for the DESY5 combination. |
| [ ] | w0, wa prior ranges |  |  **differs** | BAD_FIELD | Section III, paragraph 2 | `Prior ranges on all sampled parameters match those given in Table 2 of \cite{DESI2024.VI.KP7A}.` The paper does not state the numerical prior ranges in the text; it refers to an external citation (DESI2024.VI.KP7A). The YAML does not specify prior ranges, so this is a verification of the source of the priors rather than the values the… |
| [ ] | later DES-SN5YR recalibration not included |  |  | BAD_FIELD | Section III, subsection SNe | `There are three recent SNe datasets and likelihoods available for cosmology: the Pantheon+ \cite{Scolnic:2021amr,Brout:2022}, Union3 \cite{Rubin:2023} and Dark Energy Survey Year 5 (DESY5; \cite{DES:2024tys})` The paper uses the DESY5 likelihood as provided in the cited reference (DES:2024tys). It does not mention any subsequent recalibration or updates to the DESY5 dataset beyond what is in that citation. |

### desi-dr2-cmb-lcdm

- datasets: VALUE_NOT_IN_QUOTE

| ok? | field | in yaml | agent | status | where | quote |
|---|---|---|---|---|---|---|
| [ ] | statistic | posterior-mean | marginalized posterior means | OK | Table V caption (tab:cosmo_constraints), text.txt line 791 | `Results quoted for all parameters are the marginalized posterior means and 68\% credible intervals in each case where two-sided constraints are possible` The quoted H0 result is a marginalized posterior mean, not a best fit or MAP. The methods describe best-fit/MAP calculations separately. |
| [ ] | datasets | ['desi-dr2-bao', 'planck-camspec-ttteee… | ['DESI+CMB'] | OK | Table V, flat-LCDM block, DESI+CMB row, text.txt line 749 | `DESI+CMB & $0.3027\pm 0.0036$ & $68.17\pm 0.28$ & --- & --- & --- \\` This is the paper's label for the full combination. The caption defines DESI as DESI DR2 BAO; the CMB components are documented in the following claim. |
| [ ] | datasets | ['desi-dr2-bao', 'planck-camspec-ttteee… | ['\\Planck\\ $TT$, $EE$ and $TE$: \\tex… | VALUE_NOT_IN_QUOTE | Section External Data, CMB baseline definition, text.txt line 686 | `the temperature ($TT$), polarization ($EE$) and cross ($TE$) power spectra from \Planck, specifically using the \texttt{simall}, \texttt{Commander} (for $\ell<30$) and \texttt{CamSpec} (for $\ell\geq30$) likelihoods, plus the combination of \Planck\ and ACT DR6 CMB lensing` These are the components of CMB in DESI+CMB and correspond to planck-camspec-ttteee, planck-simall, planck-commander, and planck-act-dr6-lensing. Table V's caption states that DESI labels DESI DR2 BAO. |
| [ ] | model | flat-LCDM | flat $\Lambda$CDM | OK | Abstract, text.txt line 276; Table V base-LCDM block, lines 744-749 | `The results are well described by a flat $\Lambda$CDM model` The target row is in Table V's base LCDM block; curvature is varied only in the separate LCDM+Omega_K block. |
| [ ] | cl |  | 68 | OK | Table V caption, text.txt line 791 | `Results quoted for all parameters are the marginalized posterior means and 68\% credible intervals in each case where two-sided constraints are possible` H0 has a two-sided constraint, so its quoted interval is at the 68% credible level. |
| [ ] | constraints.H0.value | 68.17 | 68.17 | OK | Table V, H0 column, flat-LCDM DESI+CMB row, text.txt line 749; Eq. (21), lines 832-837 | `DESI+CMB & $0.3027\pm 0.0036$ & $68.17\pm 0.28$ & --- & --- & --- \\` Units are km s^-1 Mpc^-1. Eq. (21) repeats 68.17±0.28 exactly. Neither the abstract nor Conclusions gives a conflicting DESI+CMB H0 value. Separately, Conclusions reports DESI+BBN H0=68.50±0.58, whereas the main text and Table V give 68.51… |
| [ ] | constraints.H0.err_plus | 0.28 | 0.28 | OK | Table V, H0 column, flat-LCDM DESI+CMB row, text.txt line 749; Eq. (21), lines 832-837 | `DESI+CMB & $0.3027\pm 0.0036$ & $68.17\pm 0.28$ & --- & --- & --- \\` The paper prints a symmetric ±0.28 uncertainty; the positive error magnitude is therefore 0.28. |
| [ ] | constraints.H0.err_minus | 0.28 | 0.28 | OK | Table V, H0 column, flat-LCDM DESI+CMB row, text.txt line 749; Eq. (21), lines 832-837 | `DESI+CMB & $0.3027\pm 0.0036$ & $68.17\pm 0.28$ & --- & --- & --- \\` The paper prints a symmetric ±0.28 uncertainty; the negative error magnitude is therefore 0.28. |

### desi-dr2-cmb-pantheonplus-w0wa

- preference_over_lcdm_sigma: BAD_FIELD
- external_priors.w0: check agreement
- external_priors.wa: check agreement
- constraints.w0.value: check agreement
- w0, wa prior ranges: omitted by verifier; compare attempts

| ok? | field | in yaml | agent | status | where | quote |
|---|---|---|---|---|---|---|
| [ ] | statistic | posterior-mean | marginalized posterior means | OK | Table V caption, tab:cosmo_constraints, line 791 | `Results quoted for all parameters are the marginalized posterior means and 68\% credible intervals in each case where two-sided constraints are possible, or the 68\% upper limits when only one-sided constraints are possible.` The quoted parameter values are marginalized posterior means, not best-fit or MAP values. The methods further specify mean and standard deviation for symmetric distributions and the 68% minimal credible interval otherwise. The separate pre… |
| [ ] | datasets | ['desi-dr2-bao', 'planck-camspec-ttteee… | ['DESI', 'CMB', 'Pantheon+'] | OK | Table V, flat w0waCDM block, DESI+CMB+Pantheon+ row, line 776 | `DESI+CMB+Pantheon+ & $0.3114\pm 0.0057$ & $67.51\pm 0.59$ & --- & $-0.838\pm 0.055$ & $-0.62^{+0.22}_{-0.19}$ \\` The paper names the combination DESI+CMB+Pantheon+. DESI denotes DESI DR2 BAO. The methods define baseline CMB as Planck TT, TE and EE using simall, Commander and CamSpec, plus Planck+ACT DR6 lensing, agreeing with the expanded YAML datase… |
| [ ] | cl |  | 68 | OK | Table V caption, tab:cosmo_constraints, line 791 | `Results quoted for all parameters are the marginalized posterior means and 68\% credible intervals in each case where two-sided constraints are possible, or the 68\% upper limits when only one-sided constraints are possible.` The two-sided w0 and wa uncertainties are 68% credible intervals. The abstract and conclusions likewise refer to 68% credible regions. |
| [ ] | constraints.w0.value | -0.838 | -0.838 | OK | Table V, flat w0waCDM block, DESI+CMB+Pantheon+ row, line 776 | `DESI+CMB+Pantheon+ & $0.3114\pm 0.0057$ & $67.51\pm 0.59$ & --- & $-0.838\pm 0.055$ & $-0.62^{+0.22}_{-0.19}$ \\` The main-results equation labelled eq:w0wa_DESI_CMB_P+ repeats -0.838 exactly. The abstract does not quote a w0 point estimate, so there is no abstract/table digit discrepancy. |
| [ ] | constraints.w0.err_plus | 0.055 | 0.055 | OK | Table V, flat w0waCDM block, DESI+CMB+Pantheon+ row, line 776 | `DESI+CMB+Pantheon+ & $0.3114\pm 0.0057$ & $67.51\pm 0.59$ & --- & $-0.838\pm 0.055$ & $-0.62^{+0.22}_{-0.19}$ \\` The published symmetric plus-or-minus uncertainty is stored as a positive error magnitude; the same value appears in eq:w0wa_DESI_CMB_P+. |
| [ ] | constraints.w0.err_minus | 0.055 | 0.055 | OK | Table V, flat w0waCDM block, DESI+CMB+Pantheon+ row, line 776 | `DESI+CMB+Pantheon+ & $0.3114\pm 0.0057$ & $67.51\pm 0.59$ & --- & $-0.838\pm 0.055$ & $-0.62^{+0.22}_{-0.19}$ \\` The printed \pm 0.055 supplies the symmetric lower error; its magnitude is 0.055. The same value appears in eq:w0wa_DESI_CMB_P+. |
| [ ] | constraints.wa.value | -0.62 | -0.62 | OK | Table V, flat w0waCDM block, DESI+CMB+Pantheon+ row, line 776 | `DESI+CMB+Pantheon+ & $0.3114\pm 0.0057$ & $67.51\pm 0.59$ & --- & $-0.838\pm 0.055$ & $-0.62^{+0.22}_{-0.19}$ \\` The main-results equation labelled eq:w0wa_DESI_CMB_P+ repeats -0.62 exactly. The abstract does not quote a wa point estimate. |
| [ ] | constraints.wa.err_plus | 0.22 | 0.22 | OK | Table V, flat w0waCDM block, DESI+CMB+Pantheon+ row, line 776 | `DESI+CMB+Pantheon+ & $0.3114\pm 0.0057$ & $67.51\pm 0.59$ & --- & $-0.838\pm 0.055$ & $-0.62^{+0.22}_{-0.19}$ \\` Upper member of the published asymmetric 68% credible interval; also repeated in eq:w0wa_DESI_CMB_P+. |
| [ ] | constraints.wa.err_minus | 0.19 | 0.19 | OK | Table V, flat w0waCDM block, DESI+CMB+Pantheon+ row, line 776 | `DESI+CMB+Pantheon+ & $0.3114\pm 0.0057$ & $67.51\pm 0.59$ & --- & $-0.838\pm 0.055$ & $-0.62^{+0.22}_{-0.19}$ \\` The published subscript is -0.19; per the requested convention, err_minus is recorded as the positive magnitude 0.19. The same interval appears in eq:w0wa_DESI_CMB_P+. |
| [ ] | preference_over_lcdm_sigma | 2.8 | 2.8 | BAD_FIELD | tab:dchisq, DESI+CMB+Pantheon+ row, line 914 | `DESI+CMB+Pantheon+ & $-10.7$ & $2.8\sigma$ & $-6.8$ \\` This is the frequentist significance obtained from Delta chi-square MAP = -10.7 with two extra free parameters, not a posterior credible level. The abstract gives only the 2.8-4.2 sigma range across SNe samples; the conclusions and Figure … |
| [ ] | external_priors.w0 |  | [-3, 1] **differs** | OK | Dark Energy section, uniform parameter-prior statement, line 858; unscaled w0 limits | `We therefore adopt wide uniform priors on the parameters, $w_0\in\mathcal{U}[-3, 1]$ and $\wa\in\mathcal{U}[-3, 2]$, together with imposing the condition $w_0+\wa<0$ to enforce early matter domination.` The paper states a uniform w0 prior on [-3, 1], with no additional scaling. It also imposes w0+wa<0. The YAML external_priors list is empty and does not record these model-parameter priors. |
| [ ] | external_priors.wa |  | [-3, 2] **differs** | OK | Dark Energy section, uniform parameter-prior statement, line 858; unscaled wa limits | `We therefore adopt wide uniform priors on the parameters, $w_0\in\mathcal{U}[-3, 1]$ and $\wa\in\mathcal{U}[-3, 2]$, together with imposing the condition $w_0+\wa<0$ to enforce early matter domination.` The paper states a uniform wa prior on [-3, 2], with no additional scaling, jointly with w0+wa<0. The YAML external_priors list is empty and does not record these model-parameter priors. |
| [ ] | constraints.w0.value | -0.838 | -0.845 **differs** | OK | Neutrino-constraints table, w0waCDM+sum_mnu block, DESI BAO+CMB+Pantheon+ row, line 1031 | `DESI BAO+CMB+Pantheon+ & $0.3109\pm 0.0057$ & $67.54\pm 0.59$ & $99.62\pm 0.86$ & $< 0.117$ & $-0.845\pm 0.055$ & $-0.57^{+0.23}_{-0.19}$ \\` Different-number alert, not a contradiction of the target result: this row allows the neutrino mass to vary, unlike the fiducial fixed-0.06-eV Table V analysis. It gives w0=-0.845+/-0.055 and wa=-0.57(+0.23,-0.19). Table V separately gives… |

### desi-dr2-cmb-union3-w0wa

- statistic: VALUE_NOT_IN_QUOTE
- datasets: VALUE_NOT_IN_QUOTE
- preference_over_lcdm_sigma: BAD_FIELD
- w0, wa prior ranges: null

| ok? | field | in yaml | agent | status | where | quote |
|---|---|---|---|---|---|---|
| [ ] | statistic | posterior-mean | posterior-mean | VALUE_NOT_IN_QUOTE | Section IV, paragraph 2 | `For 1D marginalized posterior results we quote the mean and standard deviation when the distributions are symmetric and the 68\% minimal credible interval when they are not.` The paper states it quotes the mean. The YAML specifies 'posterior-mean'. |
| [ ] | datasets | ['desi-dr2-bao', 'planck-camspec-ttteee… | ['DESI DR2 BAO', 'CMB', 'Union3'] | VALUE_NOT_IN_QUOTE | Table V, row 'DESI+CMB+Union3' | `DESI+CMB+Union3 & $0.3275\pm 0.0086$ & $65.91\pm 0.84$ & --- & $-0.667\pm 0.088$ & $-1.09^{+0.31}_{-0.27}$` The paper labels the combination 'DESI+CMB+Union3'. The YAML lists specific components (desi-dr2-bao, planck-camspec-ttteee, planck-simall, planck-commander, planck-act-dr6-lensing, union3) which constitute the 'CMB' and 'DESI' and 'Union3… |
| [ ] | cl |  | 68 | OK | Table V caption | `Results quoted for all parameters are the marginalized posterior means and 68\% credible intervals in each case where two-sided constraints are possible` The YAML does not explicitly state CL in the constraints block, but the values match the 68% intervals. |
| [ ] | constraints.w0.value | -0.667 | -0.667 | OK | Table V, row 'DESI+CMB+Union3', column w0 | `DESI+CMB+Union3 & $0.3275\pm 0.0086$ & $65.91\pm 0.84$ & --- & $-0.667\pm 0.088$ & $-1.09^{+0.31}_{-0.27}$` Matches Table V. |
| [ ] | constraints.w0.err_plus | 0.088 | 0.088 | OK | Table V, row 'DESI+CMB+Union3', column w0 | `DESI+CMB+Union3 & $0.3275\pm 0.0086$ & $65.91\pm 0.84$ & --- & $-0.667\pm 0.088$ & $-1.09^{+0.31}_{-0.27}$` Matches Table V. |
| [ ] | constraints.w0.err_minus | 0.088 | 0.088 | OK | Table V, row 'DESI+CMB+Union3', column w0 | `DESI+CMB+Union3 & $0.3275\pm 0.0086$ & $65.91\pm 0.84$ & --- & $-0.667\pm 0.088$ & $-1.09^{+0.31}_{-0.27}$` Matches Table V. |
| [ ] | constraints.wa.value | -1.09 | -1.09 | OK | Table V, row 'DESI+CMB+Union3', column wa | `DESI+CMB+Union3 & $0.3275\pm 0.0086$ & $65.91\pm 0.84$ & --- & $-0.667\pm 0.088$ & $-1.09^{+0.31}_{-0.27}$` Matches Table V. |
| [ ] | constraints.wa.err_plus | 0.31 | 0.31 | OK | Table V, row 'DESI+CMB+Union3', column wa | `DESI+CMB+Union3 & $0.3275\pm 0.0086$ & $65.91\pm 0.84$ & --- & $-0.667\pm 0.088$ & $-1.09^{+0.31}_{-0.27}$` Matches Table V. |
| [ ] | constraints.wa.err_minus | 0.27 | 0.27 | OK | Table V, row 'DESI+CMB+Union3', column wa | `DESI+CMB+Union3 & $0.3275\pm 0.0086$ & $65.91\pm 0.84$ & --- & $-0.667\pm 0.088$ & $-1.09^{+0.31}_{-0.27}$` Matches Table V. |
| [ ] | preference_over_lcdm_sigma | 3.8 | 3.8 | BAD_FIELD | Section IV, paragraph 4 | `The $\dchisq$ values are $-10.7$, $-17.4$, and $-21.0$, corresponding to preferences for the \wowacdm\ model over \lcdm\ at the $2.8\sigma$, $3.8\sigma$, and $4.2\sigma$ levels, for combination with Pantheon+, Union3 and DESY5 respectively.` The text explicitly states 3.8 sigma for Union3. |
| [ ] | w0, wa prior ranges |  |  **differs** | BAD_FIELD | Section III, paragraph 3 | `Prior ranges on all sampled parameters match those given in Table 2 of \cite{DESI2024.VI.KP7A}.` The paper does not state the numerical prior ranges in the text, only referencing an external paper. The YAML does not specify prior ranges, so this is a verification of the 'to_verify' item. Since the value is not in the text, it is null. |

### desi-dr2-cmb-w0wa

- statistic: VALUE_NOT_IN_QUOTE
- datasets: VALUE_NOT_IN_QUOTE
- to_verify: null

| ok? | field | in yaml | agent | status | where | quote |
|---|---|---|---|---|---|---|
| [ ] | statistic | posterior-mean | posterior-mean | VALUE_NOT_IN_QUOTE | Section IV, paragraph 2 | `For 1D marginalized posterior results we quote the mean and standard deviation when the distributions are symmetric and the 68\% minimal credible interval when they are not.` The paper explicitly states that means and standard deviations are quoted for symmetric distributions. |
| [ ] | datasets | ['desi-dr2-bao', 'planck-camspec-ttteee… | ['DESI BAO', 'CMB'] | VALUE_NOT_IN_QUOTE | Table V, row 'DESI+CMB' | `DESI+CMB & $0.353\pm 0.021$ & $63.6^{+1.6}_{-2.1}$ & --- & $-0.42\pm 0.21$ & $-1.75\pm 0.58$` The YAML lists specific Planck likelihoods (CamSpec, Simall, Commander) and ACT lensing. The paper text confirms these are the components of the 'CMB' likelihood used in the baseline analysis (Section III.C). |
| [ ] | cl |  | 68 | OK | Table V caption | `Results quoted for all parameters are the marginalized posterior means and 68\% credible intervals in each case where two-sided constraints are possible` The YAML does not explicitly state the CL, but the errors provided match the 68% credible intervals reported in the paper. |
| [ ] | constraints.w0.value | -0.42 | -0.42 | OK | Table V, row 'DESI+CMB' | `DESI+CMB & $0.353\pm 0.021$ & $63.6^{+1.6}_{-2.1}$ & --- & $-0.42\pm 0.21$ & $-1.75\pm 0.58$` Matches the value in Table V. |
| [ ] | constraints.w0.err_plus | 0.21 | 0.21 | OK | Table V, row 'DESI+CMB' | `DESI+CMB & $0.353\pm 0.021$ & $63.6^{+1.6}_{-2.1}$ & --- & $-0.42\pm 0.21$ & $-1.75\pm 0.58$` Matches the error in Table V. |
| [ ] | constraints.w0.err_minus | 0.21 | 0.21 | OK | Table V, row 'DESI+CMB' | `DESI+CMB & $0.353\pm 0.021$ & $63.6^{+1.6}_{-2.1}$ & --- & $-0.42\pm 0.21$ & $-1.75\pm 0.58$` Matches the error in Table V. |
| [ ] | constraints.wa.value | -1.75 | -1.75 | OK | Table V, row 'DESI+CMB' | `DESI+CMB & $0.353\pm 0.021$ & $63.6^{+1.6}_{-2.1}$ & --- & $-0.42\pm 0.21$ & $-1.75\pm 0.58$` Matches the value in Table V. |
| [ ] | constraints.wa.err_plus | 0.58 | 0.58 | OK | Table V, row 'DESI+CMB' | `DESI+CMB & $0.353\pm 0.021$ & $63.6^{+1.6}_{-2.1}$ & --- & $-0.42\pm 0.21$ & $-1.75\pm 0.58$` Matches the error in Table V. |
| [ ] | constraints.wa.err_minus | 0.58 | 0.58 | OK | Table V, row 'DESI+CMB' | `DESI+CMB & $0.353\pm 0.021$ & $63.6^{+1.6}_{-2.1}$ & --- & $-0.42\pm 0.21$ & $-1.75\pm 0.58$` Matches the error in Table V. |
| [ ] | to_verify | ['w0, wa prior ranges (paper refers to … |  | BAD_FIELD | Section III.D, paragraph 1 | `Prior ranges on all sampled parameters match those given in Table 2 of \cite{DESI2024.VI.KP7A}.` The paper states the priors match Ref 38 (DESI2024.VI.KP7A) but does not list the specific numerical ranges for w0 and wa in the provided text excerpts. |

### gwtc4-sirens

- constraints.H0.value: null
- datasets: QUOTE_NOT_FOUND
- model: VALUE_NOT_IN_QUOTE
- to_verify.value: null
- to_verify.H0 prior range: null
- to_verify.population model: BAD_FIELD

| ok? | field | in yaml | agent | status | where | quote |
|---|---|---|---|---|---|---|
| [ ] | constraints.H0.value |  |  | NULL_STATED | contents__3-results.tex, Section 4.1 | `This yields $ H_0 = \HzeroCatFullpopCombinedsixty \, (\HzeroCatFullpopCombinedninety) \, \Hunit$` The paper text contains LaTeX macros (\HzeroCatFullpopCombinedsixty) instead of numeric values for the main result. The specific numerical value is not stated in the provided excerpts. |
| [ ] | statistic | posterior | median | OK | contents__3-results.tex, Section 4 | `When quoting results, we report the median value plus its 68.3\% (90\%) symmetric \ac{CI}.` The YAML specifies "posterior", which is consistent with the paper reporting the median of the posterior distribution. |
| [ ] | datasets | ['gwtc-4.0', 'glade-plus', 'gw170817'] | ['GWTC-4.0', 'GLADE+', 'GW170817'] | QUOTE_NOT_FOUND | contents__3-results.tex, Section 4.1 | `Section~\ref{subsec:lcdm_results} focuses on the measurement of $H_0$ in a flat-$\Lambda$CDM model, obtained by combining population information with galaxy catalog data from GLADE+ ... and the bright siren result of GW170817.` The paper uses GWTC-4.0 (implied by "thisgwtc" and title context), GLADE+ for dark sirens, and GW170817 as a bright siren. |
| [ ] | cl |  | 68.3 | OK | contents__3-results.tex, Section 4 | `When quoting results, we report the median value plus its 68.3\% (90\%) symmetric \ac{CI}.` The primary confidence level reported is 68.3%. |
| [ ] | model | flat-LCDM | flat-LCDM | VALUE_NOT_IN_QUOTE | contents__1-introduction.tex, End of Introduction | `Throughout this paper, unless otherwise stated, we assume a flat-$\Lambda$CDM cosmology` The main analysis assumes a flat-LambdaCDM model. |
| [ ] | to_verify.value |  |  | BAD_FIELD | contents__3-results.tex, Section 4.1 | `This yields $ H_0 = \HzeroCatFullpopCombinedsixty \, (\HzeroCatFullpopCombinedninety) \, \Hunit$` Numeric value not present in text excerpts (macros used). |
| [ ] | to_verify.H0 prior range |  |  | BAD_FIELD | contents__2-method.tex | `not stated` The H0 prior range is not explicitly stated in the provided excerpts. |
| [ ] | to_verify.population model |  | FullPop-4.0 | BAD_FIELD | contents__2-method.tex, Section 2.3 | `we compare our analysis obtained using \textit{single\textendash population} models ... to that obtained using a \textit{multi-population} model ... i.e., the \fullpop model.` The fiducial model is FullPop-4.0 (multi-population). |

### h0dn-2025

- statistic: VALUE_NOT_IN_QUOTE
- datasets: VALUE_NOT_IN_QUOTE
- cl: VALUE_NOT_IN_QUOTE
- ladder: null
- depends_on: null
- unanswered: ladder (full list of indicators and anchors)
- unanswered: depends_on

| ok? | field | in yaml | agent | status | where | quote |
|---|---|---|---|---|---|---|
| [ ] | constraints.H0.value | 73.5 | 73.5 | OK | vardef.tex (Hvaluebase definition) | `\newcommand{\Hvaluebase}{73.50}` The abstract uses the macro \Hvaluebase which is defined as 73.50 in vardef.tex. The main results table (Tables/vartable.tex) lists V00 (Baseline) as 73.499. The YAML value 73.5 matches the rounded value in vardef.tex and the abstract pres… |
| [ ] | constraints.H0.err_plus | 0.81 | 0.81 | OK | vardef.tex (Herrorbase definition) | `\newcommand{\Herrorbase}{0.81}` The abstract uses the macro \Herrorbase which is defined as 0.81 in vardef.tex. The main results table (Tables/vartable.tex) lists V00 (Baseline) 1-sigma error as 0.809. The YAML value 0.81 matches the rounded value in vardef.tex. |
| [ ] | constraints.H0.err_minus | 0.81 | 0.81 | OK | vardef.tex (Herrorbase definition) | `\newcommand{\Herrorbase}{0.81}` The paper reports symmetric errors for the baseline result. The abstract uses the macro \Herrorbase which is defined as 0.81 in vardef.tex. |
| [ ] | statistic | covariance-weighted-network | covariance-weighted-network | VALUE_NOT_IN_QUOTE | abstract | `A covariance-weighted combination yields a relative uncertainty of 1.1\% (baseline) or 0.9\% (all estimators);` The paper describes the method as a covariance-weighted combination. The appendix notes that due to linearity and Gaussianity, the Best Linear Unbiased Estimator (BLUE) is used, which corresponds to the maximum likelihood/posterior mean in… |
| [ ] | datasets | ['distance-network'] | ['distance-network'] | VALUE_NOT_IN_QUOTE | abstract | `we constructed a rigorous and transparent \textit{Distance Network} to find a consensus value and uncertainty for the locally-measured Hubble constant.` The paper refers to the combined dataset as the 'Distance Network' or 'Local Distance Network'. The YAML label 'distance-network' is consistent. |
| [ ] | cl |  | 68 | VALUE_NOT_IN_QUOTE | Tables/vartable.tex | `\# & $ H_0 $ & 1--$\sigma$ & \multicolumn{1}{c}{$ \chi^2 $} & $ N_{\rm dof} $ & Reduced & Description \\` The table header explicitly states '1--$\sigma$', which corresponds to 68% confidence level. The YAML does not specify CL, but standard reporting implies 1-sigma. |
| [ ] | ladder | {'anchors': [], 'primary': ['cepheid', … |  **differs** | NULL_STATED | abstract | `A broad and comprehensive list of experts across all relevant distance measurement domains were invited to critically review the available data sets, spanning parallaxes, detached eclipsing binaries (DEB), masers, Cepheids, the Tip of the Red Giant Branch (TRGB), Miras, carbon-rich AGB stars (JAGB)…` The YAML lists specific primary/secondary indicators. The paper lists a broader set including DEB, Parallax, FP, and TF. The YAML 'primary' list (cepheid, trgb, jagb, mira, maser) and 'secondary' list (sn-ia, sn-ii, sbf, tully-fisher) are … |
| [ ] | depends_on | ['sh0es-r22', 'cchp-2025-trgb', 'mcp-20… |  **differs** | NULL_STATED | abstract | `Compared to early Universe+$\Lambda$CDM results, our result differs by $\Hsigmabase\sigma$ from the CMB anisotropies within flat $\Lambda$CDM, $ \Hvaluecmb \pm \Herrorcmb \Hunit $ from Planck+SPT+ACT \citep[Eq.~(54)~of][]{2025arXiv250620707C} and $5.0\sigma$ from BBN+BAO within flat $\Lambda$CDM fr…` The YAML lists 'sh0es-r22', 'cchp-2025-trgb', 'mcp-2020' as dependencies. The paper cites these works (e.g., Riess et al. 2022, Freedman et al. 2025, Pesce et al. 2020) as sources for data/calibrations, but the 'Distance Network' is a new … |

### mcp-2020

- cl: null
- ladder.n_objects: VALUE_NOT_IN_QUOTE
- cl: first pass reported [68]; compare attempts
- n_objects: omitted by verifier; compare attempts

| ok? | field | in yaml | agent | status | where | quote |
|---|---|---|---|---|---|---|
| [ ] | statistic | posterior | posterior median | OK | Table 2 (tab:HubbleConstants), table comments | `For each fit we quote the posterior median and 1$\sigma$ confidence interval (i.e., 16th to 84th percentile).` The table explicitly identifies the quoted central values as posterior medians, refining the YAML value posterior. Figure 1 maximum-likelihood wording concerns the plotted distance-velocity relation, not the statistic quoted in Table 2. |
| [ ] | datasets | ['mcp-masers'] | ['UGC 3789', 'NGC 6264', 'NGC 6323', 'N… | OK | Abstract; fiducial combination labeled Fit using all galaxies in Table 2 treatment (1) | `UGC 3789, NGC 6264, NGC 6323, and NGC 5765b. Combining these updated distance measurements with those for the maser galaxies CGCG 074-064 and NGC 4258, and assuming a fixed velocity uncertainty of 250\,\kms associated with peculiar motions` The YAML mcp-masers label corresponds to this six-galaxy, maser-only combination. The fiducial fit assigns a fixed peculiar-velocity uncertainty of 250 km/s and applies no peculiar-velocity corrections. |
| [ ] | cl |  |  **differs** | NULL_STATED | Table 2 (tab:HubbleConstants), table comments | `For each fit we quote the posterior median and 1$\sigma$ confidence interval (i.e., 16th to 84th percentile).` not stated as a numeric percent; the paper specifies a 1$\sigma$ interval from the 16th to the 84th percentile. The YAML entry does not explicitly record cl. |
| [ ] | constraints.H0.value | 73.9 | 73.9 | OK | Table 2 (tab:HubbleConstants), treatment (1), Fit using all galaxies | `& \textbf{Fit using all galaxies:} & 73.9^{+3.0}_{-3.0} \\` The main table, abstract, and conclusions all give 73.9 at the same precision. An unrelated internal discrepancy occurs for the alternative 2M++ treatment: Table 2 gives 71.8^{+2.7}_{-2.7}, whereas Section 3.4 gives 71.8 \pm 2.9. |
| [ ] | constraints.H0.err_plus | 3.0 | 3.0 | OK | Table 2 (tab:HubbleConstants), treatment (1), Fit using all galaxies | `& \textbf{Fit using all galaxies:} & 73.9^{+3.0}_{-3.0} \\` Positive upper-error magnitude; the abstract and conclusions likewise report \pm 3.0. |
| [ ] | constraints.H0.err_minus | 3.0 | 3.0 | OK | Table 2 (tab:HubbleConstants), treatment (1), Fit using all galaxies | `& \textbf{Fit using all galaxies:} & 73.9^{+3.0}_{-3.0} \\` Positive lower-error magnitude; the abstract and conclusions likewise report \pm 3.0. |
| [ ] | ladder.n_objects | 6 | 6 | VALUE_NOT_IN_QUOTE | Section 3.1 (sec:PeculiarUncertainties), fiducial all-galaxy fit | `The result from fitting this model to all six maser galaxies simultaneously is $H_0 = 73.9 \pm 3.0$\,\kmsmpc, and \autoref{tab:HubbleConstants} lists the values obtained from leave-one-out jackknife tests.` The paper writes the count as six; the conclusions also state that the constraint considers only six megamaser-hosting galaxies. |

### planck2018-base

- constraints.H0.value: check agreement
- constraints.H0.err_plus: check agreement
- constraints.H0.err_minus: check agreement
- neutrinos.sum_mnu: VALUE_NOT_IN_QUOTE
- codes.boltzmann: check verbatim quote/length
- codes.likelihood: check verbatim quote/length
- statistic: first pass reported ['posterior-mean']; compare attempts
- datasets: first pass reported ['TTTEEE+lowE+lensing']; compare attempts
- neutrinos.sum_mnu: first pass reported [0.06]; compare attempts
- to_verify: omitted by verifier; compare attempts

| ok? | field | in yaml | agent | status | where | quote |
|---|---|---|---|---|---|---|
| [ ] | statistic | posterior-mean | marginalized means | OK | Table 2 (table:default), caption, line 2212 | `Results for the parameter best fits, marginalized means and $68\,\%$ errors from our default analysis using the \plik\ likelihood are given in the first two numerical columns.` The text preceding Table 2 explicitly calls these "marginalized posterior mean values." The selected H0 result is therefore the Plik posterior mean, not the separate Plik best-fit value of 67.32. |
| [ ] | datasets | ['planck-2018-ttteee', 'planck-2018-low… | ['\\planckalllensing'] | OK | Table 2 (table:default), caption, line 2212; label definitions at lines 229-249 | `Base-\lcdm\ cosmological parameters from \planckalllensing.` This is the paper label verbatim. Its macro definitions expand to Planck TT,TE,EE+lowE+lensing, matching planck-2018-ttteee, planck-2018-lowE, and planck-2018-lensing. No BAO or other external dataset enters this result. |
| [ ] | cl |  | 68 | OK | Table 2 (table:default), caption, line 2212; percent | `Results for the parameter best fits, marginalized means and $68\,\%$ errors from our default analysis using the \plik\ likelihood are given in the first two numerical columns.` The H0 uncertainty is a 68% marginalized-posterior interval. |
| [ ] | constraints.H0.value | 67.4 | 67.36 **differs** | OK | Table 2 (table:default), H_0 row, Plik [1] marginalized-mean column, line 2250; km s^-1 Mpc^-1 | `$H_0 \,[\Hunit]$& $67.32$& $67.36\pm0.54*$& $67.39\pm0.54*$& $+0.1$& $67.37\pm0.54*$\cr` YAML gives 67.4, but the preferred main-table Plik posterior mean is 67.36. The abstract and conclusions give the rounded 67.4±0.5. The same Table 2 row separately gives Plik best fit 67.32, CamSpec 67.39±0.54, and Combined 67.37±0.54. Els… |
| [ ] | constraints.H0.err_plus | 0.5 | 0.54 **differs** | OK | Table 2 (table:default), H_0 row, Plik [1] marginalized-mean column, line 2250; km s^-1 Mpc^-1 | `$H_0 \,[\Hunit]$& $67.32$& $67.36\pm0.54*$& $67.39\pm0.54*$& $+0.1$& $67.37\pm0.54*$\cr` The published symmetric table uncertainty is ±0.54, whereas YAML records the abstract-rounded 0.5. |
| [ ] | constraints.H0.err_minus | 0.5 | 0.54 **differs** | OK | Table 2 (table:default), H_0 row, Plik [1] marginalized-mean column, line 2250; km s^-1 Mpc^-1 | `$H_0 \,[\Hunit]$& $67.32$& $67.36\pm0.54*$& $67.39\pm0.54*$& $+0.1$& $67.37\pm0.54*$\cr` The published table uses a symmetric ±0.54 uncertainty; the negative error magnitude is therefore 0.54. |
| [ ] | neutrinos.sum_mnu | fixed | fixed | VALUE_NOT_IN_QUOTE | Section 2.1, Theoretical model, line 1462 | `Our baseline assumption is the \lcdm\ model with purely adiabatic scalar primordial perturbations with a power-law spectrum. We assume three neutrinos species, approximated as two massless states and a single massive neutrino of mass $m_\nu = 0.06\eV$.` The baseline fixes the massive eigenstate at 0.06 eV rather than sampling the neutrino mass. |
| [ ] | neutrinos.value_eV | 0.06 | 0.06 | OK | Section 2.1, Theoretical model, line 1462; eV | `We assume three neutrinos species, approximated as two massless states and a single massive neutrino of mass $m_\nu = 0.06\eV$.` With two massless states and one 0.06 eV massive state, this is the baseline minimal-mass assumption; it is not a fitted neutrino-mass constraint. |
| [ ] | codes.boltzmann | CAMB | CAMB | OK | Section 2.1, Theoretical model, lines 1485-1487 | `Our main results are based upon the lensed CMB power spectra computed with the August 2017 version of the \CAMB\footnote{\url{https://camb.info}} Boltzmann code` The main results use the August 2017 version of CAMB. |
| [ ] | codes.sampler | CosmoMC | CosmoMC | OK | Section 2.1, Theoretical model, line 1487 | `Boltzmann code \citep{Lewis:1999bs} and parameter constraints are based on the July 2018 version of {\tt CosmoMC}\footnote{\url{https://cosmologist.info/cosmomc/}} \citep{Lewis:2002ah,Lewis:2013hha}.` Parameter constraints use the July 2018 version of CosmoMC. |
| [ ] | codes.likelihood | Plik | Plik | OK | Section 2.2, Power spectra and likelihoods, lines 1543-1545 | `The \plik\ likelihood, which is adopted as the baseline in this paper, is described in Sect.~\ref{sec:plik}` Plik is the baseline high-multipole likelihood and the likelihood used for the selected Table 2 Plik [1] result; CamSpec is a separate comparison column. |

### sh0es-r22

- constraints.H0.err_plus: VALUE_NOT_IN_QUOTE
- constraints.H0.err_minus: VALUE_NOT_IN_QUOTE
- statistic: VALUE_NOT_IN_QUOTE
- datasets: QUOTE_NOT_FOUND
- cl: VALUE_NOT_IN_QUOTE
- ladder.anchors: VALUE_NOT_IN_QUOTE
- codes: null

| ok? | field | in yaml | agent | status | where | quote |
|---|---|---|---|---|---|---|
| [ ] | constraints.H0.value | 73.04 | 73.04 | OK | Table 5, Row 1 (Baseline) | `{\bf 1 } & {\bf Baseline } & {\bf 1.03 } & {\bf 3445 } & {\bf 73.04 1.01 }` Table 5 lists 73.04 with error 1.01. The abstract and conclusion cite 73.04 +/- 1.04 (with systematics). The YAML value matches the central value in both. |
| [ ] | constraints.H0.err_plus | 1.04 | 1.04 | VALUE_NOT_IN_QUOTE | Abstract / Conclusion | `Our baseline determination of H$_0$ is \hsbase\ (with systematics)` The macro \hsbase is defined as 73.04 +/- 1.04. Table 5 lists 1.01 (statistical only). YAML uses 1.04. |
| [ ] | constraints.H0.err_minus | 1.04 | 1.04 | VALUE_NOT_IN_QUOTE | Abstract / Conclusion | `Our baseline determination of H$_0$ is \hsbase\ (with systematics)` The macro \hsbase is defined as 73.04 +/- 1.04. Table 5 lists 1.01 (statistical only). YAML uses 1.04. |
| [ ] | statistic | best-fit-with-systematics | best-fit-with-systematics | VALUE_NOT_IN_QUOTE | Section 5.1 | `We find that the means and uncertainties agree very well with the analytical minimization of $\chi^2$.` The paper describes the result as the analytical minimization of chi-squared (best fit), verified by MCMC. The YAML label "best-fit-with-systematics" is consistent with the paper's description of the baseline result including systematic un… |
| [ ] | datasets | ['hst-cepheids', 'pantheon-plus-calibra… | ['hst-cepheids', 'pantheon-plus-calibra… | QUOTE_NOT_FOUND | Section 2 / Figure 2 Caption | `The SH0ES program... has been to collect Cepheid observations in 37 hosts of 42 SNe~Ia... The SN-SN covariance is characterized in the Pantheon+ analysis` The paper uses HST Cepheids in SN Ia hosts (calibrators) and the Pantheon+ sample for the Hubble flow. The YAML labels match these components. |
| [ ] | cl |  | 68.27 | VALUE_NOT_IN_QUOTE | Section 5.1 | `Contours are 1$\sigma$, 2$\sigma$, and 3$\sigma$ confidence regions.` The paper reports 1-sigma uncertainties. The YAML does not explicitly state CL, but standard convention for +/- 1 sigma is 68.27%. The paper does not explicitly state "68.27%" but uses 1-sigma notation. |
| [ ] | ladder.anchors | ['ngc4258-maser', 'lmc-deb', 'mw-gaia-p… | ['ngc4258-maser', 'lmc-deb', 'mw-gaia-p… | VALUE_NOT_IN_QUOTE | Section 1.1 / Section 2 | `calibrate them geometrically to Cepheids in the MW, the LMC, and NGC$\,$4258` The paper explicitly lists these three geometric anchors. MW parallaxes are from Gaia EDR3 (mentioned in Fig 20 caption and text). |
| [ ] | codes | {} |  | NULL_STATED | Section 5.1 | `we performed MCMC sampling... using a Markov Chain Monte Carlo (MCMC) approach` The paper mentions using MCMC but does not name specific software codes (e.g., emcee, CosmoMC) in the provided excerpts. YAML has empty codes object. |

### spt3g-d1

- statistic: VALUE_NOT_IN_QUOTE
- datasets: VALUE_NOT_IN_QUOTE
- neutrinos.sum_mnu: uncertain or missing location
- neutrinos.sum_mnu: QUOTE_NOT_FOUND
- codes.boltzmann: VALUE_NOT_IN_QUOTE
- external_priors: check agreement
- model: VALUE_NOT_IN_QUOTE
- to_verify.neutrinos: uncertain or missing location
- to_verify.neutrinos: BAD_FIELD
- to_verify.codes: check agreement
- to_verify.codes: BAD_FIELD
- to_verify.optical_depth_prior: check agreement
- to_verify.optical_depth_prior: BAD_FIELD

| ok? | field | in yaml | agent | status | where | quote |
|---|---|---|---|---|---|---|
| [ ] | constraints.H0.value | 66.66 | 66.66 | OK | abstract | `We report a Hubble constant of $H_0=66.66\pm0.60\,\kmsmpc$ from SPT-3G alone`  |
| [ ] | constraints.H0.err_plus | 0.6 | 0.6 | OK | abstract | `We report a Hubble constant of $H_0=66.66\pm0.60\,\kmsmpc$ from SPT-3G alone`  |
| [ ] | constraints.H0.err_minus | 0.6 | 0.6 | OK | abstract | `We report a Hubble constant of $H_0=66.66\pm0.60\,\kmsmpc$ from SPT-3G alone`  |
| [ ] | cl |  | 68 | OK | figure_caption_alens | `We report 68\% confidence intervals in the table below the figure.` Standard convention for CMB parameter tables; explicit 68% mention found in figure captions describing parameter tables. |
| [ ] | statistic | posterior-mean | posterior-mean | VALUE_NOT_IN_QUOTE | figure_caption_alens | `The black bar indicates the mean value of the posterior` Paper explicitly states results are posterior means. |
| [ ] | datasets | ['spt3g-d1-ttteee', 'spt3g-lensing'] | ['spt3g-d1-ttteee', 'spt3g-lensing'] | VALUE_NOT_IN_QUOTE | table_dataset | `{\sptlr} & \sptbp + \muse{} \PP{} \\` SPT-3G D1 T&E (sptbp) combined with SPT-3G lensing (muse PP) is defined as SPTLR. |
| [ ] | neutrinos.sum_mnu | fixed | 0.06 | QUOTE_NOT_FOUND | not_stated | `` not stated |
| [ ] | codes.sampler |  | cobaya | OK | sec_cosmo_data | `we explore parameter posteriors via a Markov Chain Monte Carlo (MCMC) approach using \cobaya{}`  |
| [ ] | codes.boltzmann |  | class, camb | VALUE_NOT_IN_QUOTE | sec_cosmo_data_footnote | `We used \class\ v3.2.3~\citep{blas11} and \camb\ v1.5.8~\citep{lewis11b}` YAML lists empty codes, paper specifies CLASS and CAMB. |
| [ ] | codes.likelihood |  | sptlite | OK | sec_cosmo_data | `Almost all of the SPT results in this section are run with the \sptlite{} likelihood` YAML lists empty codes, paper specifies sptlite. |
| [ ] | external_priors | [] | ['taureio'] **differs** | OK | sec_cosmo_data | `We impose a Gaussian prior on $\taureio \sim \mathcal{N}(0.051, 0.006)$ based on~\citep{planck20-57}` YAML lists empty external_priors, but paper uses a Planck-based tau prior. |
| [ ] | model | flat-LCDM | flat-LCDM | VALUE_NOT_IN_QUOTE | abstract | `we find parameters for the standard \lcdm\ model`  |
| [ ] | to_verify.neutrinos |  | fixed | BAD_FIELD | not_stated | `` not stated |
| [ ] | to_verify.codes |  | cobaya, class, camb, sptlite **differs** | BAD_FIELD | sec_cosmo_data | `using \cobaya{}... We used \class\ v3.2.3... and \camb\ v1.5.8... run with the \sptlite{} likelihood` YAML has empty codes object. |
| [ ] | to_verify.optical_depth_prior |  | N(0.051, 0.006) **differs** | BAD_FIELD | sec_cosmo_data | `We impose a Gaussian prior on $\taureio \sim \mathcal{N}(0.051, 0.006)$ based on~\citep{planck20-57}` YAML lists empty external_priors. |

### tdcosmo-2025

- cl: VALUE_NOT_IN_QUOTE
- codes.sampler: check agreement
- codes.likelihood: check agreement
- codes.boltzmann: null
- codes.lens_model: check agreement
- codes.kinematics: check agreement
- codes.kinematics: VALUE_NOT_IN_QUOTE

| ok? | field | in yaml | agent | status | where | quote |
|---|---|---|---|---|---|---|
| [ ] | statistic | posterior-median | medians | OK | Table \ref{tab:results_LCDM}, table footnote; Section 4.1 | `\tablefoot{Reported values are medians, with errors corresponding to the 16th and 84th percentiles.}` The uncertainty interval is defined on the posterior distribution; Section 4.1 explicitly calls these the median and percentiles of the posterior distributions. This supports the YAML posterior-median classification. |
| [ ] | datasets | ['tdcosmo-2025-lenses', 'pantheon-plus'] | ['TDCOSMO-2025', 'Pantheon+'] | OK | Table \ref{tab:results_LCDM}, $\Lambda$CDM1a row | `$\Lambda$CDM1a & TDCOSMO + Pantheon+ & TDCOSMO-2025 & $71.6^{+3.9}_{-3.3}$ & $0.332^{+0.018}_{-0.018}$ & $0.97^{+0.06}_{-0.05}$ \\` This H0 result belongs to the eight-lens TDCOSMO-2025 sample combined with Pantheon+, without SLACS or SL2S. |
| [ ] | cl |  | 68 | VALUE_NOT_IN_QUOTE | Table \ref{tab:results_LCDM}, table footnote | `\tablefoot{Reported values are medians, with errors corresponding to the 16th and 84th percentiles.}` The central interval percentage is 84-16 = 68 percent, directly from the explicitly stated posterior quantiles, not from an assumed Gaussian confidence-level convention. |
| [ ] | constraints.H0.value | 71.6 | 71.6 | OK | Table \ref{tab:results_LCDM}, $\Lambda$CDM1a row; H0 in km s$^{-1}$ Mpc$^{-1}$ | `$\Lambda$CDM1a & TDCOSMO + Pantheon+ & TDCOSMO-2025 & $71.6^{+3.9}_{-3.3}$ & $0.332^{+0.018}_{-0.018}$ & $0.97^{+0.06}_{-0.05}$ \\` The abstract, Section 4.2.1, and conclusions use the same published value through \hnotflcdmonea, defined as 71.6^{+3.9}_{-3.3}, so there is no table-versus-abstract discrepancy. The separate 72.1 and 74.3 results elsewhere in the paper be… |
| [ ] | constraints.H0.err_plus | 3.9 | 3.9 | OK | Table \ref{tab:results_LCDM}, $\Lambda$CDM1a row; positive magnitude in km s$^{-1}$ Mpc$^{-1}$ | `$\Lambda$CDM1a & TDCOSMO + Pantheon+ & TDCOSMO-2025 & $71.6^{+3.9}_{-3.3}$ & $0.332^{+0.018}_{-0.018}$ & $0.97^{+0.06}_{-0.05}$ \\` Published table precision retained; the error is the 84th-percentile posterior uncertainty. |
| [ ] | constraints.H0.err_minus | 3.3 | 3.3 | OK | Table \ref{tab:results_LCDM}, $\Lambda$CDM1a row; positive magnitude in km s$^{-1}$ Mpc$^{-1}$ | `$\Lambda$CDM1a & TDCOSMO + Pantheon+ & TDCOSMO-2025 & $71.6^{+3.9}_{-3.3}$ & $0.332^{+0.018}_{-0.018}$ & $0.97^{+0.06}_{-0.05}$ \\` Published table precision retained; the error is the 16th-percentile posterior uncertainty. |
| [ ] | model | flat-LCDM | Flat \lcdm | OK | Table \ref{tab:cosmo_model_LCDM}, $\Lambda$CDM1a model block; Table \ref{tab:results_LCDM} caption | `Cosmological parameters in flat \lcdm.` The model-block table identifies $\Lambda$CDM1a as Flat \lcdm with TDCOSMO + Pantheon+ and no external lenses. |
| [ ] | external_priors.Omega_m.mean |  | 0.334 | OK | Section 4.2.1 Pantheon+ methods; native dimensionless $\Omega_{\mathrm{m}}$ scale, unscaled | `Pantheon+ effectively provided a prior on $\Omega_{\mathrm{m}}$ (i.e., $\Omega_{\mathrm{m}} = 0.334 \pm 0.018$), while the absolute SNe Ia distances were anchored to our sample of time-delay lenses.` Supports the YAML external-dataset prior from Pantheon+. The numerical mean is not separately recorded in the YAML entry. |
| [ ] | external_priors.Omega_m.sigma |  | 0.018 | OK | Section 4.2.1 Pantheon+ methods; native dimensionless $\Omega_{\mathrm{m}}$ scale, unscaled | `Pantheon+ effectively provided a prior on $\Omega_{\mathrm{m}}$ (i.e., $\Omega_{\mathrm{m}} = 0.334 \pm 0.018$), while the absolute SNe Ia distances were anchored to our sample of time-delay lenses.` Positive sigma magnitude on the same dimensionless parameter scale as the mean; the numerical sigma is not separately recorded in the YAML entry. |
| [ ] | codes.sampler |  | emcee **differs** | OK | Acknowledgements, Software | `\textsc{emcee}, a \textsc{python} implementation of an affine invariant MCMC ensemble sampler \citep{Foreman2013}` The paper explicitly names emcee as the MCMC ensemble sampler; the YAML codes mapping is empty, so this is an omission rather than a conflicting code name. |
| [ ] | codes.likelihood |  | hierArc version 1.2.0 **differs** | OK | Acknowledgements, Software | `\textsc{hierArc} version 1.2.0, a package to hierarchically sample cosmological and lens population parameters \citep{TDCOSMOIV}` The paper names hierArc 1.2.0 as the package for hierarchical sampling of cosmological and lens-population parameters. The YAML codes mapping is empty. |
| [ ] | codes.boltzmann |  |  | NULL_STATED | Methods and Acknowledgements, Software; full-text code search | `\textsc{hierArc} version 1.2.0, a package to hierarchically sample cosmological and lens population parameters \citep{TDCOSMOIV}` not stated |
| [ ] | codes.lens_model |  | lenstronomy version 1.13.1 **differs** | OK | Acknowledgements, Software | `\textsc{lenstronomy} version 1.13.1 \citep{Birrer2018, Birrer2021lenstronomy}` The paper states the lenstronomy version; the YAML codes mapping is empty. |
| [ ] | codes.kinematics |  | squirrel pipeline using pPXF **differs** | VALUE_NOT_IN_QUOTE | Acknowledgements, Software | `\textsc{squirrel} pipeline \citep{Shajib25b} to streamline kinematic measurements using \textsc{pPXF} \citep{Cappellari04}` The paper states the kinematics software; the YAML codes mapping is empty. |

