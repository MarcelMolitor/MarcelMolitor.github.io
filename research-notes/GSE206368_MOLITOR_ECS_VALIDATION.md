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


## First audit results — GitHub Actions run 47723663090

The automated audit completed successfully. Both GEO supplementary tables contain 16,056 rows and expose the columns `Gene`, `Log Fold Change`, `p-value`, `padj`, and `gName`. The workflow exported 30 predeclared ECS/lysosomal marker rows per contrast.

### TERM versus homeostatic microglia (published Table 2)

Strong adjusted-significance signals among the lysosomal panel include:

| Gene | Log fold change | Adjusted p-value |
|---|---:|---:|
| Gpnmb | +4.85 | 4.38e-147 |
| Ctsb | +0.88 | 2.35e-142 |
| Ctsd | +0.45 | 1.41e-66 |
| Cd63 | +0.98 | 1.04e-39 |
| Atp6v1b2 | +1.32 | 2.74e-16 |
| Ctss | -0.31 | 5.41e-15 |
| Atp6v1a | +1.55 | 5.49e-13 |
| Npc1 | +0.67 | 3.70e-9 |
| Mitf | +0.65 | 1.01e-5 |
| Lamp2 | +0.44 | 1.02e-5 |
| Atp6v0d1 | +0.99 | 2.78e-5 |
| Npc2 | +0.38 | 9.78e-3 |

Cst7 has logFC +0.77 but adjusted p=0.0855, so it does not meet FDR 0.05. The selected ECS markers do not show FDR<0.05 in this table: Cnr2 +0.93 (raw p=0.0831; padj=1), Gpr18 +0.01 (padj=1), Faah -0.22 (padj=1), Mgll +0.41 (padj=1), Napepld +1.40 (padj=1), and Pparg +4.77 (padj=1). These non-significant adjusted results must not be presented as confirmed ECS differences.

### TE4 versus TE4-T2KO (published Table 3)

The following selected lysosomal markers have adjusted p<0.05 in the table:

| Gene | Reported log fold change | Adjusted p-value |
|---|---:|---:|
| Ctsb | -0.36 | 1.68e-15 |
| Npc1 | -0.72 | 3.08e-4 |
| Ctsd | -0.16 | 4.93e-3 |
| Gpnmb | -0.51 | 4.29e-3 |

Tfe3 is -0.71 (padj=0.214), and does not meet FDR 0.05. Cnr2 is +0.79 (padj=1), Gpr18 -0.31 (padj=1), Mgll -0.33 (padj=1), Napepld -0.40 (padj=1), and Faah +19.72 (padj=1; very large estimate with non-significant test, likely unstable/low-information and not interpretable as a robust effect).

**Contrast direction resolved:** the Table 3 negative logFC values correspond to higher expression in TE4-T2KO than TE4. This is confirmed by the article's report of 157 upregulated genes and the full-table count audit below.

### Current conclusion

The independent dataset robustly supports a lysosomal/reactive microglia-state signature in TERM versus homeostatic microglia, including GPNMB, CTSB, CTSD, CD63, V-ATPase subunits, NPC1/NPC2 and MITF. In these published marker contrasts, CNR2 and GPR18 are not statistically significant after multiple-testing correction. This is a useful boundary on the hypothesis: the lysosomal state transfers across models more clearly than an ECS-receptor expression change.

The TE4 versus TE4-T2KO contrast also includes adjusted-significant lysosomal markers, but it is a separate experimental comparison and its contrast direction must be verified before interpretation. These tables are published gene-level contrasts; this audit is not an independent raw-count reanalysis and does not provide causal evidence for CB2 or GPR18.

Artifact: `GSE206368-ECS-marker-audit`, updated GitHub Actions run 47724160985, artifact ID 16019081566, SHA256 `c8e8eab9bdd6be33daa358b475a3f849fb3dd1aa2264d74d4c29904e3168cf3e`.


## Cross-check against the article's reported gene counts and contrast direction

A full-table count audit (all 16,056 genes) adds an important reproducibility check:

- TERM versus homeostatic: 890 genes have padj<0.05 and positive logFC. With the additional log2FC>1 cutoff, 443 genes remain. The article reports 440 upregulated TERM genes. The three-gene difference is close, but not exact; the precise rounding/filtering rule and gene universe still need to be checked before calling this an exact reproduction.
- TE4 versus TE4-T2KO: 197 genes have padj<0.05; 157 have negative logFC and 40 positive logFC. The article explicitly reports 157 genes upregulated in TE4-T2KO versus TE4. Thus the negative sign in the GEO table's `TE4vsTE4-T2KO` contrast corresponds to higher expression in TE4-T2KO, consistent with the paper's stated comparison and count.

