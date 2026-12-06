# GSE249315 metadata sensitivity — 2026-12-06

Recomputed from user-supplied raw counts. GEO reports 398 samples and 67 donors; count headers contain 69 prefixes and seven region labels. NA and GFS account for three samples each. Excluding these labels and then the nonstandard prefix 18-0198 (one sample) leaves 391 samples and 67 prefixes. Numerical agreement is not identity reconciliation; no labels merged or corrected. Log2(CPM+1) calculated using original library totals. Additive prefix, region and stimulus fixed effects; Pearson residual correlation and prefix-cluster robust OLS t inference; BH within each two-target model.

| Model | n | prefixes | NLRC5 r | AARS1 r | NLRC5 q (rounded) | AARS1 q |
|---|---:|---:|---:|---:|---:|---:|
| All |398|69|.345391|-.094116|.000005|.319264|
| Five region codes |392|68|.350984|-.094298|.000004|.323028|
| Five regions excluding singleton prefixes |385|61|.350984|-.094298|.000004|.319521|
| Five regions with standard prefix pattern |391|67|.350984|-.094298|.000004|.322521|

NLRC5 remains positive and passes the restricted threshold in all four sensitivity models; AARS1 does not. Post hoc exclusions, no correction across models, donor identity remains unresolved, no independent replication or causal inference. Source: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE249315.
