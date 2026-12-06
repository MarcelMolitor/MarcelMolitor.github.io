# Human GPR18–NLRC5 donor-region matched sensitivity — 2026-12-06

Recomputed from user-supplied GSE249315 raw counts. Adapted molitor_human_matched.py to retain only donor-prefix/region combinations with both LPS and IFNy. 69 combinations, 42 donor prefixes, 138 samples, 69 per condition, no duplicated donor-region-stimulus cells. log2(CPM+1), within-condition donor demeaning and region residualization. Joint donor-prefix bootstrap, refitting region coefficients, 5000 finite draws, seed 20261206.

| Contrast | Estimate | 95% percentile interval |
|---|---:|---|
| LPS | .588692 | [.288210,.783426] |
| IFNy | .145546 | [-.292939,.598074] |
| LPS minus IFNy | .443147 | [.009655,.928037] |

The interval barely excludes zero; smaller difference than donor-only matching (.563188). Post-selected within-dataset sensitivity, no correction across stimulus contrasts, no independent replication, no causal or CB2-specific inference. Donor-prefix discrepancy (69 versus 67 reported donors in full dataset) remains unresolved. Source: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE249315.
