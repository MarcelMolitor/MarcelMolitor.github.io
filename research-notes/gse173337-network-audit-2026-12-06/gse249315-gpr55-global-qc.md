# Human GPR55 genome-wide quality sensitivity — 2026-12-06

Recomputed from user-supplied GSE249315 raw counts. 398 samples, 69 parsed donor prefixes, 45,829 eligible targets (unique stable Ensembl IDs, positive counts in at least 80 samples, exclude GPR55). log2(CPM+1). Baseline additive donor-prefix, region, stimulus fixed effects; additional covariates standardized log2 library total and detected-gene count. Derive sample principal components from standardized QC-residualized expression of 16,829 eligible non-anchor transcripts detected in at least 359 samples. Compare models including first 5 or 10 PCs. Pearson residual correlations and CR1 donor-prefix cluster sandwich slope tests with t reference df=68; BH separately across 45,829 targets per model.

| Model | Rank | Positive r | Median r | q<.05 | ATP6V0C r | ATP6V0C q |
|---|---:|---:|---:|---:|---:|---:|
| Baseline |80|41383|.438595|40426|.173073|.052014|
| QC |82|38967|.127657|12653|-.035081|.650320|
| QC + PC5 |87|26659|.018010|36|.043382|.910930|
| QC + PC10 |92|25578|.012623|0|-.016471|.983884|

Global association structure is highly sensitive to additional adjustment. PCs can capture genuine biology as well as technical variation; included targets may contribute to PC estimation, so this is not an independent covariate or definitive confounder correction. No claim that all baseline associations are artifacts or that GPR55 lacks biological associations. Donor-prefix discrepancy remains unresolved. Models selected after inspecting baseline results, not independent confirmations; no cross-model multiplicity correction. ATP6V0C is not robust. Source: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE249315.
