# LPS/IFN-γ response contrasts by genotype: GPR18, NLRC5 and pathway candidates

**MOLITOR Research · 6 December 2026 · exploratory 2×2 contrast**

## Design audit

The GSE173337 manifest contains 15 samples in the unstimulated and LPS/IFN-γ conditions used here: WT unstimulated n=6, WT LPS/IFN-γ n=3, CB2−/− unstimulated n=3 and CB2−/− LPS/IFN-γ n=3. The design is therefore unbalanced. Importantly, the manifest labels WT samples as C57BL/6J and CB2−/− samples as B6.Cg-Cnr2tm1Zim. Genotype and strain background are confounded in this subset; a genotype-by-treatment interaction cannot be attributed uniquely to CB2 loss.

For each gene, we fit the exploratory model `expression ~ treatment * genotype` on these 15 samples in (1) log2(normalized count + 1) and (2) the supplied batch-corrected matrix. The interaction coefficient is the difference between the LPS/IFN-γ response in the CB2−/− group and the WT response. For the log-normalized matrix, effects are log2-expression differences; for the batch-corrected matrix, coefficients are in that matrix's units. BH correction was applied across 30 gene-by-matrix interaction tests.

## Selected interaction results

| Gene | Log-normalized interaction | BH q (30 tests) | Batch-corrected interaction | BH q (30 tests) |
|---|---:|---:|---:|---:|
| GPR18 | -1.261 | 0.1101 | -0.852 | 0.0278 |
| NLRC5 | -0.649 | 0.2357 | -0.432 | 0.1744 |
| STAT1 | -1.272 | 0.00223 | -0.827 | 0.000095 |
| CIITA | -1.947 | 0.0573 | -1.114 | 0.0106 |
| GBP2 | -3.413 | 0.000044 | -2.205 | 0.000000029 |
| GBP4 | -3.959 | 0.000095 | -2.607 | 0.00000515 |
| GBP5 | -3.450 | 0.00707 | -1.810 | 0.0000977 |
| IFNGR1 | +1.414 | 0.000486 | +1.153 | 0.0000443 |
| JAK2 | -1.199 | 0.000114 | -0.849 | 0.0000443 |
| IRF8 | -0.983 | 0.000193 | -0.872 | 0.000114 |

The estimated interaction direction is negative for GPR18 and NLRC5 in both representations, but NLRC5 is not significant after BH correction in either. GPR18 passes the 30-test BH threshold in the batch-corrected matrix only; it does not in the log-normalized matrix. Thus a genotype-dependent GPR18 response is not robust across representations. STAT1, GBP2/4/5, JAK2, IRF8 and IFNGR1 show stronger interaction signals in both representations, although the direction for IFNGR1 is positive while most of the listed response genes are negative.

## Interpretation

The results are compatible with an attenuated LPS/IFN-γ transcriptional response for several interferon-associated genes in the CB2−/−-labelled samples. They do not establish that CB2 loss causes the differences because the strain background is confounded with genotype, and the groups are small and unbalanced. The GPR18 interaction is representation-dependent, while the NLRC5 interaction is not supported after multiple-testing correction. This is distinct from the earlier within-cell GPR18–NLRC5 coexpression analysis; response contrasts do not test whether one gene regulates the other.

## Next step

A stronger validation requires littermate WT and Cnr2−/− animals on a matched background, balanced biological replicates, separate IFN-γ and LPS conditions, and a predeclared genotype-by-stimulus interaction test. Include phospho-STAT1 and functional MHC-I readouts to distinguish transcriptional signatures from pathway activity.

## Reproducibility

Run `molitor_gse173337_lps_ifng_interaction.py` with the two GSE173337 matrices and sample manifest. It writes all 30 gene-by-matrix interaction tests and BH-adjusted q-values.
