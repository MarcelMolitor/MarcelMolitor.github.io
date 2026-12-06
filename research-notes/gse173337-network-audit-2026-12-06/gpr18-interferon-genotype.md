# GPR18–interferon genotype and GPR65 adjustment audit — 2026-12-06

New local computation from GSE173337 original matrices, sample manifest and previously used GO:0034340 membership file. Center within genotype/stimulus cells; standardize module gene residuals and average. Recompute module in balanced subset excluding WT control IDs 2186–2188. For partial correlations residualize Gpr18 and module score against centered Gpr65, separately within genotype or pooled as specified. Approximate Fisher z comparisons use residual dimensions n_genotype−4−number of covariates; pooled partial t tests use 17 df. BH across ten tests.

| Matrix | Subset | Gpr65 adjustment | WT r | KO r | Difference | p | q |
|---|---|---|---:|---:|---:|---:|---:|
| corrected | all | no | .682389 | .555234 | .127156 | .715670 | .795189 |
| corrected | all | yes | .728104 | .388436 | .339668 | .411523 | .514404 |
| corrected | balanced | no | .608042 | .540267 | .067775 | .872776 | .872776 |
| corrected | balanced | yes | .796423 | .400022 | .396401 | .346929 | .514404 |
| lognorm | all | no | .728182 | .198121 | .530061 | .204048 | .454204 |
| lognorm | all | yes | .734048 | .178452 | .555596 | .227102 | .454204 |
| lognorm | balanced | no | .636941 | .198193 | .438748 | .382641 | .514404 |
| lognorm | balanced | yes | .836545 | .199141 | .637404 | .154122 | .454204 |

Pooled partial correlations (all 27 samples): corrected r=.632161, p=.003685, q=.018423; lognorm r=.636223, p=.003407, q=.018423. No genotype comparison passes q<.05. Both pooled partial tests meet the threshold within this selected test family. Same experiment, post-selection, approximate Gaussian residual inference, small groups, uncertain biological independence and potential strain confounding. No causal inference or independent replication. Prior gene membership not freshly audited. Source: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE173337.

Deutsch: GPR18–Interferon-Koexpression bleibt nach GPR65-Kontrolle positiv; eine Genotypabhängigkeit ist nicht bestätigt.
