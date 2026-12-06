# GPR18–NLRC5 association after interferon-proxy adjustment

**MOLITOR Research · 6 December 2026 · exploratory secondary analysis**

## Question

Does the positive group-adjusted GPR18–NLRC5 association in GSE173337 disappear when a type-I-interferon expression programme is controlled? We compared two proxy definitions using the same 27 samples and two alternative representations of the same experiment.

## Proxy definitions

1. **Broad GO:0034340 proxy:** 77 genes from the 78-gene source table after excluding NLRC5 (the only target present in the source list). GPR18 and GPR65 are not members of this list. GO:0034340 is officially named “response to type I interferon” (Gene Ontology). Each gene was centered within the eight genotype-by-treatment cells and standardized; the proxy is the mean of the 77 standardized expression profiles.
2. **Compact six-gene proxy:** IRF7, ISG15, IFIT1, IFIT3, MX1 and OAS1A. This is the six-gene interferon proxy previously used in the human analysis, transferred as a sensitivity definition to the mouse discovery data. All six genes are also members of the broad 77-gene list, so the two proxies overlap and are not independent gene sets.

For each matrix, GPR18 and NLRC5 were residualized against the proxy, optionally also against GPR65. Partial correlations were calculated on within-cell-centered expression. Approximate t tests used 17 degrees of freedom for one proxy covariate and 16 for proxy plus GPR65. Benjamini–Hochberg correction was applied across the eight proxy/model/matrix tests.

## Results

| Matrix | Proxy | Additional adjustment | Partial r | p | BH q across 8 |
|---|---|---|---:|---:|---:|
| Batch-corrected | GO:0034340 (77 genes) | None | 0.701 | 0.000824 | 0.00110 |
| Batch-corrected | GO:0034340 (77 genes) | GPR65 | 0.615 | 0.006652 | 0.00665 |
| Batch-corrected | Six-gene panel | None | 0.815 | 0.000022 | 0.000087 |
| Batch-corrected | Six-gene panel | GPR65 | 0.740 | 0.000449 | 0.000718 |
| log2(normalized count + 1) | GO:0034340 (77 genes) | None | 0.771 | 0.000113 | 0.000300 |
| log2(normalized count + 1) | GO:0034340 (77 genes) | GPR65 | 0.677 | 0.002009 | 0.00230 |
| log2(normalized count + 1) | Six-gene panel | None | 0.839 | 0.000007 | 0.000057 |
| log2(normalized count + 1) | Six-gene panel | GPR65 | 0.773 | 0.000170 | 0.000341 |

The compact six-gene proxy itself correlated only modestly with GPR18 (r=0.275 corrected; r=0.352 log-normalized) and NLRC5 (r=0.101; r=0.274). The broad 77-gene proxy correlated more strongly with both (GPR18 r=0.616/0.625; NLRC5 r=0.578/0.576). Thus the broad gene-set adjustment attenuated the GPR18–NLRC5 relationship more than the compact panel did, but did not remove it.

## Robustness

- Leave-one-sample-out partial correlations remained positive in all 27 omissions for every proxy/matrix/adjustment combination.
- For the compact six-gene proxy plus GPR65, the leave-one-sample-out range was 0.588–0.800 (corrected) and 0.699–0.815 (log-normalized).
- Leave-one-gene-out analyses of the six-gene proxy retained positive partial correlations. With GPR65 also controlled, ranges were 0.721–0.754 (corrected) and 0.758–0.779 (log-normalized).
- The broad GO proxy plus GPR65 gave leave-one-sample-out ranges of 0.460–0.687 and 0.610–0.732, respectively.

The highest individual GPR18 correlations among genes in the broad GO set, excluding NLRC5, included Ifitm1 (mean r=0.732), Oas2 (0.699), Ikbke (0.567), Irf3 (0.565), Tyk2 (0.555), Tbk1 (0.544), Adar (0.543), Trex1 (0.543) and Stat2 (0.530). These are descriptive within-cell correlations, not direct regulatory links.

## Interpretation

The GPR18–NLRC5 coexpression signal is not explained away by either of these particular interferon proxies in this dataset. The stronger attenuation under the broad GO set suggests shared variation across a wider interferon-response-associated programme, beyond the six-gene compact panel. The persistent partial association is a reason to test whether NLRC5 carries information beyond a simple interferon score.

This does **not** establish that GPR18 regulates NLRC5, that the association is independent of every interferon-related process, or that NLRC5 mediates a receptor effect. Proxy adjustment is not causal mediation. The six-gene panel is nested within the broad GO set; comparisons are correlated sensitivity analyses. The 27 samples and eight group cells provide limited residual degrees of freedom. The normalized and batch-corrected matrices are alternate representations of one experiment, not independent replication. The source GO set is annotation-defined and may include both positive and negative regulators of type-I-interferon biology.

## Next prespecified analysis

Use a separately curated, non-overlapping interferon-response score and a leave-module-out analysis, then test whether GPR18–NLRC5 association varies across genotype-by-stimulus cells using an explicit interaction model. Keep these as exploratory tests with a declared multiplicity family. External functional perturbation of GPR18 is still required for causal claims.

## Sources

- Gene Ontology GO:0034340, “response to type I interferon”: https://amigo.geneontology.org/amigo/term/GO%3A0034340
- Mouse GO:0034340 gene set: https://www.gsea-msigdb.org/gsea/msigdb/mouse/geneset/GOBP_RESPONSE_TO_TYPE_I_INTERFERON.html
- Discovery dataset: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE173337

## Reproducibility

Run `molitor_gpr18_ifn_proxy_sensitivity.py` in a directory containing the three source matrices/manifest and `MOLITOR_GO0034340.csv`. The script writes the eight-model results, leave-one-sample-out ranges, leave-one-gene-out results and individual IFN-gene driver rankings.
