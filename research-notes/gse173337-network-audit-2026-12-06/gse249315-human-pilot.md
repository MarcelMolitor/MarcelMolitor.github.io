# Human microglia GPR18 validation pilot — GSE249315

User-supplied raw count matrix: 58,929 rows, 398 columns, unique row and column identifiers, nonnegative and no missing counts. Ensembl IDs: GPR18 ENSG00000125245.12, NLRC5 ENSG00000140853.15, AARS1 ENSG00000090861.15. Positive raw counts in 385, 398, 398 samples respectively. Sample names split from right into donor prefix, region and stimulus. 69 distinct donor prefixes (not reconciled with reported 67 donors), seven region labels, seven condition labels including unstimulated. log2(CPM+1), residualize against additive donor-prefix, region and stimulus fixed effects (design rank 80). Pearson residual correlation; cluster-robust OLS tests clustered by donor prefix, BH across two primary tests. 5000 cluster bootstrap resamples of fixed residuals, not refitting nuisance model.

| Target | r | BH q (rounded) | Conditional bootstrap 95% interval |
|---|---:|---:|---|
| NLRC5 | .345391 | .000005 | [.246399,.441116] |
| AARS1 | -.094116 | .319264 | [-.256321,.077787] |

NLRC5 passes the pilot threshold, AARS1 does not. Donor-prefix discrepancy must be resolved using official sample metadata before claiming confirmed donor-aware replication. Bootstrap is conditional on fitted residuals. Observational coexpression, no causal or CB2-specific inference. Dataset https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE249315 . Gene mapping https://www.ncbi.nlm.nih.gov/gene/2841 ; Ensembl ENSG00000140853 and ENSG00000090861.
