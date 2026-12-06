# GPR18-associated transcriptional patterns in public microglia RNA-seq datasets identify NLRC5 as a candidate for further study

Marcel Molitor — MOLITOR Research — 6 December 2026

DRAFT v0.2.7 — not peer reviewed; not yet approved for deposit. Proposed manuscript license: CC BY 4.0.

## Abstract

We explored GPR18-associated transcriptional variation in public mouse and human microglia RNA-seq datasets. In the discovery dataset GSE173337 (27 samples), NLRC5 and Aars were the only two of 15,936 annotated targets meeting BH q<0.05 in both preprocessing representations. In the independent mouse dataset GSE90046 (21 samples), the planned six-cell genotype-by-treatment model showed positive GPR18–Nlrc5 correlation (r=0.522) but did not pass the two-target BH threshold (q=0.076). After adjustment for raw library size and detected-gene count, the association increased (r=0.753; q=0.00372 within the two-target model; q=0.0144 across 12 model-target tests). It remained positive after one or two expression PCs were added. Aars1 was not robust. In GSE173337, the GPR18–NLRC5 association remained positive after adjustment for a broad 77-gene GO:0034340 proxy (r=0.615/0.677 with additional GPR65 adjustment) and a compact six-gene interferon proxy (r=0.740/0.773). The six-gene panel is nested within the broad set and the two proxies are not independent. An exploratory genotype-slope interaction was directionally weaker in CB2−/− samples but did not pass the declared BH threshold. In the human dataset GSE249315 (398 samples), the initial GPR18–NLRC5 association (r=0.345) was sensitive to additional QC/global-expression adjustment. Human inference also remains provisional because 69 parsed donor prefixes have not been reconciled with 67 reported donors. These secondary analyses identify NLRC5 as a candidate for further study, not an established GPR18 target or evidence of CB2-dependent regulation.

## External mouse QC sensitivity

The uploaded GSE90046_RAW.tar archive contained 21 per-sample count tables with numeric NCBI Gene IDs. Gpr18 (110168), Nlrc5 (434341), and Aars1 (234734) mappings were checked against NCBI Gene. Nineteen blank-ID/blank-count rows were removed; 16,205 valid numeric gene IDs remained. Counts were converted to log2(CPM+1). GEO metadata define six genotype-by-treatment cells: LysMCre-C/EBPβfl/fl versus C/EBPβfl/fl, each under vehicle, LPS, or LPS+IFNγ. QC sensitivity models additionally included standardized log10 raw library total and detected-gene count. PCA sensitivity used the top 2,000 residual-variance genes after six-cell and QC adjustment, excluding Gpr18, Nlrc5, and Aars1; one or two PCs were added. Approximate partial-correlation t tests were used. BH was applied within each two-target model and across all 12 model-target tests as a sensitivity analysis.

| Model | df | GPR18–NLRC5 r | p | pairwise BH q | across-12 BH q | GPR18–AARS1 r | p |
|---|---:|---:|---:|---:|---:|---:|---:|
| Six genotype-treatment cells | 14 | 0.522 | 0.0382 | 0.0764 | 0.0764 | -0.335 | 0.2045 |
| + library size + detected genes | 12 | 0.753 | 0.00186 | 0.00372 | 0.0144 | -0.419 | 0.1357 |
| + QC + PC1 | 11 | 0.759 | 0.00263 | 0.00526 | 0.0144 | -0.085 | 0.7837 |
| + QC + PC1 + PC2 | 10 | 0.764 | 0.00383 | 0.00765 | 0.0144 | -0.133 | 0.6806 |

The planned six-cell model alone did not pass its two-target BH threshold. The positive NLRC5 association strengthened after these particular QC adjustments and remained significant under the 12-test BH sensitivity. AARS1 was not supported. The suffix-block models are exploratory because GEO does not verify repeated suffixes as paired biological units.

## Interferon-proxy sensitivity in GSE173337

