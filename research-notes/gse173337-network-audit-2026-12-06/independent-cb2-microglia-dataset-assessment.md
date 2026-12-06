# Independent CB2-microglia dataset assessment: GSE252964 and GSE247268

**MOLITOR Research · 6 December 2026 · external dataset triage**

## Executive conclusion

GSE252964 is a strong biological-context dataset for the MOLITOR CB2/microglia hypothesis, but it is not a conventional independent animal-level replication dataset for inferential re-analysis. The GEO record provides one WT microglia library (GSM8011198) and one CB2R-knockout microglia library (GSM8011199). The original paper states that the sorted microglia used for scRNA-seq came from pooled brains (n=5 mice per group). Cells are therefore nested within pooled group libraries, and the GEO record does not provide separately indexed animal-level replicates. Treating individual cells as independent biological replicates would risk pseudoreplication. We should not compute or report cell-level p-values as if they were animal-level replication.

## What the original study reports

Moe et al. (J Clin Invest, 2024; DOI 10.1172/JCI175205) compared sorted microglia from WT and CB2R−/− GVHD recipient mice. They reported six transcriptional clusters, 60 differentially expressed genes (42 higher in WT, 18 higher in CB2R−/−) and pathway differences. WT microglia showed higher Ccl3, Ccl4 and Tnf and enrichment for TNF-α signaling, TGF-β responsiveness, leukocyte chemotaxis and chemokine signaling. CB2R−/− microglia showed higher IFN-γ-response signatures, including Gbp5, Gbp8 and Iigp1. These are published study findings, not results independently recalculated by MOLITOR.

The paper's Figure 7 caption specifies pooled brains (n=5/group) for the scRNA-seq. The GEO series lists only two sorted-microglia libraries, WT and CB2R−/−, and their raw matrices. This design supports descriptive inspection of cell-level expression distributions and cluster composition, but not a properly replicated animal-level differential-expression test from the public GEO files alone.

## Why this matters for our hypothesis

GSE173337 (primary neonatal microglia, in vitro TLR stimulation) reports a dampened transcriptional response after CB2 deletion. GSE252964 (adult/recipient GVHD context, sorted microglia from pooled brains) reports a stronger IFN-γ-response signature in CB2R−/− microglia, alongside WT-associated TNF/chemokine programs. The directions are not a simple contradiction: the studies differ in age/developmental context, in vitro versus in vivo environment, TLR ligand versus allogeneic GVHD, and bulk versus single-cell assay. Together they make a context-dependent CB2 hypothesis more plausible, but do not establish a universal direction of CB2 effect.

Crucially, the published GSE252964 text does not establish a GPR18–NLRC5 relationship. The published named examples for CB2R−/− IFN-γ signature are Gbp5, Gbp8 and Iigp1. We must inspect the full Supplemental Table 4 or raw matrices before claiming whether Gpr18 or Nlrc5 is differentially expressed.

## Second contextual dataset: GSE247268

GSE247268 is a mouse single-nucleus RNA-seq study of CB2 expression in brain, including microglial populations and inflammatory context. Its paper reports that CB2 expression is detected in a small subset of brain cells, with microglia showing the highest proportion among examined populations; LPS and IFN-γ contexts were associated with different CB2 expression patterns. It is useful for interpreting cell-state and stimulus dependence, but it is not a CB2-knockout GPR18–NLRC5 replication dataset.

## Data access and next analysis

GSE252964 lists a 144.9 MB raw tar archive containing matrix, feature and barcode files for four samples, including the two sorted microglia libraries. Direct archive retrieval was not completed in this run, so no new expression values for Gpr18 or Nlrc5 are claimed here.

Recommended next steps:
1. Obtain and inspect Supplemental Table 4 and the two GEO matrices.
2. For GSE252964, report cell counts, detection fractions and per-cell expression distributions for Cnr2, Gpr18, Nlrc5, Stat1, Ciita, Gbp5, Gbp8, Iigp1, Ccl3, Ccl4 and Tnf; label these descriptive because group libraries are pooled.
3. Compare the GPR18–NLRC5 relationship at cell level only as exploratory descriptive evidence, stratified by annotated microglial clusters and with detection-rate caveats.
4. Seek an independent dataset with at least three separately sequenced biological replicates per genotype/condition, or obtain animal-level pseudobulk counts from the authors.
5. Do not pool GSE173337 and GSE252964 into one differential-expression model; the experimental designs, ages, platforms and disease contexts are not exchangeable.

## Sources

- GEO GSE252964 series and sample list: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE252964
- GSM8011198 WT microglia: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM8011198
- GSM8011199 CB2R−/− microglia: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM8011199
- Moe et al. (2024), JCI, DOI: https://doi.org/10.1172/JCI175205
- Figure 7 and pooled-brain design: https://www.jci.org/articles/view/175205/figure/7
- GEO GSE247268: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE247268
- Gasmi et al. (2024), CB2 expression in mouse brain: https://pmc.ncbi.nlm.nih.gov/articles/PMC11334370/


## Addendum: Supplemental Table 4 inspected on 6 December 2026

The full JCI supplemental PDF has now been inspected. In Supplemental Table 4 (WT versus CB2R−/− GVHD microglia), NLRC5 has avg_log2FC −0.17247 and adjusted P 3.61×10⁻⁷; the direction convention is WT versus knockout, consistent with positive Ccl3/Ccl4/Tnf values and the article's statement that those genes are WT-enriched. NLRC5 is therefore higher in CB2R−/− microglia in this published cell-level comparison, although its effect size is below the paper's |log2FC|>0.2 cutoff for the 60-gene main DEG subset. Gpr18 has avg_log2FC −0.01478 and adjusted P=1, with no differential-expression signal in the same table.

Selected lysosome-associated genes are WT-enriched: Ctsd (+0.21653; adjusted P 5.81×10⁻¹⁸) and Cd63 (+0.24406; 8.03×10⁻¹⁰) pass the paper's stated fold-change and adjusted-P cutoffs. Hexb, Ctsl, Lamp1, Npc2 and Laptm5 have adjusted P<0.01 but effects below 0.2; Atp6v0c has adjusted P=0.01553. These observations suggest selected transcript-level shifts, not functional lysosomal impairment. Values were extracted from the published supplement, not recomputed from raw GEO matrices.

See `gse252964-table4-gpr18-nlrc5-lysosome-extraction.md` and `MOLITOR_GSE252964_Table4_target_genes.csv` for the full extraction. The pooled-sample limitation remains unchanged.
