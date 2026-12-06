# Human GPR18–NLRC5 shared donor-prefix stimulus contrast — 2026-12-06

Recomputed from user-supplied GSE249315 raw counts by adapting molitor_human_interaction.py to restrict the sampling universe to the 42 prefixes shared between LPS and IFNy. 95 LPS and 77 IFNy samples. Within-condition donor demeaning and region residualization, log2(CPM+1), joint donor-prefix bootstrap with refitting, seed 20261206, 5000 finite draws.

| Contrast | Estimate | 95% percentile interval |
|---|---:|---|
| LPS | .582517 | [.405400,.730810] |
| IFNy | .019329 | [-.373247,.447762] |
| LPS minus IFNy | .563188 | [.118090,1.003975] |

The positive contrast persists after restricting to common prefixes. This is a post-selected within-dataset sensitivity analysis, not independent replication. Shared prefixes do not ensure matching regions or sample counts. The 69 versus 67 donor discrepancy remains unresolved. No multiplicity correction across stimulus comparisons, causal or CB2-specific conclusion. Source: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE249315.