The broad GO:0034340 source list contained 78 genes; NLRC5 was removed before constructing a 77-gene proxy. GPR18 and GPR65 were not members of the source list. A compact six-gene proxy (IRF7, ISG15, IFIT1, IFIT3, MX1, OAS1A), transferred from the human analysis, was also tested. These six genes are a subset of the broad proxy, so the two proxy definitions overlap and are not independent. Genes were centered within the eight genotype-by-treatment cells and standardized before averaging. GPR18 and NLRC5 were residualized against each proxy, optionally also against GPR65. Approximate tests used 17 or 16 residual degrees of freedom; BH was applied across eight proxy/model/matrix tests.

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

The compact proxy correlated modestly with GPR18 (r=0.275/0.352) and NLRC5 (r=0.101/0.274), whereas the broad proxy correlated more strongly with both (GPR18 r=0.616/0.625; NLRC5 r=0.578/0.576). Leave-one-sample-out partial correlations were positive for all 27 exclusions in every model. Leave-one-gene-out compact-proxy tests retained positive correlations; with GPR65 adjustment, ranges were 0.721–0.754 and 0.758–0.779 in the two matrices.

This indicates that the GPR18–NLRC5 coexpression signal was not removed by these particular interferon-proxy adjustments. It does not establish independence from all interferon biology, causal mediation, direct receptor regulation or GPR18 function. Proxy adjustment is not causal mediation; the compact set is nested within the broad set; the sample size is small; and the two matrices are alternate representations of one experiment.

The detailed audit, reproducibility script and sensitivity tables are available at `gpr18-nlrc5-interferon-proxy-sensitivity.md` in this research-notes directory.

## CB2-genotype interaction of the GPR18–NLRC5 slope

GSE173337 includes WT and CB2−/− primary microglia under control, LPS/IFNγ, Poly(I:C) and CpG conditions. To test whether the within-cell GPR18–NLRC5 association differed by CB2 genotype, expression was centered within the eight genotype-by-treatment cells. Nested linear models included cell intercepts and a common GPR18 slope; interaction models added GPR18-by-genotype, GPR18-by-treatment or GPR18-by-cell terms. Separate sensitivity models added the broad 77-gene GO:0034340 proxy or the compact six-gene IFN proxy, optionally also GPR65.

In the unadjusted genotype-interaction models, the WT slope was 0.946 (batch-corrected) and 0.749 (log-normalized), while the estimated CB2−/− minus WT slope differences were -0.568 (p=0.0386; BH q=0.1157 across six base tests) and -0.570 (p=0.0187; q=0.1123), respectively. The direction therefore suggested a weaker association in CB2−/− samples, but neither test passed the declared BH threshold. Proxy-adjusted genotype interactions remained negative, with q=0.0663 across eight sensitivity tests, also above 0.05. There was no evidence of slope heterogeneity by treatment (p=0.799/0.426) or across all eight cells (p=0.249/0.336).

This is an exploratory signal, not confirmation of CB2-dependent regulation. The sample size is 27, per-cell sample counts are small, and the two matrices are alternate representations of one experiment. The original study reports broader attenuation of TLR-mediated transcriptional responses after CB2 deletion, but that context does not independently validate this particular gene-pair interaction. Direct GPR18 perturbation and independent replication remain necessary.

Detailed methods and results are available in `gpr18-nlrc5-cb2-genotype-interaction.md`.

## Joint type-I-interferon and MHC-I module sensitivity

A separate 10-gene MHC-I antigen-processing module (B2m, H2-K1, H2-D1, Tap1, Tap2, Tapbp, Psmb8, Psmb9, Psmb10 and Erap1) was tested alongside the broad 77-gene GO:0034340 type-I-IFN proxy. The MHC-I set did not overlap the GO proxy and did not include NLRC5. Expression was centered within the eight genotype-by-agent cells and standardized by gene. GPR18 and NLRC5 were residualized against cell indicators and the specified module scores; GPR65 was added in the most conservative model.

The partial GPR18–NLRC5 correlation remained positive after joint adjustment for the broad type-I-IFN proxy, MHC-I module and GPR65 (r=0.677, BH q=0.000116 in the batch-corrected matrix; r=0.657, q=0.000196 in the log-normalized matrix; BH family of 12 model-by-matrix sensitivity tests). Leave-one-MHC-gene-out analyses remained positive (r range 0.652–0.690 and 0.645–0.666, respectively). The 10-gene MHC-I score itself showed little within-cell correlation with NLRC5 (r=-0.042 and 0.049). This is a descriptive observation in a small dataset, not evidence against NLRC5's established MHC-I transcriptional role.

