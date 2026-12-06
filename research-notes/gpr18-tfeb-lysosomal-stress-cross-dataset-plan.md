# MOL-GPR18-004 — testing the GPR18 / lysosomal-stress / MITF–TFE connection

**MOLITOR Research · 6 December 2026**  
**Status:** cross-study hypothesis and analysis plan; no new reanalysis of the Balak et al. GEO series has yet been performed.

## Rationale

Two recent lines of evidence create a testable connection:

1. Mena et al. (2026, PNAS; DOI 10.1073/pnas.2612173123) report that inflammatory stimuli including IFNγ and multiple TLR ligands induce Gpr18 in murine bone-marrow-derived macrophages. NF-κB p65 and IRF1 contribute to stimulus-dependent induction. Myeloid Gpr18 deficiency alters resolution-phase macrophage transcriptomes, including genes related to lipid metabolism, lysosomal biogenesis and solute transport. The study is in macrophages, not a direct microglia validation.
2. Balak et al. (2026, Immunity; DOI 10.1016/j.immuni.2026.07.008) report that SGSH deficiency causes a pronounced microglial lysosomal-stress response. MITF/TFE-family factors, cooperating with AP-1/ATF, C/EBP and PU.1/ETS, drive context-dependent transcriptional and epigenetic programs. Related features were observed in mouse neurodegeneration models and human Alzheimer’s disease microglia.

Together these studies motivate testing whether GPR18-associated myeloid state transitions intersect with lysosomal-stress transcriptional programs. They do not establish a direct GPR18→MITF/TFE pathway.

## Working hypothesis MOL-GPR18-004

**GPR18-associated myeloid state transitions may intersect with MITF/TFE-linked lysosomal adaptation, with the direction and magnitude depending on inflammatory stimulus, resolution phase and degree of lysosomal stress.**

For microglia, this remains a cross-study hypothesis until directly tested in microglial data or perturbation experiments.

## Public datasets and verified assay mapping

The four GEO accessions are **not interchangeable**. Individual GEO records identify the assays as follows:

- **GSE278447 — ATAC-seq** (chromatin accessibility; not bulk RNA-seq).
- **GSE278448 — ChIP-seq** (MITF/TFEB/TFE3 and related chromatin occupancy; verify individual sample targets in metadata).
- **GSE278449 — bulk RNA-seq** of sorted WT and Sgsh−/− microglia across 3 weeks, 4 months and 8 months. The GEO record lists processed raw/normalized count-style tables and TPM tables, as well as raw SRA data.
- **GSE278451 — scRNA-seq / snRNA-seq** (single-cell and single-nucleus expression datasets).

The paper reports biological sample sizes for the sorted-microglia bulk RNA-seq as n=3,4,2,2,4,7 across 3wk WT, 3wk Sgsh−/−, 4mo WT, 4mo Sgsh−/−, 8mo WT, 8mo Sgsh−/−, respectively. These small group sizes require cautious inference, especially at 4 months.

**Dataset-selection correction:** the bulk expression analysis must use **GSE278449**, not GSE278447. GSE278447 is the ATAC-seq series. This correction supersedes the earlier accession mapping in the first draft of this plan.

## Prespecified analysis

### A. Build gene sets before inspecting overlap

1. GPR18-associated candidate set from the archived GSE173337 global screen, retaining effect sizes and q-values and excluding genes that do not meet prespecified evidence criteria.
2. MITF/TFE lysosomal-stress program from Balak et al.'s reported upregulated and downregulated microglial genes / supplement.
3. Independent lysosomal functional categories: lysosome, phagosome, autophagy, endosomal trafficking, lysosomal ion transport, and CLEAR-network genes. Do not select only genes that overlap the GPR18 candidates.

### B. Analyze GSE278449 (bulk RNA-seq)

- Retrieve GEO sample metadata and raw/processed expression files.
- Confirm sample-level animal identity, age, genotype, sex, batch and tissue/cell sorting.
- Use raw integer counts for DESeq2 where available; do not use TPM as DESeq2 input.
- Model genotype, age and their interaction if estimable; treat age as categorical initially.
- Report each age-specific KO-vs-WT contrast and the genotype-by-age interaction.
- Use animal as the experimental unit; nuclei/cells are not independent biological replicates.
- Test prespecified gene sets with a suitable ranked enrichment method and control FDR across the defined gene-set family.

### C. Cross-study overlap

Compare the GSE173337 GPR18-associated genes with the GSE278449 Sgsh-deficiency bulk microglial response. Use ortholog- and annotation-consistent identifiers. Report overlap size, odds ratio, confidence interval and Fisher exact p-value, then BH-adjust across the prespecified gene-set comparisons. Also test signed enrichment using ranked statistics rather than relying only on thresholded DEG lists.

A positive overlap would indicate shared transcriptional themes across distinct models, not that GPR18 causes lysosomal stress. A negative result would constrain the proposed connection.

### D. Cell-state and regulatory specificity

- In GSE278451, assess whether Gpr18 is detected in microglia and whether its expression tracks a prespecified lysosomal-stress module across microglial states.
- If single-cell data are used, aggregate to animal-level pseudobulk for inference; do not treat cells as independent n.
- For GSE278447, test chromatin accessibility at candidate loci; for GSE278448, test MITF/TFE occupancy at candidate loci. Verify exact sample-level target and condition metadata. Binding/accessibility is not equivalent to functional regulation.
- Do not infer direct GPR18 regulation without receptor perturbation and rescue.

## Key genes and factors to inspect

