# GSE90046 external GPR18 directional validation pilot

User-supplied original GEO archive parsed: 21 count files, 16,205 shared gene IDs after removing blank missing rows. All three target IDs positive in all samples: Gpr18 110168, Nlrc5 434341, Aars1 (formerly Aars) 234734, verified against NCBI Gene.

Seven repeated numeric suffixes (32,33,34,35,39,43,44) across three prefixes A,C,L. Biological pairing not verified. Exploratory conservative two-way centering by suffix and prefix of log2(CPM+1) values; no inferential p-values or BH q reported because biological units remain uncertain. This is a deviation from the prespecified genotype/stimulus analysis, not confirmatory replication. Leave one entire suffix out and recalculate centering.

| Target | r | Leave-block-out min | max |
|---|---:|---:|---:|
| Nlrc5 | 0.629855 | 0.426484 | 0.819089 |
| Aars1 | -0.386040 | -0.614803 | -0.096287 |

Both prespecified directions agree with discovery GSE173337. All 14 exclusion estimates retain direction. GSE90046 concerns C/EBPbeta perturbation rather than CB2. Different adjustment and design; no CB2-specific replication, causality or statistical confirmation claimed.

Sources: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE90046 ; https://www.ncbi.nlm.nih.gov/gene/110168 ; https://www.ncbi.nlm.nih.gov/gene/434341 ; https://www.ncbi.nlm.nih.gov/gene/234734 .
