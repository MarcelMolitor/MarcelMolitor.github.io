# V-ATPase permutation sensitivity audit — 2026-12-06

The original two GSE173337 expression matrices were reprocessed using the existing partial-correlation pipeline and the symbol-defined 18-gene V-ATPase panel. The previous ranks and rank-test results were reproduced (15,623 targets; 24 balanced samples; Atp6v0e2 rank 3).

A new exploratory residual permutation comparison used 4,999 draws (seed 20261206). Within each genotype, Gpr55 and target expression were centered by stimulus and residualized against Gpr65. Gpr55 residuals were shuffled within each genotype/stimulus cell and projected again against Gpr65. The same permutations were used across both matrices and all targets, retaining target-gene dependence. Statistic: mean partial-correlation difference r(WT) minus r(KO), lower-tail empirical comparison with plus-one correction.

| Panel | Matrix | Mean delta | Null median | Nominal p |
|---|---|---:|---:|---:|
| 18 genes | corrected | -0.395758 | -0.001857 | 0.0158 |
| 18 genes | lognorm | -0.154211 | -0.062762 | 0.3068 |
| 18 genes | combined | -0.274985 | -0.024796 | 0.0590 |
| without Atp6v0e2 | corrected | -0.333996 | 0.000701 | 0.0448 |
| without Atp6v0e2 | lognorm | -0.073402 | -0.058214 | 0.4728 |
| without Atp6v0e2 | combined | -0.203699 | -0.028715 | 0.1666 |

Conclusion: combined panel evidence does not reach nominal 0.05, and is weaker after removal of Atp6v0e2. Results depend on preprocessing. Residual exchangeability is approximate after covariate projection; this null comparison is not a direct test of equal genotype-specific correlations. The panel and analysis were selected exploratorily, p-values are not adjusted for the six comparisons, and both matrices derive from one experiment. No independent replication or functional validation. Full reproducibility archive remains pending.

Deutsch: Die Rangliste wurde aus den Originalmatrizen erneut berechnet. Die kombinierte explorative Permutationsprüfung ergibt p=0,0590, ohne Atp6v0e2 p=0,1666. Ein belastbarer V-ATPase-Familienbefund ist damit nicht bestätigt.
