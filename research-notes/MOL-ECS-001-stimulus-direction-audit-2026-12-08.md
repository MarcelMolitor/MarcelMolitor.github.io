# MOL-ECS-001 — stimulus-response direction audit

2026-12-08 · retrospective aggregate reanalysis, not new raw-data analysis.

Source: [archived GSE173337 interaction estimates](gse173337-network-audit-2026-12-06/cb2-interaction-robustness-2026-12-08.json), repository revision b5f3d3c5a93d770f4d0ea3f6d7c63c06b72fb600. The source compared full and nested balanced OLS models of genotype label × combined LPS/IFN-γ. The current audit counts directions among genes meeting the archived two-model rule, without new significance tests.

13/20 genes meet the rule; 1 positive and 12 negative. Positive: Ctsd. Negative: Isg15, Ctsc, Cd63, Npc2, Gbp2, Gbp3, Gbp5, Stat1, Irf8, Tap1, B2m, H2-K1.

| Gene | Full interaction | Balanced interaction | Both q below 0.05 |
|---|---:|---:|---|
| Nlrc5 | -0.649 | -0.294 | no |
| Isg15 | -2.664 | -2.644 | yes |
| Gpr18 | -1.261 | -0.852 | no |
| Ctsd | 0.632 | 0.731 | yes |
| Cd63 | -1.178 | -0.923 | yes |
| Npc2 | -0.593 | -0.528 | yes |

The predominance of negative interaction estimates does not imply lower absolute stimulated expression or uniform lysosomal suppression. The panel was selected, endpoints are correlated, the balanced model shares observations, and genotype is confounded with strain. No binomial test is appropriate as a biological replication test. The original MOL-ECS-001 hypothesis includes intervention duration and cell state; this dataset contrast does not establish duration dependence or receptor-specific causation. Next obtain matched time-course functional data (cAMP, cytokines, phagocytosis), retain animal-level units and test genotype/perturbation × time × state only when design permits.
