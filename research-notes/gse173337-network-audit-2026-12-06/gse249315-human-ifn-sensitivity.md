# Human GPR18–NLRC5 interferon-panel sensitivity — 2026-12-06

New local computation from user-supplied GSE249315 raw counts, 398 samples. Unique matching Ensembl gene identifiers for GPR18, NLRC5, AARS1 and six manually selected IFN-associated genes: IRF7 ENSG00000185507, ISG15 ENSG00000187608, IFIT1 ENSG00000185745, IFIT3 ENSG00000119917, MX1 ENSG00000157601, OAS1 ENSG00000089127. Normalize log2(CPM+1); residualize against additive donor-prefix, region and stimulus fixed effects. Standardize the six residualized IFN transcripts by population SD and average. Compare Pearson residual correlations before and after including this score. Cluster-robust OLS inference by donor prefix, t-based p-values, BH over four tests.

| Target | IFN adjusted | r | BH q (rounded) |
|---|---|---:|---:|
| NLRC5 | No | .345391 | .000005 |
| NLRC5 | Yes | .374687 | .000005 |
| AARS1 | No | -.094116 | .367539 |
| AARS1 | Yes | -.085946 | .367539 |

GPR18 residual correlation with score: -.087876. NLRC5 remains positively associated after this adjustment, AARS1 does not meet threshold. Exploratory follow-up, six-gene proxy not a comprehensive or type-I-specific functional IFN measurement. No causal inference or CB2-specific effect. Donor prefixes number 69 whereas GEO reports 67 donors; discrepancy unresolved, so inference remains provisional. Region/stimulus labels parsed from file names; metadata reconciliation necessary. No independent new dataset in this round.

Sources: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE249315 ; https://gsea-msigdb.org/gsea/msigdb/human/geneset/REACTOME_INTERFERON_ALPHA_BETA_SIGNALING.html .