NLRC5 has been experimentally described as a transcriptional regulator of MHC-I genes and related antigen-processing components. These external mechanistic studies support biological plausibility for examining the module, but do not establish a GPR18-to-NLRC5 pathway in microglia. The observed GPR18–NLRC5 association contains information not captured by these particular IFN and MHC-I scores; it does not prove direct regulation, MHC-I functional output, causal CB2 effects, or independence from all inflammatory pathways. The 27 samples and two alternate matrices do not provide independent replication.

Detailed methods, sources and results are available in `gpr18-nlrc5-mhc-ifn-module-sensitivity.md`.

## Type-II-interferon (IFN-γ) proxy sensitivity

Because GSE173337 includes LPS/IFN-γ-treated samples, we additionally controlled the mouse MSigDB GOBP_RESPONSE_TO_TYPE_II_INTERFERON set (GO:0034341; 148 source symbols, version 2026.2.Mm). 137 symbols had unique protein-coding mappings in the expression matrix; after excluding NLRC5, GPR18 and GPR65, the score contained 136 genes. Eleven source symbols were not represented uniquely. The type-II set overlapped the type-I GO:0034340 source list at 14 genes, including NLRC5, which was excluded from both proxies. The type-I and type-II scores were correlated (r=0.840 batch-corrected; r=0.570 log-normalized), so they are not independent.

After adjustment for both interferon proxies, the GPR18–NLRC5 partial correlation was 0.714 (batch-corrected) and 0.745 (log-normalized). In the combined model including both proxies, the 10-gene MHC-I module and GPR65, the partial correlations were 0.687 (BH q=0.000104 across 18 model-by-matrix tests) and 0.657 (q=0.000233). Leave-one-sample-out estimates for this combined model remained positive across all 27 omissions (ranges 0.535–0.822 and 0.542–0.743).

This does not show that GPR18 is independent of IFN-γ signaling. The two interferon gene sets overlap and are correlated; the IFN-γ proxy's correlation with GPR18 differed markedly between matrix representations. Gene-set scores are annotation-based expression proxies, not direct measurements of STAT1 activation or pathway activity. The analysis remains exploratory and uses the same 27 samples.

Full source list, mapping, results and code are in `gpr18-nlrc5-ifng-proxy-sensitivity.md`.

## Individual IFN-γ candidate-gene sensitivity

We next tested whether selected individual IFN-γ pathway genes accounted for the residual GPR18–NLRC5 association after adjustment for the type-I proxy, type-II proxy, MHC-I module and GPR65. Each candidate was removed from any interferon proxy containing it before being added as a separate covariate, to avoid direct double-counting. The 12 candidates were STAT1, IRF1, CIITA, GBP2, GBP4, GBP5, IFNGR1, IFNGR2, JAK1, JAK2, IRF8 and TYK2. Across 24 candidate-by-matrix tests, BH q-values ranged from 0.000022 to 0.001254; all candidate-adjusted partial correlations remained positive.

STAT1 and CIITA yielded the largest attenuation in the batch-corrected representation (r=0.594 and 0.588). CIITA also yielded the largest attenuation in the log-normalized representation (r=0.604), whereas STAT1 had little additional effect there (r=0.657). IRF1 adjustment increased the residual association in both matrices. This preprocessing dependence does not support ranking a single gene as a mediator or driver. Removing each individual gene from the type-I or type-II proxy also left the GPR18–NLRC5 association positive in all 213 leave-one-gene-out analyses.

These are exploratory covariate sensitivity tests, not mediation or causal analyses. The two matrices represent the same 27 samples, and the small sample size, correlated gene modules and preprocessing dependence limit inference. Direct perturbation and independent replication are needed.

Full methods and tables are available in `gpr18-nlrc5-ifng-single-gene-sensitivity.md`.

## LPS/IFN-γ response contrasts by genotype

