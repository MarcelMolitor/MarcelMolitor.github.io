# Human GPR18–NLRC5 quality and global expression sensitivity

2026-12-06. Recomputed from user-supplied GSE249315 raw counts, 398 samples and 69 parsed donor prefixes. Log2(CPM+1), additive donor-prefix, region and stimulus fixed effects. Additional standardized log2 library size and detected-gene count; sample PCs derived from standardized QC-residualized expression of 16,826 unique stable-ID transcripts positive in at least 359 samples, excluding GPR18, NLRC5 and AARS1. Pearson residual correlations, CR1 cluster sandwich slope tests with t reference df=68, BH jointly across eight tests.

| Model | Rank | NLRC5 r | NLRC5 p | NLRC5 q | AARS1 r | AARS1 p | AARS1 q |
|---|---:|---:|---:|---:|---:|---:|---:|
| Baseline |80|.345391|.000003|.000021|-.094116|.318505|.424674|
| QC |82|.071445|.267656|.424674|-.118573|.054221|.141320|
| QC + PC5 |87|-.018130|.778494|.830424|-.191643|.051519|.141320|
| QC + PC10 |92|-.014278|.830424|.830424|-.151764|.070660|.141320|

Only the unadjusted-for-QC NLRC5 association passes BH in this family. The human association is not robust to library complexity/depth adjustment. PCs may remove biological as well as technical variation; these post-selected sensitivity models do not identify causal confounding. Donor identities remain unresolved. The earlier human pilot should not be described as robust cross-species validation. No new mouse analysis or independent replication performed. Source https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE249315.
