# GPR18–AARS partial correlation sensitivity — 2026-12-06

Local rerun using the original GSE173337 matrices and sample manifest. Adapted the existing NLRC5 partial-correlation script by replacing the target with Aars; retained the 77-gene IFN module excluding Nlrc5. Center within eight genotype/stimulus cells, standardize by population SD, residualize against IFN module and/or Gpr65, calculate Pearson r. Approximate t tests, df=27−8−rank(covariates)−1, BH across eight tests. Recompute preprocessing for each of 216 leave-one-out calculations.

| Matrix | Adjustment | r | q | LOO min | LOO max |
|---|---|---:|---:|---:|---:|
| corrected | groups | -.911389 | 1.848627e-7 | -.926424 | -.875519 |
| corrected | IFN | -.853423 | 6.782145e-6 | -.876418 | -.816824 |
| corrected | Gpr65 | -.891521 | 8.626726e-7 | -.910617 | -.841536 |
| corrected | IFN+Gpr65 | -.820586 | 3.454850e-5 | -.850936 | -.763937 |
| lognorm | groups | -.879606 | 8.626726e-7 | -.919364 | -.823451 |
| lognorm | IFN | -.812569 | 3.154652e-5 | -.862747 | -.757041 |
| lognorm | Gpr65 | -.828853 | 1.854495e-5 | -.882933 | -.764806 |
| lognorm | IFN+Gpr65 | -.738262 | 4.681159e-4 | -.825779 | -.642115 |

All eight tests pass restricted BH q<.05; all 216 exclusion estimates negative. Prior genomewide CSV checked: Nlrc5 and Aars alone pass both q thresholds; ranks 1 and 15936 respectively. Aars is post-selected; restricted correction is not confirmatory. Same experiment, approximate residual inference, uncertain biological independence and possible strain confounding. No direct regulation, protein synthesis measurement, CB2 genotype interaction or external replication established. Source: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE173337.
