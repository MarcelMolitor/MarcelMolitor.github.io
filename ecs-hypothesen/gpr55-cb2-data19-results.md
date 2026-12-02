# DATA-19 — Nested-cohort sensitivity results

Computed 2026-12-02 from the uploaded MacroMap raw count matrix (58,243 gene rows, 4,698 library columns), archive DOI 10.5281/zenodo.11563707. One-pass equivalent implementation of the DATA-19 estimator, CPM, working dispersion 0.1, median background adjustment, seed 20261215, 3,000 joint key bootstrap draws per cohort.

| Inferred keys | Background genes | Contrast | Nominal 95% interval |
|---:|---:|---:|---|
| 138 | 18,971 | 0.479986 | [0.186760, 0.755490] |
| 164 | 19,025 | 0.450000 | [0.201904, 0.687974] |

All draws finite. DATA-18 reproduction gate passed. Expanded point estimate approximately 6.25% lower. Both nominal intervals exclude zero. The 138-key cohort is nested within the 164-key cohort. Background selection changes between cohorts. This is post-selection same-dataset sensitivity, not independent validation or a formal test of the difference between estimates. Donor and batch metadata remain unverified; bootstrap intervals may not represent donor-level uncertainty. The outcome is a contrast of temporal changes in partial rank correlations, not receptor activity or GPR55–CB2 interaction evidence. No causal, clinical or priority claim.

[Machine-readable results](macromap_data19_results.json) · [Analysis protocol](gpr55-cb2-data19-protocol.md) · [Source estimator](macromap_data19.py).