An exploratory 2×2 model compared unstimulated and LPS/IFN-γ samples in the WT and CB2−/− groups. The manifest subset is unbalanced (WT untreated n=6, WT LPS/IFN-γ n=3, CB2−/− untreated n=3, CB2−/− LPS/IFN-γ n=3), and strain background is confounded with genotype (C57BL/6J versus B6.Cg-Cnr2tm1Zim). The interaction therefore cannot be uniquely attributed to CB2 loss.

For GPR18, the interaction estimate was negative in both matrices, but passed BH correction across 30 gene-by-matrix tests only in the batch-corrected representation (q=0.0278); the log-normalized result did not (q=0.1101). For NLRC5, the interaction was not significant in either representation (q=0.1744 and 0.2357). Several IFN-response candidates (STAT1, GBP2/4/5, JAK2 and IRF8) showed stronger interactions in both matrices, while IFNGR1 showed an interaction in the opposite direction. This supports a broad difference in the LPS/IFN-γ transcriptional response in this sample subset, but not a CB2-specific causal claim.

These response contrasts are distinct from the within-cell GPR18–NLRC5 coexpression analyses. The small, unbalanced design and strain confounding preclude a causal genotype interpretation. A matched-background littermate experiment with balanced groups and separate IFN-γ and TLR conditions is needed.

Detailed results and code are in `gpr18-nlrc5-lps-ifng-genotype-response.md`.

## Independent CB2-microglia context dataset: GSE252964

An independent study, GSE252964, provides sorted WT and CB2R−/− microglia scRNA-seq in a GVHD model. Moe et al. (JCI, 2024; DOI 10.1172/JCI175205) report higher WT-associated TNF/chemokine programs and higher CB2R−/−-associated IFN-γ-response genes including Gbp5, Gbp8 and Iigp1. This is important external context for the hypothesis that CB2 effects vary by inflammatory state and experimental model.

This dataset is not yet an independent inferential replication of the GPR18–NLRC5 result. The publication states that sorted microglia were obtained from pooled brains (n=5 mice/group), while GEO provides one WT and one CB2R−/− microglia library. The publicly listed matrices therefore do not expose separate animal-level replicates. Cell-level comparisons may be described as exploratory distributions, but treating individual cells as independent animals would be pseudoreplication. No new Gpr18 or Nlrc5 expression result is claimed from these matrices in this version.

The original paper reports the named IFN-γ-associated genes Gbp5, Gbp8 and Iigp1 in CB2R−/− microglia and WT-associated Ccl3, Ccl4 and Tnf. It does not, in the material assessed here, establish a GPR18–NLRC5 relationship. Full dataset triage and limitations are documented in `independent-cb2-microglia-dataset-assessment.md`.

GSE247268 is an additional context dataset for CB2 expression in mouse brain and microglial inflammatory states, but it is not a CB2-knockout replication of the GPR18–NLRC5 hypothesis.

## Published Supplemental Table 4: NLRC5, GPR18 and lysosomal-associated transcripts

A structured extraction of Moe et al. (JCI 2024) Supplemental Table 4, “Differentially Regulated Genes in WT versus CB2R−/− GVHD Microglia,” identifies a statistically adjusted NLRC5 difference: avg_log2FC = −0.17247, p_adj = 3.61×10⁻⁷. The table direction is WT versus CB2R−/−; positive values for Ccl3, Ccl4 and Tnf agree with the article's statement that these are WT-enriched. Accordingly, the negative NLRC5 value indicates higher expression in CB2R−/− cells. However, the effect size is below the authors' |log2FC| >0.2 cutoff used for the 60-gene main DEG subset.

Gpr18 is not differentially expressed in the same table (avg_log2FC = −0.01478, p_adj = 1). Thus this study does not support describing GPR18 as a CB2-loss-responsive transcript, and it does not demonstrate a GPR18–NLRC5 regulatory relationship.

Several lysosomal/endolysosomal-associated transcripts are WT-enriched: Ctsd (avg_log2FC +0.21653, p_adj 5.81×10⁻¹⁸) and Cd63 (+0.24406, p_adj 8.03×10⁻¹⁰) pass the stated |log2FC| >0.2 and p_adj <0.01 thresholds. Hexb, Ctsl, Lamp1, Npc2 and Laptm5 also have p_adj <0.01 but effect sizes below 0.2; Atp6v0c has p_adj 0.01553 and does not meet the adjusted-P threshold. This suggests changes in selected lysosome-associated transcripts, not proof of a global lysosomal program or altered lysosomal function.

