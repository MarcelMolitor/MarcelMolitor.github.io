# MOL-GPR18-001 — specificity audit

2026-12-08. Original register question: GPR18-associated microglial state may covary with NLRC5 independently of a coordinated MHC-I module. The lysosomal connection is an adjacent mechanistic question, not a replacement hypothesis.

Source: [archived GSE173337 interaction table](gse173337-network-audit-2026-12-06/MOLITOR_GSE173337_NLRC5_ISG15_interactions.csv), pinned at f3380b46affcc5fda43bf75ceab23dc2b79cc844. Selected retrospective contrasts, not newly fitted models.

| Gene | Full interaction | Full q | Balanced interaction | Balanced q |
|---|---:|---:|---:|---:|
| Nlrc5 | -0.6491607 | 0.223272 | -0.294149 | 0.406922 |
| Isg15 | -2.6640996 | 0.0000339925 | -2.64434 | 0.0000431464 |
| Gpr18 | -1.2610257 | 0.0949549 | -0.851657 | 0.252394 |
| Ctsd | 0.6315086 | 0.0403068 | 0.730602 | 0.00620883 |
| Cd63 | -1.1781184 | 0.0016851 | -0.923331 | 0.000157696 |
| Npc2 | -0.5930691 | 0.00131544 | -0.528281 | 0.000295323 |
| Stat1 | -1.2719347 | 0.00296882 | -1.07997 | 0.000204067 |
| Tap1 | -1.81445 | 0.0000339925 | -1.83554 | 0.000157696 |
| B2m | -0.905118 | 0.00706525 | -0.657247 | 0.00234057 |
| H2-K1 | -0.701349 | 0.00706525 | -0.547325 | 0.0188206 |

Nlrc5 and Gpr18 do not pass BH q<0.05 in either archived model; all three selected MHC-I-associated genes Tap1, B2m and H2-K1 do. This is a descriptive counterpoint, not a test of covariance or specificity. Significance differences do not establish effect differences. Genotype and strain are confounded. The full and balanced models overlap in samples. No Gpr18 perturbation or sample-level partial association was analyzed here.

## External context
[Xu et al. 2025](https://doi.org/10.1186/s12974-025-03585-2) report NLRC5-dependent ISG15 stabilization and lysosomal dysfunction in ischemic microglia. [Mena et al.](https://pubmed.ncbi.nlm.nih.gov/42848422/) report Gpr18-dependent resolution-state macrophage expression including Ctsd, Atp6v1c1 and Cd68. Neither establishes GPR18-to-NLRC5 regulation. See [prior synthesis](gse173337-network-audit-2026-12-06/cross-study-cb2-nlrc5-gpr18-lysosome-synthesis.md).

## Next discriminating test
Use independent sample-level microglial expression data and prespecified IFN and MHC-I scores excluding NLRC5 and GPR18. Estimate GPR18–NLRC5 association conditional on these scores and design covariates, with biological-unit uncertainty and held-out replication. Avoid circular score construction and assess collinearity; adjustment may introduce bias and is not proof of causal independence. Verify GSE319753 sample metadata and counts before considering macrophage cross-context validation. No raw-data reanalysis, no independent validation.
