# GPR18–NLRC5 genotype sensitivity audit — 2026-12-06

New local computation from original GSE173337 matrices and sample manifest. Within-cell centering, population-SD standardization, 77-gene IFN module excluding Nlrc5, Gpr18 and Gpr65. Pearson correlations separately by genotype, with or without within-genotype least-squares adjustment for module and Gpr65. Full n=27 and balanced n=24 excluding WT controls 2186–2188. Approximate Fisher z comparison with residual dimension n_genotype−4−covariate rank; BH over eight tests.

| Matrix | Subset | Adjustment | WT r | KO r | Delta | p | q |
|---|---|---|---:|---:|---:|---:|---:|
| corrected | all | groups | .905166 | .550533 | .354634 | .122274 | .326065 |
| corrected | all | IFN/GPR65 | .804688 | .250615 | .554073 | .226222 | .361955 |
| corrected | balanced | groups | .833368 | .550533 | .282835 | .359181 | .478908 |
| corrected | balanced | IFN/GPR65 | .373037 | .253701 | .119337 | .871007 | .871007 |
| lognorm | all | groups | .930508 | .334152 | .596356 | .021106 | .168850 |
| lognorm | all | IFN/GPR65 | .825032 | .294376 | .530656 | .219077 | .361955 |
| lognorm | balanced | groups | .903945 | .334152 | .569793 | .070016 | .280064 |
| lognorm | balanced | IFN/GPR65 | .674312 | .287549 | .386763 | .522046 | .596624 |

All eight differences positive; none passes q<.05. Adjustment and sample selection materially affect effect estimates. Approximate inference assumes independent homoscedastic Gaussian residual coordinates; small groups, uncertain biological independence, potential strain confounding, post-selection and reused experiment limit interpretation. These variants are dependent, not eight independent confirmations. No causal inference or external replication.

Source: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE173337

Deutsch: In acht abhängigen Varianten stärkere GPR18–NLRC5-Korrelation im Wildtyp, aber kein Genotypvergleich besteht die Mehrfachtestkorrektur.