The source study pooled cells from five mice per sample, with one WT and one CB2R−/− library. Its cell-level adjusted P values are not animal-level replicated inference. These extracted values come from the published supplement; MOLITOR has not independently recomputed them from raw matrices. Full extraction and limitations are documented in `gse252964-table4-gpr18-nlrc5-lysosome-extraction.md`.

## Cross-study synthesis: NLRC5, GPR18 and the autophagy–lysosome axis

Two recent studies provide new mechanistic context. Xu et al. (Journal of Neuroinflammation, 2025; DOI 10.1186/s12974-025-03585-2) report that microglial NLRC5 contributes to lysosomal dysfunction and impaired autophagic flux after ischemic/OGD-R stress; NLRC5 loss/knockdown improved lysosomal acidification and autophagic-flux readouts, with an ISG15-dependent mechanism. This supports NLRC5 as a candidate regulator of microglial lysosomal biology, but does not establish a CB2-dependent mechanism.

Mena et al. (PNAS, 2026; DOI 10.1073/pnas.2612173123) report that GPR18 is induced in macrophages by LPS, TLR ligands and IFN-γ, with NF-κB p65 and IRF1 implicated in stimulus-dependent induction. Myeloid Gpr18 deficiency alters resolution-phase macrophage phenotypes and reduces selected lysosome/phagocytosis-associated transcripts, including Ctsd, Atp6v1c1 and Cd68. This is macrophage/peritonitis evidence, not direct microglia evidence. The authors deposited sorted resolution-phase macrophage bulk RNA-seq as GSE319753 (n=3 per genotype in the reported RNA-seq comparison).

Together with the Moe et al. 2024 GVHD microglia supplement extraction (higher NLRC5 and selected lysosome-associated transcripts in different genotype directions; no GPR18 differential-expression signal), these studies motivate a context-dependent working model. They do not establish a linear CB2→GPR18→NLRC5 pathway. GSE319753 is the next cross-myeloid validation dataset; results must be interpreted as macrophage evidence rather than microglial replication.

The detailed synthesis, predeclared genes, falsifiable predictions and proposed factorial perturbation/rescue experiment are in `cross-study-cb2-nlrc5-gpr18-lysosome-synthesis.md`.

## Directional comparison of NLRC5 and GPR18 effects on lysosome-associated genes

The cross-study comparison suggests potentially distinct directions of regulation rather than one demonstrated linear pathway. In the Moe et al. (2024) GVHD microglia supplement, NLRC5 is higher in CB2R−/− cells while CTSD and CD63 are WT-enriched; GPR18 is not differentially expressed. In Xu et al. (2025), NLRC5 loss increased Ctsd and other lysosomal hydrolase transcripts and improved lysosomal/autophagic readouts in an ischemia/OGD-R model. This direction is compatible with an inverse NLRC5–CTSD relationship in the GVHD table, but does not establish a shared mechanism. In Mena et al. (2026), myeloid Gpr18 deficiency reduced Ctsd and selected lysosome/phagocytosis-associated transcripts during macrophage resolution, suggesting that GPR18 may support this program in that context.

A cautious working model is therefore that NLRC5 and GPR18 may exert distinct, potentially opposing or state-dependent influences on lysosome-associated programs: NLRC5 may restrain selected lysosomal functions in an ischemic microglia context, while GPR18 may support lysosome/phagocytosis-associated gene expression during macrophage resolution. The CB2-deficient GVHD microglia observation is consistent with higher NLRC5 and lower selected lysosomal transcripts, but GPR18 abundance is unchanged. No direct CB2–GPR18–NLRC5 interaction has been demonstrated. These cross-study directions are hypothesis-generating only because cell types, disease models, time points and experimental designs differ.

## GSE319753 source-level gene audit

The 2026 GPR18 macrophage study reports bulk 3′ RNA-seq of sorted CD11b^hi F4/80^int peritoneal macrophages at 24 h after zymosan-induced peritonitis, comparing myeloid Gpr18-deficient mice with floxed controls (n=3 per genotype). The paper reports 141 genes decreased and 119 increased in Gpr18-deficient resolution-phase macrophages (FDR<0.05).

