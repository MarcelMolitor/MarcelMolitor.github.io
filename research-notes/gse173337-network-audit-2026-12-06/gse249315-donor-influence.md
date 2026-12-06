# Human GPR18–NLRC5 donor influence audit — 2026-12-06

Recomputed from original GSE249315 counts using the prior donor-region matched model: 138 samples, 69 donor-region pairs, 42 donor prefixes. Log2(CPM+1), within-condition donor demeaning and region residualization. Exclude each donor prefix jointly from both conditions and refit region coefficients, 84 correlations.

| Statistic | Full | Minimum after exclusion | Maximum after exclusion |
|---|---:|---:|---:|
| LPS r | .588692 | .539295 | .640781 |
| IFNy r | .145546 | -.075981 | .239829 |
| LPS minus IFNy | .443147 | .347927 | .626136 |

All 42 differences positive; mean .442767. Single-region donor prefixes contribute zero within-donor residual variation, so some exclusions leave estimates unchanged. This is a descriptive influence analysis, not new inference or independent validation. Post-selected contrast, unresolved donor-prefix discrepancy (69 vs 67 in full study), no multiplicity correction across contrasts, no causal or CB2-specific inference. Source https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE249315.
