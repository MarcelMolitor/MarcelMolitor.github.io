# Does CB2 genotype modify the GPR18–NLRC5 coexpression slope?

**MOLITOR Research · 6 December 2026 · exploratory interaction analysis**

## Question and dataset

GSE173337 contains 27 primary microglia RNA-seq samples from WT and CB2−/− mice under control, LPS/IFNγ, Poly(I:C) and CpG conditions. We tested whether the within-genotype-by-treatment-cell association between GPR18 and NLRC5 differed by CB2 genotype, treatment, or the eight individual cells. This is a secondary analysis of the same discovery dataset, not independent validation.

## Model

GPR18 and NLRC5 expression were centered within the eight genotype-by-treatment cells. Nested linear models included cell intercepts and a common GPR18 slope; interaction models added GPR18-by-genotype, GPR18-by-treatment, or GPR18-by-cell terms. The genotype interaction compares WT and CB2−/− slopes. Separate sensitivity models additionally adjusted for the broad 77-gene GO:0034340 proxy or the compact six-gene IFN proxy, optionally also GPR65. F tests compare nested models. BH families were defined separately for the six base tests and eight proxy-adjusted genotype interaction tests.

## Base interaction results

| Matrix | Interaction | WT slope | CB2−/− minus WT | p | BH q across 6 |
|---|---|---:|---:|---:|---:|
| Batch-corrected | Genotype | 0.946 | -0.568 | 0.0386 | 0.1157 |
| log2(normalized count + 1) | Genotype | 0.749 | -0.570 | 0.0187 | 0.1123 |
| Batch-corrected | Treatment | — | — | 0.799 | 0.799 |
| log2(normalized count + 1) | Treatment | — | — | 0.426 | 0.511 |
| Batch-corrected | Eight-cell slope heterogeneity | — | — | 0.249 | 0.498 |
| log2(normalized count + 1) | Eight-cell slope heterogeneity | — | — | 0.336 | 0.504 |

The estimated genotype interaction is negative in both data representations: the GPR18–NLRC5 slope is descriptively weaker in CB2−/− samples. However, the genotype interaction does not pass BH correction across the six base tests. There is no statistical evidence here that the slope differs by treatment or across all eight cells.

## IFN-proxy-adjusted genotype interaction

| Matrix | Proxy | Additional covariate | WT slope | CB2−/− minus WT | p | BH q across 8 |
|---|---|---|---:|---:|---:|---:|
| Corrected | GO:0034340 (77) | — | 0.946 | -0.584 | 0.0516 | 0.0663 |
| Corrected | GO:0034340 (77) | GPR65 | 0.887 | -0.575 | 0.0609 | 0.0663 |
| Corrected | Six-gene IFN | — | 1.011 | -0.571 | 0.0602 | 0.0663 |
| Corrected | Six-gene IFN | GPR65 | 0.982 | -0.577 | 0.0663 | 0.0663 |
| log-normalized | GO:0034340 (77) | — | 1.001 | -0.763 | 0.0246 | 0.0663 |
| log-normalized | GO:0034340 (77) | GPR65 | 0.892 | -0.670 | 0.0558 | 0.0663 |
| log-normalized | Six-gene IFN | — | 1.001 | -0.759 | 0.0202 | 0.0663 |
| log-normalized | Six-gene IFN | GPR65 | 0.918 | -0.688 | 0.0394 | 0.0663 |

The direction and approximate size of the negative genotype interaction persist after these proxy adjustments, but none of the eight tests passes the declared BH threshold (q=0.0663). This is a lead for follow-up, not a confirmed genotype-dependent interaction.

## Interpretation

This analysis is compatible with the hypothesis that CB2 genotype modifies the GPR18–NLRC5 coexpression slope, with a weaker slope in CB2−/− microglia. It does not establish that CB2 causes the difference, that GPR18 signals through NLRC5, or that the effect is specific to a particular TLR stimulus. The study is small (n=27), slopes are estimated from limited samples per cell, and the two expression matrices are alternate representations of one experiment. The interaction tests are exploratory and do not survive their stated multiplicity corrections. The absence of a treatment interaction is also not proof that the slopes are identical across treatments.

The original GSE173337 study reports broader attenuation of TLR-mediated transcriptional responses after CB2 deletion, which provides biological context but does not independently validate this GPR18–NLRC5 interaction.

## Next experiment

A confirmatory design should measure GPR18 and NLRC5 across independent biological replicates in WT and CB2-deficient microglia, with predeclared TLR3/4/9 contrasts and a powered genotype-by-GPR18 interaction. A direct GPR18 perturbation is required to test receptor causality.

## Sources

- GEO GSE173337 design and sample metadata: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE173337
- Reusch et al., “Cannabinoid receptor 2 is necessary to induce toll-like receptor-mediated microglial activation,” *Glia*: https://onlinelibrary.wiley.com/doi/full/10.1002/glia.24089
- Gene Ontology GO:0034340: https://amigo.geneontology.org/amigo/term/GO%3A0034340

## Reproducibility

Run `molitor_gse173337_gpr18_nlrc5_interactions.py` with the supplied normalized and batch-corrected matrices, sample manifest and GO gene set. The script writes base and IFN-proxy-adjusted interaction tables.
