# GPR18 human PCA sensitivity — computational rerun

2026-12-08. GSE249315 user-library raw-count matrix, 398 columns, 69 parsed donor prefixes. Log2(CPM+1), additive prefix/region/stimulus fixed effects, QC covariates standardized log2 library size and detected-gene count. PCA on standardized QC-residualized expression from 16,826 unique stable-ID transcripts positive in at least 359 samples, excluding GPR18, NLRC5 and AARS1. Full SVD. CR1 prefix-cluster slope tests with t reference df=68; BH jointly across eight tests.

| Model | NLRC5 r | NLRC5 q | AARS1 r | AARS1 q |
|---|---:|---:|---:|---:|
| Baseline | 0.345391 | 0.000021 | -0.094116 | 0.424674 |
| QC | 0.071445 | 0.424674 | -0.118573 | 0.131943 |
| QC + PC5 | -0.016434 | 0.852958 | -0.190822 | 0.131943 |
| QC + PC10 | -0.012121 | 0.852958 | -0.153906 | 0.131943 |

Baseline/QC correlations agree with archived report at displayed precision; PCA correlations differ slightly from archived values (NLRC5 -0.018130 and -0.014278; AARS1 -0.191643 and -0.151764). Exact PCA reproduction is not established; implementation or preprocessing differences need reconciliation. The qualitative sensitivity conclusion is unchanged. Only baseline NLRC5 passes BH. Donor identities remain unresolved (69 prefixes versus 67 reported donors). PCs and QC can remove biology as well as technical variation; no causal inference, no independent replication, no Zenodo deposit. The rerun script and eight-row CSV are provided as conversation artifacts, not included in this commit.
