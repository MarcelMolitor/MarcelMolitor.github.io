# TREX1–IRF7 and IFI204–IRF7 genotype sensitivity audit

2026-12-06. Exploratory GSE173337 reanalysis of original batch-corrected and log2(normalized count+1) matrices. Center expression within genotype/stimulus cells, calculate Pearson r separately for WT and KO. Full sample n=27; balanced sensitivity n=24 excludes WT control IDs 2186,2187,2188. Approximate Fisher z comparison uses residual dimensions n_genotype−4 and standard error sqrt(sum(1/(dimension−3))). BH across eight exploratory tests. This approximation assumes independent homoscedastic Gaussian residual coordinates; not an exact randomization test. Leave-one-out centering recalculated for each exclusion.

| Matrix | Subset | Target vs Irf7 | WT r | KO r | WT−KO | Approx p | Approx q |
|---|---|---|---:|---:|---:|---:|---:|
| corrected | all | Trex1 | .60922 | .93391 | -.32469 | .08546 | .22079 |
| corrected | all | Ifi204 | .33767 | .83276 | -.49509 | .13799 | .22079 |
| corrected | balanced | Trex1 | .60944 | .93391 | -.32447 | .12121 | .22079 |
| corrected | balanced | Ifi204 | .14583 | .83276 | -.68693 | .09681 | .22079 |
| lognorm | all | Trex1 | .66424 | .63303 | .03121 | .92466 | .92466 |
| lognorm | all | Ifi204 | .81450 | -.35969 | 1.17418 | .00780 | .06240 |
| lognorm | balanced | Trex1 | .55043 | .63303 | -.08260 | .84029 | .92466 |
| lognorm | balanced | Ifi204 | -.07595 | -.35969 | .28374 | .63477 | .84636 |

No comparison passes q<.05. Ifi204 differences reverse direction between preprocessing methods and the lognorm effect attenuates in the balanced subset. Both matrices originate from the same experiment. Post-selected targets, small groups, approximate inference and no independent replication. This does not establish CB2-mediated regulation, nor does it demonstrate absence of a genotype effect.

Source: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE173337

Deutsch: Kein Genotypvergleich besteht die explorative Mehrfachtestkorrektur. IFI204 zeigt starke Aufbereitungs- und Stichprobenabhängigkeit.