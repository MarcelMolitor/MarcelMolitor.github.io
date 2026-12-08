# GPR18 external cohort reproduction — baseline and QC models

2026-12-08. Recomputed from user-library GEO count files GSE90046_RAW.tar and GSE249315_Raw_Counts (1).txt.gz. This is computational reproduction of previously explored external datasets, not a new confirmatory replication.

Mouse: 21 libraries, six C/EBPbeta genotype-by-treatment cells; log2(CPM+1), residualize against cell indicators. Human: 58,929 rows, 398 columns, 69 parsed donor prefixes; additive donor-prefix, region and stimulus fixed effects. QC adds standardized log10 library size and detected-gene count; human slope p-values use CR1 prefix-cluster sandwich t reference with 68 df. BH within each two-target model and jointly across four tests per dataset. This smaller family is not the previous 12-test mouse or eight-test human sensitivity family. No PCA models reproduced here.

| Dataset | Model | Target | r | p | BH pair |
|---|---|---|---:|---:|---:|
| GSE90046 | baseline | NLRC5 | 0.521752 | 0.038181 | 0.076362 |
| GSE90046 | QC | NLRC5 | 0.753475 | 0.001860 | 0.003720 |
| GSE90046 | baseline | AARS1 | -0.335116 | 0.204509 | 0.204509 |
| GSE90046 | QC | AARS1 | -0.419170 | 0.135729 | 0.135729 |
| GSE249315 | baseline | NLRC5 | 0.345391 | approx 0.000003 | approx 0.000005 |
| GSE249315 | QC | NLRC5 | 0.071445 | 0.267656 | 0.267656 |
| GSE249315 | baseline | AARS1 | -0.094116 | 0.318505 | 0.318505 |
| GSE249315 | QC | AARS1 | -0.118573 | 0.054221 | 0.108442 |

The recalculated correlations agree with archived baseline/QC reports to their displayed precision. Human donor prefixes (69) remain unreconciled with reported 67 donors. Mouse sample suffix pairing remains unverified. QC covariates may capture biological variation as well as technical effects. Neither experiment perturbs GPR18 itself. No robust cross-species confirmation, no causal or clinical claim. Next: verify original donor metadata and preregister an independent validation design. No Zenodo deposit.
