# Human GPR55–ATP6V0C exploratory follow-up

2026-12-06. Recomputed from user-supplied GSE249315 raw count matrix. Unique Ensembl matches GPR55 ENSG00000135898.10 and ATP6V0C ENSG00000185883.12 (UniProt GPR55 human and NCBI Gene 527). Positive counts 334/398 and 398/398 respectively; median raw counts 7 and 191.365. Log2(CPM+1), additive donor-prefix, region and stimulus fixed effects; Pearson residual correlation and donor-prefix-cluster robust OLS t inference. Existing metadata sensitivity filter excludes NA/GFS region codes and nonstandard donor prefixes.

| Model | n | prefixes | rank | r | nominal p |
|---|---:|---:|---:|---:|---:|
| All |398|69|80|.173073|.046295|
| Five regions, standard prefixes |391|67|77|.181419|.033856|

Prior mouse GSE173337 correlations -.517985 and -.593795 did not pass the 66-test BH correction. Human direction differs; no formal species interaction test. Exploratory selected pair, nominal p values without multiplicity adjustment, dependent sensitivity models, low GPR55 counts and unresolved donor identity. No functional lysosomal measurement or causal claim. Source: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE249315 ; https://www.ncbi.nlm.nih.gov/gene/527 ; https://www.uniprot.org/uniprot/gpr55_human .