- GPR18 / resolution-associated: Gpr18, Nr1h3, Nr4a1, Nr4a3, Igf1, Gdf15, Egr2, Gpnmb.
- MITF/TFE axis: Mitf, Tfe3, Tfeb, Mcoln1, Atp6v1a, Ctsb, Ctsd, Apoe.
- Lysosomal / DAM-like response: Cst7, Lgals3, Cd68, Clec7a, Lamp1, Lamp2, Npc1, Npc2.
- Interferon / inflammatory state: Nlrc5, Stat1, Isg15, Ifit genes, Il1b, Tlr2.
Gene presence and symbols must be confirmed against the dataset annotation.

## Interpretation boundaries

- SGSH-deficient microglia represent a strong lysosomal storage disease model, not a generic TLR activation model.
- GPR18 macrophage data cannot be silently generalized to microglia.
- Cross-dataset overlap does not establish a common causal pathway.
- Transcript abundance does not measure lysosomal pH, enzyme activity, membrane integrity or autophagic flux.
- MITF/TFE occupancy does not alone prove that a given gene is functionally regulated by those factors.
- Small animal-level n in GSE278449 limits power and makes effect sizes/uncertainty important.

## Go / no-go

Proceed with gene-set overlap only after sample metadata, gene identifiers and the original GSE173337 analysis table have been verified. Proceed with DESeq2 only using raw integer counts and a full-rank design. If only TPM or published DEG tables are available, restrict the work to appropriately labeled secondary analyses.

## Sources

- Mena et al. 2026, PNAS. DOI: https://doi.org/10.1073/pnas.2612173123
- Balak et al. 2026, Immunity. DOI: https://doi.org/10.1016/j.immuni.2026.07.008
- GSE278447 (ATAC-seq): https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE278447
- GSE278448 (ChIP-seq): https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE278448
- GSE278449 (bulk RNA-seq): https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE278449
- GSE278451 (scRNA/snRNA-seq): https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE278451

## Conclusion

The new connection worth testing is not a simplistic claim that GPR18 turns lysosomes on or off. It is the more constrained possibility that GPR18-associated resolution-state transitions and MITF/TFE-driven lysosomal adaptation are partially coordinated in myeloid cells, with microglial specificity still to be demonstrated.

## Addendum — GEO accessions and data-level test (6 December 2026)

The Immunity study's data-availability statement identifies four GEO accessions: **GSE278447, GSE278448, GSE278449 and GSE278451**. The paper describes GSE278447 as the bulk RNA-seq of sorted WT and Sgsh−/− microglia at 3 weeks, 4 months and 8 months; Supplementary Table S1 contains TPM values and DESeq2 statistics. It reports animal-level sample sizes of 3, 4, 2, 2, 4 and 7 across the six age/genotype groups. The exact assay-to-accession mapping for GSE278448/449/451 must be confirmed from each GEO record rather than inferred from the order in the paper.

### Refined testable question

Do GPR18-associated candidate genes from GSE173337 show signed enrichment among the age- and genotype-dependent lysosomal-stress response in GSE278447, and are any shared candidates positioned within the MITF/TFE-associated regulatory landscape in the relevant chromatin datasets?

### Data retrieval and analysis sequence

1. Retrieve GEO SOFT/MINiML metadata for all four accessions; verify organism, assay, samples, genotype, age, tissue, sorted-cell identity, sex and batch.
2. Download GSE278447 raw integer counts if deposited. If only Supplementary Table S1 TPM/DEG outputs are available, use them only for descriptive/ranked secondary comparisons; never use TPM as DESeq2 input.
3. Reproduce the paper's age-specific Sgsh−/− versus control comparisons where raw counts and metadata support them. The 4-month groups have only n=2 each, so avoid overinterpretation and emphasize uncertainty.
4. Compare the signed GSE173337 GPR18-associated ranked list against independently defined lysosomal-stress signatures from GSE278447. Use a prespecified enrichment method and multiple-testing correction.
5. Inspect Gpr18 expression in GSE278448 microglial cells/states with animal-level pseudobulk, if Gpr18 is detected and sample replication permits.
6. Confirm which of GSE278449/451 contains ATAC-seq, H3K27ac and MITF/TFEB/TFE3 ChIP-seq. Test locus-level accessibility/occupancy only after exact metadata mapping.
7. Treat overlap as cross-model convergence, not proof of GPR18→MITF/TFE causality.

### Stronger mechanistic distinction

The new cross-study model has two separable arms:
- **Inflammatory priming / resolution:** IFNγ or TLR → NF-κB/IRF1 → Gpr18 induction; myeloid GPR18 contributes to resolution-phase phenotype transitions (Mena et al., 2026; macrophages).
- **Lysosomal stress adaptation:** SGSH deficiency → MITF/TFE-centered transcriptional and epigenetic program in microglia (Balak et al., 2026; microglia).

MOL-GPR18-004 asks whether these programs converge in myeloid cells under defined conditions. Neither paper alone demonstrates a direct molecular connection between GPR18 and MITF/TFE factors.

### Sources
- Balak et al. (2026), Immunity, DOI 10.1016/j.immuni.2026.07.008; GEO data statement: https://pmc.ncbi.nlm.nih.gov/articles/PMC13510288/
- Mena et al. (2026), PNAS, DOI 10.1073/pnas.2612173123: https://pubmed.ncbi.nlm.nih.gov/42848422/
- GEO accessions: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE278447 ; https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE278448 ; https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE278449 ; https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE278451

## Correction note — accession mapping (6 December 2026)

The first draft incorrectly assigned bulk RNA-seq to GSE278447. This was corrected after checking the individual GEO series records: GSE278447 is ATAC-seq; GSE278448 is ChIP-seq; GSE278449 is bulk RNA-seq; GSE278451 is scRNA-seq/snRNA-seq. The analysis plan above now uses GSE278449 for the bulk differential-expression comparison.
