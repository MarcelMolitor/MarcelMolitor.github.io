# GPR18–NLRC5 matched LPS versus IFN-gamma QC sensitivity

2026-12-08. Recomputed from GSE249315 stored raw-count matrix. Select donor-prefix/region pairs containing exactly one LPS and one IFNy sample: 138 samples, 69 pairs, 42 donor prefixes. Donor identity is not independently reconciled. Log2(CPM+1) uses original full-library denominators. Within each stimulus separately residualize GPR18 and NLRC5 against intercept, donor-prefix and region fixed effects; QC model adds standardized log2 library size and detected-gene count. Compute Pearson correlation of residuals.

| Model | LPS r | IFNy r | Difference | Design ranks |
|---|---:|---:|---:|---|
| Baseline | 0.5886921745770529 | 0.1455455251254164 | 0.4431466494516365 | 47,47 |
| QC | 0.355851940188077 | 0.22378954556945707 | 0.1320623946186199 | 49,49 |

The baseline reproduces the archived matched donor-region comparison at displayed precision. Difference attenuates about 70.2% with QC. This is descriptive: no uncertainty intervals, interaction test or bootstrap performed. QC may remove biological as well as technical variation; the post-selected contrast and small residual degrees of freedom constrain interpretation. No claim of stimulus-specific mechanism or biological replication. Next: donor-prefix clustered paired bootstrap refitting nuisance models, checking rank and failures, then independent validation. No Zenodo deposit.