This resolves the contrast-direction caution for Table 3. Selected markers Ctsb (-0.36, padj 1.68e-15), Npc1 (-0.72, 3.08e-4), Ctsd (-0.16, 4.93e-3) and Gpnmb (-0.51, 4.29e-3) are therefore higher in TE4-T2KO than TE4 under this table's contrast convention. This agrees with the article's report that Ctsb/Ctsd and lysosomal burden can remain elevated or increase after TREM2 deletion in the ApoE4/tau context.

The paper further reports that 78 of the 157 TE4-T2KO-upregulated genes (49.7%) were predicted TFEB targets in the CLEAR network. This is a strong reason to prioritize CLEAR/TFEB overlap as a next analysis, but it does not demonstrate an ECS-receptor mechanism.

### Refined biological conclusion

Across the TERM-versus-homeostatic state contrast, the lysosomal/reactive signature is very strong, while Cnr2 and Gpr18 do not pass FDR correction in the selected marker audit. In the TE4-T2KO-versus-TE4 contrast, several lysosomal genes are significantly higher in TE4-T2KO, while Cnr2 and Gpr18 remain non-significant. The independent dataset therefore supports a reproducible lysosomal-state signal more strongly than a receptor-expression signal. The current evidence does not justify claiming that CNR2/CB2 drives this program.


## Directional overlap between the two published contrasts

Using the shared 16,034-gene universe and the explicit contrast directions above, an exploratory one-sided Fisher exact test found:

| TERM vs homeostatic definition | TERM-up set | TE4-T2KO-up set | Shared genes | Odds ratio | Fisher p |
|---|---:|---:|---:|---:|---:|
| FDR<0.05, logFC>0 | 889 | 157 | 92 | 26.78 | 1.13e-74 |
| FDR<0.05, logFC>1 | 443 | 157 | 49 | 17.83 | 2.98e-38 |

The TERM-only FDR-positive count is 890 in the full Table 2 universe; in the 16,034-gene shared universe used for the overlap test, 889 remain. The stricter overlap includes GPNMB; the FDR-only overlap includes CTSB, CTSD, GPNMB and NPC1 among the predeclared lysosomal markers. This indicates strong within-study directional consistency between the TERM reactive-cell-state signature and the TREM2-independent TE4-T2KO response. It is not independent replication because both contrasts come from the same study and may share samples/analysis choices. The gene universe and threshold sensitivity are explicitly recorded.

The updated audit script now computes both overlaps, exports the shared genes with their two contrast statistics, and records the Fisher exact test in `audit_summary.json`. GitHub Actions run 47724092072 validates this updated pipeline.


## CLEAR Supplementary Table 5 — access limitation

The article identifies Supplementary Table 5 as the list of upregulated TE4-T2KO genes intersecting the TFEB/CLEAR network (78 of 157, 49.7%). The paper's full text and supplement link were located, but automated retrieval of the PMC Open Access package returned HTTP 404 in GitHub Actions. I therefore have **not** claimed an independent recomputation of the 78-gene overlap. The audit script records this limitation explicitly and continues to validate the two GEO supplementary tables and their cross-contrast overlap. A direct, verified copy of Suppl. Table 5 or a working NCBI/Europe PMC package endpoint is needed to reproduce that exact 78-gene list.


## Final stable pipeline run

The corrected GEO audit completed successfully in GitHub Actions run 47724674690. Both GEO tables were downloaded, all predeclared marker rows were exported, and both directional overlap tests were reproduced. The inaccessible PMC CLEAR supplementary file is recorded as not retrieved; the pipeline does not silently substitute the article's reported 78-gene count for a recomputation.


## Next independent human-microglia dataset identified: GSE219284

The paper's data-availability statement links a separate public human-microglia in-vivo RNA-seq dataset, GEO GSE219284. It contains 24 samples from xenotransplanted human iPSC-derived microglia in APP-NL-G-F mice, with vehicle, APOE-ASO or TREM2-ASO treatment at 1 and 4 weeks (four mice per experimental group). The GEO series provides a processed count matrix. This is an experimental perturbation dataset, not a human donor cohort and not a direct replication of GSE206368.

Planned audit: verify the human-versus-mouse feature annotation, sample metadata, biological replicate structure and gene-symbol mapping before calculating group-level marker summaries. Primary contrasts will be APOE-ASO vs vehicle and TREM2-ASO vs vehicle at each time point. CNR2, GPR18, FAAH, MGLL, NAPEPLD, DAGLA/B and the lysosomal panel will be prespecified. Do not treat this as proof of endogenous human AD biology: the xenograft, APP knock-in host, ASO perturbation and short time points are important limitations.
