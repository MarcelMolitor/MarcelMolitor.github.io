# GSE319753 source-level gene audit and analysis readiness

**MOLITOR Research · 6 December 2026 · source extraction; raw matrix not yet analyzed**

## Dataset and biological design

The source paper, “Transcriptional regulation and function of GPR18 in macrophage subtype specification” (2026), deposits bulk 3′ RNA-seq of sorted CD11b^hi F4/80^int peritoneal macrophages at 24 h after zymosan-induced peritonitis. The comparison is myeloid Gpr18-deficient hGPR18^fl/fl Lyz2^Cre mice versus hGPR18^fl/fl floxed controls. The figure legend reports n=3 per genotype for RNA-seq. GEO accession: GSE319753.

This is a cross-myeloid validation of GPR18-associated macrophage programs, not a microglial dataset and not a direct CB2 perturbation.

## What the paper directly reports

The paper reports 141 genes decreased and 119 increased in Gpr18-deficient resolution-phase macrophages (differential-expression heatmap clusters; FDR<0.05).

### Cluster 1: lower in Gpr18-deficient macrophages

The paper explicitly names genes involved in lipid processing/metabolism, lysosome function and phagocytosis:
Ctsd, Fabp4, Nr1h3, Pparg, Cd300lf, Rilpl2, Abcg1, Lpl, Acot7, Atp6v1c1, Cd68 and Slc16a10, among others.

It also names tissue-repair / alternative macrophage-polarization genes:
Kdr, Egr2, Igf1, Cd200r4, Gdf3, Gdf15, Spp1, Clec4d, Tgm2, Kcnn4 and Gpnmb.

The authors validated a subset by RT-qPCR: Gpnmb, Nr1h3, Igf1, Gdf15, Kdr, Pparg and Egr2. The paper does not list Ctsd or Atp6v1c1 among the RT-qPCR-validated subset in this experiment.

### Cluster 2: higher in Gpr18-deficient macrophages

The paper names genes associated with inflammatory, TLR/NF-κB and IFN signaling:
Tlr5, Akap13, Wee1, Wdfy1, Ifi47, Fcna, Epha2, Ltc4s, Ccl8, Gbp3, Gbp2, Fcgrt, Stat2, Hspa8 and Tcf4.

It also reports a subset of genes associated with resident / alternatively activated / tumor-associated macrophage states, including Irf4, Lyz1, Lyve1, Cd163, C1qa, Cfh, Ednrb, Pf4, Dnaja1 and Mrc1.

### Stimulus dependence

In naïve BMDM, Gpr18 deficiency did not alter Pparg, Egr2, Nr1h3 or Gpnmb expression. In BMDM, the GPR18 ligand RvD2 increased Nr1h3, Igf1 and Gpnmb, but not Egr2 or Pparg. This supports context dependence: the phenotype is more evident in inflammatory resolution-phase macrophages than in naïve BMDM.

## Predeclared MOLITOR target panel

| Module | Genes | Why inspect |
|---|---|---|
| Lysosome / phagocytosis | Ctsd, Atp6v1c1, Cd68, Gpnmb | Directly named in source paper |
| Lipid / resolution | Nr1h3, Pparg, Egr2, Igf1, Gdf15 | Source-paper validated subset |
| IFN / inflammatory | Gbp2, Gbp3, Stat2, Ifi47, Tlr5, Ccl8 | Named as increased in knockout |
| Antigen presentation bridge | Nlrc5, Ciita, B2m, Tap1, H2-K1 | MOLITOR hypothesis; not asserted as source-paper findings |
| ECS bridge | Gpr18, Cnr2 | Check target expression and assay coverage; not infer differential expression without data |

## Interpretation for the CB2–NLRC5–GPR18 hypothesis

The source paper supports a specific, falsifiable observation: myeloid Gpr18 deficiency during the resolution phase is associated with reduced expression of selected lysosome/phagocytosis/lipid-resolution genes and increased expression of selected inflammatory/IFN-associated genes. It does not show that GPR18 regulates NLRC5, CNR2, or microglial lysosomal function.

This is directionally consistent with a role for GPR18 in maintaining a reparative/resolution-associated macrophage program. It is not evidence that GPR18 is a direct lysosome regulator, nor does the RNA-seq alone establish lysosomal function.

The paper's RT-qPCR subset validates several resolution genes, but not every lysosomal gene in the RNA-seq list. The most direct next RNA-seq checks are Ctsd, Atp6v1c1 and Cd68, while Gpnmb, Nr1h3, Igf1, Gdf15, Pparg and Egr2 are source-paper qPCR-supported.

## Analysis readiness and reproducibility boundary

The article identifies GSE319753 and reports n=3/genotype, but in this work session the GEO series/sample file listing and processed count matrix were not successfully retrieved. Therefore no MOLITOR-computed log2 fold changes, p-values, confidence intervals, PCA, or pathway enrichment are claimed. The values above are source-paper textual findings, not new differential-expression calculations.

Before running DESeq2/edgeR:
1. Download the GEO supplementary processed count matrix and sample metadata (or raw FASTQ/SRA runs).
2. Verify there are six independent library columns and that each is one biological sample; confirm genotype, sex, batch and library pairing from GSM records.
3. Confirm integer raw counts. Do not feed TPM/CPM/FPKM into DESeq2.
4. Fit a two-group model only if no confounded batch term is present; with n=3/group avoid overfitting.
5. Report log2FC, standard error, confidence interval, raw P and BH-adjusted P for predeclared genes, and genome-wide DE results.
6. Treat GSE319753 as macrophage cross-validation, not microglia replication.

## Source

Mena et al. 2026, “Transcriptional regulation and function of GPR18 in macrophage subtype specification,” including Figure 5 and its legend, Dataset S2, and GEO data availability statement:
https://pmc.ncbi.nlm.nih.gov/articles/PMC13660429/
GEO: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE319753
