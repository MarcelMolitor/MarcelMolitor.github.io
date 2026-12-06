# Human GPR18–NLRC5 stimulus contrast — 2026-12-06

New computation from user-supplied GSE249315 raw counts. Unique Ensembl matches GPR18 ENSG00000125245 and NLRC5 ENSG00000140853; log2(CPM+1). Restrict to 126 LPS and 79 IFNy samples, 65 distinct donor prefixes, 42 shared across both conditions. Within each condition demean expression and region indicators by donor prefix, regress demeaned expression on demeaned region indicators, correlate residuals. Jointly resample 65 donor prefixes with replacement across conditions; recompute region fit and correlations, equivalent to refitting donor fixed effects for resampled clusters. 5000 draws, seed 20261206, all finite; percentile intervals.

| Contrast | Estimate | 95% percentile interval |
|---|---:|---|
| LPS | .532958 | [.351656,.675956] |
| IFNy | .019329 | [-.397830,.428476] |
| LPS minus IFNy | .513629 | [.095083,.961723] |

Exploratory selected contrast after inspecting strata in same dataset. No multiplicity adjustment across possible contrasts; no confirmatory p-value. Donor prefixes unresolved (69 in full file versus 67 reported donors). Different condition compositions, potential missingness and heterogeneity remain limitations. Correlation difference does not establish a causal stimulus effect or CB2 dependence. Independent confirmation needed. Source https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE249315.
