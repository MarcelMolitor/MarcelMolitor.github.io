# MOLITOR Research — GSE206368 independent microglia validation

## Research question

Do endocannabinoid-system (ECS) transcripts co-vary with lysosomal and inflammatory microglia-state programs in an independent tau/ApoE4-associated model?

## Dataset and design

GEO GSE206368: *TREM2-independent microgliosis promotes tau-mediated neurodegeneration in the presence of ApoE4* (Mus musculus; Illumina NovaSeq 6000; PU.1-positive hippocampal nuclei; 10x single-nucleus RNA-seq). GEO reports six samples and describes hippocampi from three mice per experimental group. This is a distinct disease model from SGSH deficiency and is therefore an external-context validation, not a direct replication of GSE278449.

GEO provides:
- Supplementary Table 2: TERM versus homeostatic microglia.
- Supplementary Table 3: TE4 versus TE4-T2KO.
- Raw 10x filtered matrices, barcodes and feature tables for six samples.

## Current reproducible step

`audit_gse206368_supplementary.py` downloads the two published supplementary CSV tables directly from GEO, inspects their actual column schema, identifies the gene-symbol field, and exports rows matching a predeclared ECS and lysosomal marker panel. GitHub Actions workflow `gse206368-validation.yml` runs this audit and uploads the source tables and marker audit as an artifact.

This first step is deliberately a published-results audit. It does not treat individual nuclei as biological replicates and does not run new differential-expression tests from cell-level counts.

## Predeclared marker panels

ECS: CNR1, CNR2, GPR18, GPR55, FAAH, MGLL, NAPEPLD, DAGLA, DAGLB, TRPV1–4, TRPA1, PPARA, PPARG, ABHD6, ABHD12.

Lysosomal / microglia-state: MITF, TFEB, TFE3, CTSB, CTSD, CST7, LAMP1, LAMP2, GPNMB, CD63, NPC1, NPC2, CTSL, CTSS, ATP6V1A, ATP6V1B2, ATP6V0D1.

## Interpretation rules

1. A marker appearing in a supplementary contrast is not automatically significant; inspect the original log-fold change, adjusted p-value and test definition.
2. TERM-versus-homeostatic is a cell-state contrast, whereas TE4-versus-TE4-T2KO is an experimental genotype/model contrast. They answer different questions and must not be pooled as one comparison.
3. Gene absence from a marker table does not mean the gene is unexpressed; it may be filtered, not tested, or not significant.
4. Mouse gene symbols and human symbols must not be mixed without orthology mapping.
5. CNR2 mRNA is not CB2 protein abundance, receptor activation, endocannabinoid tone, or causal CB2 signaling. The same limitation applies to GPR18.
6. This dataset cannot by itself establish an ECS mechanism or causality.

## Next steps after audit

- Review marker rows and supplementary table definitions.
- Verify direction, effect size, adjusted p-value, and whether non-significant markers were omitted from the published tables.
- If raw matrices are analyzed, aggregate counts by biological sample and validated cell-state annotation (pseudobulk); never use nuclei as independent biological replicates.
- Confirm sample-to-condition mapping and original paper's statistical design before any new differential-expression model.
- Compare directionally with GSE278449 only after harmonizing species, cell state, gene identifiers and contrasts.

## Provenance

Source: NCBI GEO GSE206368. All downloads and generated marker outputs are captured by the GitHub Actions artifact for the corresponding run. The audit is a secondary analysis of published results, not a claim of exact reproduction of the source article.
