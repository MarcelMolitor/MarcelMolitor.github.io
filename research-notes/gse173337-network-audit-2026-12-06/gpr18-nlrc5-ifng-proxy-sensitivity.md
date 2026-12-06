# GPR18–NLRC5 association after type-II-interferon (IFN-γ) proxy adjustment

**MOLITOR Research · 6 December 2026 · exploratory secondary analysis**

## Why this analysis was needed

GSE173337 includes a combined LPS/IFN-γ treatment arm. The prior sensitivity analysis controlled a GO:0034340 type-I-interferon-response proxy, but that is not interchangeable with an IFN-γ/type-II-interferon response. We therefore tested the separate mouse GO:0034341 gene set.

## Source gene set and mapping

We used MSigDB mouse `GOBP_RESPONSE_TO_TYPE_II_INTERFERON` (systematic name MM16200; exact source GO:0034341), version 2026.2.Mm. The downloaded gene-symbol list contained 148 unique symbols. 137 had a unique protein-coding symbol mapping in the GSE173337 expression annotation. After excluding NLRC5, GPR18 and GPR65 from the score to avoid self-inclusion, the IFN-γ proxy contained 136 genes. Eleven source symbols were not uniquely represented in the matrix and were omitted: Calcoco2, Eprs1, Fasl, Gapdhrt, Gapdhrt2, Ifng, Lcn10, Mir511, Otop1, Shfl and Slc30a8. The complete source list and mapping status are supplied in `MOLITOR_GO0034341.csv`.

The type-II gene set overlaps the prior 77-gene type-I proxy at 14 symbols (Cdc37, Csprs, Ifitm1, Ifitm2, Ifitm3, Ifitm6, Ifitm7, Jak1, NLRC5, Ptpn2, Sp100, Stat1, Tyk2 and Wnt5a). NLRC5 was excluded from both scores. The two module scores are correlated (r=0.840 batch-corrected; r=0.570 log-normalized), so they are not independent biological covariates.

## Methods

The same 27 GSE173337 samples and two alternate expression representations were used. Expression was centered within the eight genotype-by-agent cells and standardized by gene. Module scores were means of standardized gene profiles. GPR18 and NLRC5 were residualized against cell indicators and the listed covariates; partial Pearson correlations were computed. The 18 model-by-matrix tests formed one BH correction family. The MHC-I module was the separate 10-gene set B2m, H2-K1, H2-D1, Tap1, Tap2, Tapbp, Psmb8, Psmb9, Psmb10 and Erap1. It did not overlap the type-II set.

## Results

| Model | Batch-corrected r | Log-normalized r |
|---|---:|---:|
| Cell indicators only | 0.807 | 0.852 |
| + type-I IFN proxy (77 genes) | 0.701 | 0.771 |
| + type-II IFN-γ proxy (136 genes) | 0.723 | 0.852 |
| + type-I and type-II proxies | 0.714 | 0.745 |
| + type-II proxy + GPR65 | 0.598 | 0.759 |
| + type-I + type-II + GPR65 | 0.609 | 0.676 |
| + type-II + MHC-I + GPR65 | 0.655 | 0.740 |
| + type-I + type-II + MHC-I | 0.777 | 0.746 |
| + type-I + type-II + MHC-I + GPR65 | **0.687** | **0.657** |

For the final combined model (type-I proxy + type-II proxy + MHC-I module + GPR65), p=0.0000748 and BH q=0.000104 in the batch-corrected matrix; p=0.000197 and BH q=0.000233 in the log-normalized matrix. The q-values are adjusted across all 18 listed model-by-matrix tests.

Leave-one-sample-out checks for the final combined model remained positive in all 27 omissions: r range 0.535–0.822 in the batch-corrected matrix and 0.542–0.743 in the log-normalized matrix.

The type-II score correlated with GPR18 at r=0.647 and NLRC5 at r=0.519 in the batch-corrected matrix, but only r=0.166 and r=0.093 in the log-normalized representation. This discrepancy between the two representations is important and argues against treating the proxy as a stable measurement of IFN-γ activity in these samples.

## Interpretation

The GPR18–NLRC5 association was not removed by this GO:0034341 IFN-γ/type-II proxy, including in the combined model that also controlled the type-I proxy, MHC-I module and GPR65. This strengthens the narrow statement that the observed association is not explained by these particular annotated expression scores.

It does **not** show that GPR18 is independent of IFN-γ signaling, that IFN-γ has no role, or that a direct receptor-to-NLRC5 mechanism exists. The two interferon gene sets overlap and their scores are correlated. The IFN-γ proxy has only 136 mapped genes in this matrix, eleven source genes were not represented, and its association with GPR18 differs markedly by preprocessing representation. GO response sets are annotation-defined expression proxies, not phospho-STAT1 measurements or direct pathway-activity assays. The two matrices are alternate representations of the same 27 samples, not independent replications.

## Next steps

1. Examine IFN-γ response genes individually (e.g. Stat1, Irf1, Ciita, Gbp-family members) and test whether any single driver dominates the proxy.
2. Compare the IFN-γ proxy with the explicit LPS/IFN-γ condition indicator and test genotype-by-condition interactions with adequate caution.
3. Validate in an independent dataset with separate LPS and IFN-γ exposures and direct STAT1 phosphorylation or transcriptional readouts.
4. Keep GPR18, CB2 and NLRC5 causality claims separate until perturbation experiments are available.

## Sources

- MSigDB mouse GOBP_RESPONSE_TO_TYPE_II_INTERFERON, GO:0034341, 2026.2.Mm: https://www.gsea-msigdb.org/gsea/msigdb/mouse/geneset/GOBP_RESPONSE_TO_TYPE_II_INTERFERON
- Downloaded source gene symbols: https://www.gsea-msigdb.org/gsea/msigdb/mouse/download_geneset.jsp?fileType=grp&geneSetName=GOBP_RESPONSE_TO_TYPE_II_INTERFERON
- MSigDB version and gene-set resource: https://www.gsea-msigdb.org/gsea/msigdb/index.jsp
- GEO GSE173337: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE173337

## Reproducibility

Run `molitor_gpr18_ifng_proxy_sensitivity.py` with the GSE173337 normalized and batch-corrected matrices, sample manifest, and `MOLITOR_GO0034340.csv`. The script writes the source mapping, 18-model sensitivity table and leave-one-sample-out results.
