# Which individual IFN-γ pathway genes account for the GPR18–NLRC5 association?

**MOLITOR Research · 6 December 2026 · exploratory single-gene sensitivity analysis**

## Question

After the joint type-I-IFN, type-II-IFN, MHC-I and GPR65 adjustment, does any individual IFN-γ pathway gene substantially attenuate the residual GPR18–NLRC5 association?

## Design

The analysis uses the same 27 GSE173337 samples and two alternate expression matrices. Expression was centered within the eight genotype-by-agent cells and standardized gene-wise. The baseline covariates were the 77-gene GO:0034340 type-I proxy, 136-gene GO:0034341 type-II proxy, the 10-gene MHC-I module, GPR65 and cell indicators. For each candidate gene, that gene was removed from any interferon proxy containing it before it was added as a separate covariate. This avoids directly counting the same gene in both its module score and its individual term.

Candidates were STAT1, IRF1, CIITA, GBP2, GBP4, GBP5, IFNGR1, IFNGR2, JAK1, JAK2, IRF8 and TYK2. BH correction was applied across the 24 candidate-by-matrix tests. The two matrices are alternate representations of the same experiment, not independent replication.

## Results

Baseline partial correlation after joint module adjustment was r=0.687 (batch-corrected) and r=0.657 (log-normalized).

| Candidate added individually | Batch-corrected r | Log-normalized r |
|---|---:|---:|
| STAT1 | 0.594 | 0.657 |
| IRF1 | 0.755 | 0.791 |
| CIITA | 0.588 | 0.604 |
| GBP2 | 0.668 | 0.657 |
| GBP4 | 0.689 | 0.646 |
| GBP5 | 0.654 | 0.652 |
| IFNGR1 | 0.686 | 0.656 |
| IFNGR2 | 0.723 | 0.646 |
| JAK1 | 0.690 | 0.648 |
| JAK2 | 0.632 | 0.677 |
| IRF8 | 0.704 | 0.658 |
| TYK2 | 0.715 | 0.684 |

All 24 candidate-adjusted partial correlations remained positive. Across the 24 tests, BH q-values ranged from 0.000022 to 0.001254; these p-values test whether the residual correlation differs from zero after adjustment, not whether a candidate gene is a causal mediator.

STAT1 and CIITA produced the largest attenuation in the batch-corrected representation (r=0.594 and 0.588). CIITA also produced the largest attenuation in the log-normalized representation (r=0.604); STAT1 had almost no further attenuation there (r=0.657). This preprocessing dependence prevents a stable ranking of individual genes as putative drivers. IRF1 adjustment increased the residual correlation in both representations, indicating that it does not explain the observed positive association in this model.

## Proxy leave-one-gene-out stability

Removing each gene individually from the type-I or type-II proxy, then refitting the joint model with the other proxy, MHC-I module and GPR65, retained positive partial correlations in every case:

| Module | Matrix | Minimum r | Maximum r | Positive exclusions |
|---|---|---:|---:|---:|
| Type-I IFN (77 genes) | Batch-corrected | 0.669 | 0.699 | 77/77 |
| Type-II IFN (136 genes) | Batch-corrected | 0.670 | 0.706 | 136/136 |
| Type-I IFN (77 genes) | Log-normalized | 0.634 | 0.678 | 77/77 |
| Type-II IFN (136 genes) | Log-normalized | 0.656 | 0.657 | 136/136 |

This shows that no single gene's inclusion in either module score is necessary for the positive association in this particular model. It does not show that the biological pathway is irrelevant.

## Interpretation and limitations

The GPR18–NLRC5 association remains positive after adding each selected IFN-γ-related gene individually to a joint type-I/type-II IFN, MHC-I and GPR65 model. STAT1 and CIITA share the most residual variance with the pair in the batch-corrected representation; CIITA also does so in the log-normalized representation. This is a descriptive sensitivity result, not evidence that these genes mediate, cause or regulate the GPR18–NLRC5 relationship.

The gene-level attenuation differs between the two data representations. The 27-sample design, small per-cell groups, correlated module scores and use of the same discovery experiment limit inference. Neither nominal p-values nor BH q-values establish causality or independent replication.

## Next step

Test the candidate genes as outcomes and compare genotype-by-stimulus response patterns, with special attention to STAT1 and CIITA. A confirmatory study should measure phospho-STAT1, CIITA, NLRC5 and surface MHC-I after separate IFN-γ and TLR exposures, ideally with direct GPR18 perturbation.

## Reproducibility

Run `molitor_gpr18_ifng_single_gene_sensitivity.py` with the two GSE173337 matrices, sample manifest, GO:0034340 table and GO:0034341 mapping table. It writes the 24 candidate-adjusted tests and all 213 proxy leave-one-gene-out tests.
