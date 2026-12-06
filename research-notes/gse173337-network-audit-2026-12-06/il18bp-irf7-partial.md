# IL18BP–IRF7 partial correlation sensitivity — 2026-12-06

Exploratory reanalysis of GSE173337, 27 samples, eight genotype/stimulus cells. Within-cell centered expression; both Il18bp and Irf7 residualized against selected within-cell centered covariates by least squares. Pearson correlation, nominal t tests with df=n−8−rank(covariates)−1; BH across ten variants; 270 leave-one-out recalculations. Both matrices represent one experiment.

| Covariates beyond group | Corrected r | Corrected q | Log2 r | Log2 q |
|---|---:|---:|---:|---:|
| None | 0.6294 | 0.0098 | 0.5328 | 0.0311 |
| Stat1 | 0.6762 | 0.0074 | 0.4369 | 0.0768 |
| Stat2 | 0.6804 | 0.0074 | 0.2630 | 0.2766 |
| Stat1+Stat2 | 0.6053 | 0.0194 | 0.2908 | 0.2685 |
| Stat1+Stat2+Irf9+Isg15 | 0.5284 | 0.0505 | 0.5679 | 0.0362 |

Log2 leave-one-out minimum after Stat2 adjustment is −0.0882; after Stat1+Stat2 adjustment −0.0936. No robust independent association across all adjustment models. The selected pair and covariates are exploratory; the restricted BH family differs from the preceding 20-test screen and cannot establish confirmation. Statistical adjustment is not evidence of mediation or causal regulation. Independent replication and functional measurements pending.

Deutsch: Die positive IL18BP–IRF7-Korrelation hängt von Kovariatenauswahl und Datenaufbereitung ab. Keine direkte Regulation nachgewiesen.
