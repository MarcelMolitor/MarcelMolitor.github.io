# GPR18–NLRC5 partial correlation sensitivity audit — 2026-12-06

New local computation from original GSE173337 matrices and sample manifest. Within eight genotype/stimulus cells, center expression and standardize by population SD. Construct a mean interferon score from 77 previously selected GO:0034340 genes, excluding Nlrc5. Residualize Gpr18 and Nlrc5 against the score and/or Gpr65 via least squares. Pearson correlation, approximate two-sided t tests with df=n−8−rank(covariates)−1; BH across eight tests. Recompute all preprocessing and adjustment after every single-sample exclusion (216 recalculations).

| Matrix | Adjustment beyond cells | r | p | BH q | LOO min | LOO max |
|---|---|---:|---:|---:|---:|---:|
| corrected | none | .806854 | .000017 | .000069 | .713555 | .864351 |
| corrected | IFN without Nlrc5 | .701173 | .000824 | .001098 | .598828 | .784201 |
| corrected | Gpr65 | .744767 | .000254 | .000407 | .580464 | .819852 |
| corrected | IFN and Gpr65 | .614554 | .006652 | .006652 | .415267 | .720673 |
| lognorm | none | .851831 | .000002 | .000015 | .792095 | .891192 |
| lognorm | IFN without Nlrc5 | .770694 | .000113 | .000225 | .708776 | .828363 |
| lognorm | Gpr65 | .788028 | .000062 | .000164 | .720699 | .843869 |
| lognorm | IFN and Gpr65 | .677456 | .002009 | .002296 | .594920 | .757853 |

All eight tests pass the restricted BH threshold; all leave-one-out correlations remain positive. Post-selected pair, covariates and reused experiment; no independent confirmation, no causal or mediation inference, no genotype interaction test. Approximate residual inference assumes independent homoscedastic Gaussian coordinates; biological independence and possible strain confounding remain unresolved. GO membership reused, not independently reverified. Both matrices represent one experiment. Source https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE173337.
