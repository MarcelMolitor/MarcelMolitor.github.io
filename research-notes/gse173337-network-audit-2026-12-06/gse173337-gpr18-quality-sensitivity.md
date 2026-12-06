# Mouse GPR18 quality and global expression sensitivity

2026-12-06. Recomputed from GSE173337 normalized counts and batch-corrected matrix, 27 samples, eight genotype/stimulus cells. QC proxies: log2(1+sum of normalized counts) and number of positive normalized counts, standardized. These are not raw sequencing depth or independent technical measurements. PCA on 10,929 unique protein-coding genes positive in at least 25 samples, excluding Gpr18, Nlrc5 and Aars; residualize against cell and QC design, standardize residuals, eigendecompose sample covariance separately in each matrix. Pearson residual correlations, approximate two-sided t tests with df=n−rank(X)−1, BH jointly over 16 tests.

| Matrix | Model | NLRC5 r | NLRC5 q | AARS r | AARS q |
|---|---|---:|---:|---:|---:|
| corrected | baseline | .806854 | .000027534 | -.911389 | .000000370 |
| corrected | QC | .796276 | .000111953 | -.911495 | .000000894 |
| corrected | QC+PC2 | .708014 | .002454801 | -.887208 | .000012265 |
| corrected | QC+PC5 | .571940 | .04111934 | -.829636 | .000601010 |
| lognorm | baseline | .851831 | .000006031 | -.879606 | .000001294 |
| lognorm | QC | .855609 | .000013665 | -.909646 | .000000894 |
| lognorm | QC+PC2 | .751562 | .000970025 | -.863324 | .000027534 |
| lognorm | QC+PC5 | .688466 | .009887826 | -.922524 | .000014238 |

All 16 tests pass the restricted BH threshold. Both directions persist under these sensitivity adjustments, unlike human NLRC5 in the previous QC audit. This is post-selection within one experiment, not genomewide adjusted confirmation, independent biological replication or a formal species comparison. PC5 model has only 11 residual test degrees of freedom. Normalized-count proxies cannot substitute for raw library quality metrics. PCs may remove true biology. Biological independence and strain confounding remain unresolved. No causal inference. Source https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE173337.