The decreased cluster includes lysosome/phagocytosis-associated Ctsd, Atp6v1c1 and Cd68, as well as Nr1h3, Pparg, Egr2, Igf1 and Gdf15. The authors validated Gpnmb, Nr1h3, Igf1, Gdf15, Kdr, Pparg and Egr2 by RT-qPCR. The increased cluster includes inflammatory/IFN-associated Gbp2, Gbp3, Stat2 and Ifi47. In naïve BMDM, Gpr18 deficiency did not alter Pparg, Egr2, Nr1h3 or Gpnmb; RvD2 stimulation increased Nr1h3, Igf1 and Gpnmb. These source-paper results support a stimulus- and state-dependent role for GPR18 in macrophage resolution programs.

GSE319753 is a cross-myeloid validation dataset, not microglia or CB2 perturbation. Although the paper identifies the GEO accession and n=3/genotype, the processed count matrix and sample-level metadata were not retrieved for independent re-analysis in this session. No new MOLITOR log2 fold changes, p-values or pathway enrichments are claimed. The predeclared panel and source-derived directions are documented in `gse319753-source-gene-audit.md` and `MOLITOR_GSE319753_predeclared_gene_panel.csv`.

## Mechanistic NLRC5–ISG15–lysosome axis

Xu et al. (Journal of Neuroinflammation, 2025; DOI 10.1186/s12974-025-03585-2) provide mechanistic evidence in ischemia/OGD-R microglia that NLRC5 binds ISG15 through its CARD domain and protects ISG15 from autophagy–lysosome-mediated degradation. Nlrc5 deletion accelerated ISG15 degradation; chloroquine and bafilomycin, but not MG132, reversed the ISG15 reduction. Nlrc5 deletion restored lysosomal acidification, mature CTSB/CTSD and autophagic clearance readouts, while Isg15 deletion abolished NLRC5-overexpression effects on mature cathepsins and inflammatory readouts. The study distinguishes lysosomal clearance from autophagosome formation and supports an NLRC5→ISG15 stabilization→lysosomal dysfunction mechanism in its ischemia/OGD-R model.

This strengthens the biological rationale for our GSE252964 observation of higher Nlrc5 transcript in CB2R−/−-labelled GVHD microglia, alongside WT-enriched Ctsd/Cd63. However, the Moe et al. dataset does not measure ISG15 protein stability, lysosomal pH, mature cathepsins or autophagic flux, and its genotype groups are pooled. It is compatible with the Xu mechanism but is not a mechanistic replication. No CB2→NLRC5 or GPR18→NLRC5 causal edge has been demonstrated.

The GPR18 macrophage study suggests a separate resolution-associated arm: myeloid Gpr18 deficiency reduces selected lysosome/phagocytosis-associated transcripts during inflammatory resolution. A cautious model is that NLRC5–ISG15 may impair lysosomal clearance in an ischemic microglia context, whereas GPR18 may support selected lysosome/phagocytosis programs in resolving macrophages. Whether these arms interact, and whether CB2 modifies either, remains unknown. Full mechanistic evidence, predictions and experiment design are in `nlrc5-isg15-lysosome-mechanism-deep-dive.md`.

## GSE173337 transcript-level test of the NLRC5–ISG15 hypothesis

An exploratory re-analysis of the supplied GEO normalized-count matrix (log2(normalized count+1), OLS genotype×stimulus model) tested a predeclared 20-gene panel in WT and CB2−/− primary microglia, unstimulated versus combined LPS/IFN-γ. ISG15 showed a robust negative genotype×stimulus interaction (estimate −2.664 log2 units; 95% CI −3.328 to −2.000; P=2.53×10⁻⁶; BH q=3.40×10⁻⁵). The result persisted after excluding three additional WT unstimulated samples to create n=3/group (estimate −2.644; 95% CI −3.153 to −2.136; P=2.16×10⁻⁶; BH q=4.31×10⁻⁵). In the balanced subset, mean log2 ISG15 was 7.966 in WT unstimulated, 10.793 in CB2−/− unstimulated, 13.229 in WT LPS/IFN-γ and 13.412 in CB2−/− LPS/IFN-γ. Thus the interaction reflects higher knockout-labelled baseline expression and a smaller additional induction, with stimulated values converging; it does not mean lower absolute ISG15 in stimulated knockout samples.

