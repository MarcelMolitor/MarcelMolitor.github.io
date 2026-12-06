# IL18BP–interferon coexpression audit — 2026-12-06

Exploratory secondary analysis of GSE173337, 27 samples, eight genotype/stimulus cells. Pearson correlations between Il18bp and ten selected transcripts were calculated before and after within-cell centering in the batch-corrected and log2(normalized count + 1) matrices. Nominal t tests use 18 residual degrees of freedom; BH correction across all 20 tests. Leave-one-sample-out residuals were recalculated for each exclusion.

| Target | Corrected r | Corrected q | Log2 r | Log2 q |
|---|---:|---:|---:|---:|
| Stat1 | -0.1621 | 0.7067 | 0.3663 | 0.2806 |
| Stat2 | 0.1778 | 0.7067 | 0.6396 | 0.0294 |
| Irf1 | 0.0820 | 0.8311 | 0.4042 | 0.2563 |
| Irf7 | 0.6294 | 0.0294 | 0.5328 | 0.0779 |
| Irf9 | 0.0127 | 0.9575 | -0.0528 | 0.8685 |
| Isg15 | 0.2534 | 0.5769 | 0.4130 | 0.2563 |
| Usp18 | -0.2016 | 0.7067 | -0.1038 | 0.8292 |
| Ifit1 | 0.0767 | 0.8311 | 0.1104 | 0.8292 |
| Il18 | 0.3894 | 0.2563 | 0.1749 | 0.7067 |
| Nlrp3 | -0.2496 | 0.5769 | -0.5395 | 0.0779 |

Irf7 leave-one-out ranges: 0.5693–0.7415 corrected, 0.4059–0.6402 log2. Stat1 raw correlations 0.9673 and 0.9703 attenuate after group adjustment. No target passes BH q<0.05 in both representations. Both matrices originate from the same experiment. Panel selected exploratorily, independent samples and homoscedastic residuals assumed for nominal t tests; no causal or functional inference.

Source: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE173337

Deutsch: IRF7 zeigt eine richtungsstabile positive gruppenbereinigte Koexpression mit IL18BP, aber keine übereinstimmende FDR-Signifikanz. Die starke unbereinigte STAT1-Korrelation schwächt sich nach Gruppenkorrektur ab. Unabhängige Validierung fehlt.
