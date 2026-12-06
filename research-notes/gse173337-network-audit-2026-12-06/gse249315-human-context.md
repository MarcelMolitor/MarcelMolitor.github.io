# Human GPR18–NLRC5 context stratification — 2026-12-06

Computed from user-supplied GSE249315 raw counts, 398 samples. Unique Ensembl matches GPR18 ENSG00000125245 and NLRC5 ENSG00000140853; log2(CPM+1). Split sample names from the right into donor prefix, region and stimulus. Within each stimulus residualize both transcripts against donor-prefix and region fixed effects; within each region residualize against donor-prefix and stimulus fixed effects. Pearson correlation of residuals. Require residual dimension n−rank(X) >=5 and nonzero residual SD. No inferential tests or formal between-stratum comparisons.

| Axis | Label | n | Prefixes | Residual dimension | r |
|---|---|---:|---:|---:|---:|
| Stimulus | ATP | 4 | 4 | 0 | NA |
| Stimulus | DEX | 9 | 9 | 0 | NA |
| Stimulus | IFNy | 79 | 44 | 30 | .019329 |
| Stimulus | IL4 | 7 | 7 | 0 | NA |
| Stimulus | LPS | 126 | 63 | 58 | .532958 |
| Stimulus | R848 | 41 | 30 | 10 | .523708 |
| Stimulus | unstim | 132 | 61 | 66 | .431139 |
| Region | CC | 38 | 15 | 21 | -.160540 |
| Region | GFM | 130 | 45 | 79 | .545280 |
| Region | GFS | 3 | 1 | 0 | NA |
| Region | GTS | 65 | 34 | 29 | .432793 |
| Region | NA | 3 | 1 | 0 | NA |
| Region | SVZ | 107 | 33 | 70 | .396033 |
| Region | THA | 52 | 24 | 26 | .378457 |

Descriptive exploratory follow-up of selected pair. Donor prefixes (69) not reconciled with reported 67 donors. Region codes not independently decoded. R848 residual dimension is only 10. Strata differ in composition, precision and identifiable residual variation. No significant interaction or causal conclusion established; no IFN module adjustment in this analysis. Source: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE249315.
