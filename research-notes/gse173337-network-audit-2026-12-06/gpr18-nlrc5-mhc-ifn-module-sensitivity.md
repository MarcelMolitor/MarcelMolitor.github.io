# GPR18–NLRC5 association after joint type-I-IFN and MHC-I module adjustment

**MOLITOR Research · 6 December 2026 · exploratory secondary analysis**

## Research question

Does the within-genotype-by-stimulus-cell GPR18–NLRC5 association in GSE173337 remain after adjustment for both a type-I-interferon-response proxy and a separately curated MHC-I antigen-processing module?

## Data and preprocessing

We analyzed the 27 samples in GSE173337 using two representations of the same experiment: the supplied batch-corrected matrix and log2(normalized count + 1). Expression was centered within the eight genotype-by-agent cells. Each gene was standardized across the centered samples before constructing module scores. GPR18 and NLRC5 were then residualized against cell indicators and the specified module scores; Pearson correlation was calculated between the residuals. Approximate t tests used residual degrees of freedom based on the rank of the design matrix. Benjamini–Hochberg correction was applied across the 12 model-by-matrix tests below.

## Module definitions

**Type-I-IFN proxy:** 77 genes from the GO:0034340 response-to-type-I-interferon gene list, excluding NLRC5, GPR18 and GPR65. The original list contains 78 genes and includes NLRC5; NLRC5 was excluded to avoid mathematical self-inclusion in its own adjustment proxy. This is a type-I-IFN annotation proxy, not a comprehensive score for all interferon biology and not an IFN-γ-specific score.

**MHC-I module:** B2m, H2-K1, H2-D1, Tap1, Tap2, Tapbp, Psmb8, Psmb9, Psmb10 and Erap1. This manually curated 10-gene set does not overlap the 77-gene GO:0034340 proxy. NLRC5 itself was not included in the module score.

## Results

| Model | Batch-corrected partial r | Log-normalized partial r |
|---|---:|---:|
| Cell indicators only | 0.807 | 0.852 |
| + type-I-IFN proxy (77 genes) | 0.701 | 0.771 |
| + MHC-I module (10 genes) | 0.844 | 0.852 |
| + both modules | 0.756 | 0.770 |
| + both modules + GPR65 | **0.677** | **0.657** |
| + compact six-gene IFN panel + MHC-I + GPR65 | 0.766 | 0.756 |

For the most conservative combined model (type-I-IFN proxy + MHC-I module + GPR65), p=0.000106 and BH q=0.000116 in the batch-corrected representation; p=0.000196 and BH q=0.000196 in the log-normalized representation. These adjusted values are corrected across the 12 prespecified model-by-matrix tests, but all tests are sensitivity analyses of the same 27 samples and are not independent replications.

## Module-level observations

After within-cell centering, the 10-gene MHC-I score showed little marginal correlation with NLRC5 (r=-0.042 in the batch-corrected matrix and r=0.049 in the log-normalized matrix). The broad type-I-IFN proxy correlated with NLRC5 (r=0.578 and r=0.576). The MHC-I score correlated with GPR18 at r=0.247 and r=0.076, respectively. These descriptive module correlations are not themselves evidence for or against NLRC5's established transcriptional function; small sample size, stimulus context, expression-level versus activity-level regulation, and cell-state heterogeneity may all matter.

Leave-one-MHC-gene-out sensitivity checks retained positive GPR18–NLRC5 partial correlations. In the model adjusting for type-I-IFN proxy, MHC-I module and GPR65, the range was 0.652–0.690 in the batch-corrected matrix and 0.645–0.666 in the log-normalized matrix.

## Biological context and interpretation

NLRC5 has been experimentally described as a transcriptional regulator of MHC-I genes and related antigen-processing components, including B2M, TAP1 and immunoproteasome-associated genes. The original mechanistic work used promoter assays, chromatin immunoprecipitation and knockdown/overexpression approaches; later mouse work supported a role in MHC-I expression in several immune-cell lineages. These publications establish biological plausibility for studying NLRC5 with MHC-I machinery, but they do not validate a GPR18-to-NLRC5 pathway in microglia.

In this GSE173337 secondary analysis, the GPR18–NLRC5 association is not removed by the selected type-I-IFN proxy, MHC-I module or GPR65 covariate. This supports describing NLRC5 as a candidate coexpression partner whose association contains information not captured by these particular scores. It does **not** establish direct GPR18 regulation, NLRC5-mediated antigen presentation, a causal CB2 effect, or independence from every inflammatory pathway. The MHC-I score itself showed little within-cell correlation with NLRC5 in this small dataset; this is not a refutation of NLRC5's known biology.

The two expression matrices are alternate representations of the same 27 samples. The module choices are hypothesis-driven, the proxy scores are imperfect, and residual degrees of freedom are limited. Independent datasets and functional perturbation are required.

## Next steps

1. Test NLRC5 expression and the 10-gene MHC-I module as separate outcomes, rather than assuming that coexpression with GPR18 implies downstream MHC-I activity.
2. Validate the NLRC5–MHC-I module relationship in an independent microglia dataset with adequate IFN-γ and TLR metadata.
3. Use a direct GPR18 perturbation and NLRC5 knockdown/rescue design to distinguish correlation from regulatory direction.
4. Measure surface MHC-I and antigen-presentation function; transcript abundance alone is insufficient.

## Sources

- Meissner et al. (2010), *NLR family member NLRC5 is a transcriptional regulator of MHC class I genes*, PNAS: https://pubmed.ncbi.nlm.nih.gov/20639463/ ; full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC2922274/
- Biswas et al. (2012), *NLRC5 cooperates with the RFX transcription factor complex to induce MHC class I gene expression*: https://pubmed.ncbi.nlm.nih.gov/22490869/
- Robbins et al. (2012), *Regulation of class I major histocompatibility complex by NLR proteins*: https://pubmed.ncbi.nlm.nih.gov/22645137/
- GEO GSE173337: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE173337
- GO:0034340: https://amigo.geneontology.org/amigo/term/GO%3A0034340

## Reproducibility

Run `molitor_gpr18_nlrc5_mhc_ifn_sensitivity.py` in a directory containing `GSE173337_norm_count.txt.gz`, `GSE173337_batch_corrected.txt.gz`, `GSE173337_sample_manifest.csv` and `MOLITOR_GO0034340.csv`. The script writes the 12-model sensitivity table, module-driver table and leave-one-MHC-gene-out table.
