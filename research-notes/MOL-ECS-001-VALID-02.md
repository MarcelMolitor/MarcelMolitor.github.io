# MOL-ECS-001-VALID-02 — Quantitative anchors and observation-model mismatch
2026-12-01 · AI-assisted targeted primary-literature comparison; not a fitted model or peer reviewed.

Source: [Insights into cannabinoid receptor 2 (CB2) anterograde trafficking and pharmacological chaperoning](https://doi.org/10.1007/s00018-025-05961-w) (2025), Results, Fig. 2 and Fig. 1F/G, publisher full text accessed 2026-12-01. Stable recombinant human WT CB2 in HEK cells. Fig. 2: three independent experiments, mean ± SEM, six-hour time course. Method A tracks initially surface-labelled cohort remaining at surface; Method B measures net surface abundance at each endpoint. Do not equate these observables.

Reported approximate anchors (text, not digitized raw data): Method A after 1 micromolar CP 55,940 at 0.5 h: ~70% internalized (~30% remaining), then approximately stable; vehicle at 6 h: ~45% internalized. Method B initially decreases relative to vehicle, later unchanged or increased. Surface delivery difference detectable after at least 1 h lag. Approximately 50–70% of overall receptor expression intracellular in this system (Fig. 1F/G). No replicate-level data or numerical SEM extracted.

## Conditional numerical comparison
MODEL-01 predicts R(.5)= 0.908261 or 0.681587 for illustrative states A/B, respectively. If R were interpreted as Method A, deviations from approximate .30 anchor would be 0.608261 and 0.381587. This is a scale comparison, not residual-based fitting: MODEL-01 R is not a validated observation model for Method A. Baseline normalization differs from total receptor fraction. MODEL-01 predicts constant R=1 in vehicle with R0=1 and u=0, whereas labelled cohort shows constitutive internalization; this flags a missing basal trafficking mechanism rather than a quantitative rejection of net surface model.

## Proposed revision
Distinguish initially labelled surface cohort L_s and its internal fraction L_i from unlabelled surface U_s and intracellular reserve U_i. Method A proportional to L_s, Method B proportional to L_s+U_s, with assay-specific normalization; allow basal trafficking and delayed ligand-dependent delivery. Under conserved total pool, surface abundance can recover despite persistent loss of initially labelled surface receptors. Need assay-specific calibration and figure values, ideally author-supplied replicate-level data, before fitting. No fitted kinetic rates, confidence intervals, central state-duration validation or clinical inference. Existing single-pool parameters remain illustrative.

Deutsch: Quantitative Textanker aus einer Primärstudie, keine Rohdatenanpassung. Markierte Ausgangsrezeptoren und Netto-Oberflächenexpression müssen getrennt modelliert werden.
