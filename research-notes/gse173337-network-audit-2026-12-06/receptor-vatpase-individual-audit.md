# Individual V-ATPase receptor coexpression audit

2026-12-06. Recomputed from GSE173337 normalized counts and batch-corrected matrix using the existing sample manifest and unique protein-coding symbol filter. Within eight genotype/stimulus cells center expression, compute Pearson correlations for Gpr18, Gpr55 and Cnr2 against 11 matched V-ATPase genes (Atp6v1a, Atp6v1b2, Atp6v1c1, Atp6v1d, Atp6v1e1, Atp6v1f, Atp6v1g1, Atp6v1h, Atp6v0a1, Atp6v0c, Atp6v0d1). Atp6v0e1 did not match the filter. Approximate two-sided t tests, 18 df, BH across 66 tests. Zero tests meet q<.05. Minimum q=.345969.

| Matrix | Anchor | Target | r | nominal p |
|---|---|---|---:|---:|
| lognorm | Gpr55 | Atp6v0c | -.593795 | .005774 |
| corrected | Cnr2 | Atp6v1g1 | -.555046 | .011076 |
| corrected | Gpr55 | Atp6v0c | -.517985 | .019310 |
| lognorm | Gpr55 | Atp6v1b2 | .498753 | .025189 |
| corrected | Gpr18 | Atp6v1g1 | -.468631 | .037145 |
| lognorm | Gpr55 | Atp6v1c1 | .463754 | .039437 |
| corrected | Gpr18 | Atp6v1a | -.455855 | .043382 |

Exploratory selected panel; both matrices represent one experiment. Cnr2 correlation is not a knockout effect. No formal between-receptor difference test, causal inference or independent validation. No support at the chosen FDR threshold does not demonstrate absence of association. GSE319753 perturbation data not analyzed. Source: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE173337.