NLRC5 did not show a significant genotype×stimulus interaction (full subset estimate −0.649; 95% CI −1.728 to +0.429; P=0.212; BH q=0.223; balanced subset estimate −0.294; P=0.407). The pooled NLRC5–ISG15 correlation across all samples is confounded by group/stimulus structure and is not evidence of within-state co-regulation. Within the LPS/IFN-γ samples the correlation was negative (Pearson r=−0.809; P=0.051), but n=6 is too small for a stable conclusion.

Selected lysosome-associated transcripts Cd63 and Npc2 showed genotype×stimulus interactions that persisted in the balanced sensitivity; Ctsd and Ctsc also showed interactions, while Lamp1 did not. The direction is not uniform across the lysosomal panel. This argues against describing a single coherent lysosomal response module from these data.

These analyses use normalized counts transformed to log2(count+1) and ordinary least squares, not raw integer counts with DESeq2/edgeR. P values are exploratory. Genotype is confounded with strain background (C57BL/6J versus B6.Cg-Cnr2tm1Zim), and the combined LPS/IFN-γ condition cannot separate the individual stimulus effects. The findings do not establish that CB2 regulates NLRC5 or the NLRC5–ISG15 protein mechanism demonstrated by Xu et al. (2025). Full results, 20-gene BH correction, balanced sensitivity and code are in `nlrc5-isg15-gse173337-analysis.md`.

## Statistical design clarification for the GSE173337 LPS/IFN-γ analysis

The source-reported design contains WT unstimulated n=6, CB2−/− unstimulated n=3, WT LPS/IFN-γ n=3 and CB2−/− LPS/IFN-γ n=3. The primary analysis should retain all 15 samples. A prior n=3/group sensitivity removed three valid WT unstimulated samples (2186–2188) solely to balance cell sizes; this is a secondary diagnostic only, not a preferred design or independent replication. It reduces precision and changes sample composition.

The all-sample OLS interaction estimate for Isg15 is −2.664 log2 units (95% CI −3.328 to −2.000; P=2.53×10⁻⁶; BH q=3.40×10⁻⁵ across the 20-gene panel). Nlrc5 is not significant (estimate −0.649; 95% CI −1.728 to +0.429; P=0.212; BH q=0.223). Formal inference should be strengthened by residual/variance diagnostics, heteroskedasticity-robust standard errors and, where possible, a raw-count negative-binomial model. Genotype remains confounded with strain background (C57BL/6J versus B6.Cg-Cnr2tm1Zim), and combined LPS/IFN-γ cannot separate the individual stimulus effects. The findings remain exploratory and cannot establish a causal CB2 effect. Full design note: `gse173337-unbalanced-design-statistical-note.md`.

## Human analysis and limitations

The initial human GPR18–NLRC5 association was sensitive to additional QC/global-expression adjustment and should not be described as robust cross-species validation. Human sample metadata remain provisional because 69 parsed donor prefixes have not been reconciled with 67 reported donors. The selected LPS-versus-IFNγ contrast was sensitive to IFN-proxy adjustment.

NLRC5 is a candidate for further study, not an established GPR18 target. Correlation does not establish direct regulation, receptor causality, or CB2 dependence. GSE90046 perturbs C/EBPβ, not GPR18 or CB2. Its sample size is small (n=21); raw library size and detected-gene count are QC proxies; PCs may capture biological as well as technical variation; and PC models have only 10–11 residual degrees of freedom. The studies differ in preprocessing, perturbations, sample composition and adjustment; no pooled meta-analytic effect is estimated. Independent functional validation remains necessary.

## Data and code availability

Original data: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE173337 ; https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE90046 ; https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE249315 . The GSE90046 quality audit and reproducible script are available in the same research-notes directory. Original matrices are not redistributed. Code licensing is not yet finalized. No Zenodo DOI has been minted for this draft.
