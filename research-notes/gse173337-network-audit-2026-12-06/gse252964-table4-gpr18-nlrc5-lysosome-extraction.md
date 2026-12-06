# Published Supplemental Table 4 re-analysis: GPR18, NLRC5 and lysosomal genes in CB2R-deficient microglia

**MOLITOR Research · 6 December 2026 · extraction from published supplemental statistics**

## Scope and source

This is a structured extraction of the published Supplemental Table 4 from Moe et al., JCI 2024, “Type 2 cannabinoid receptor expression on microglial cells regulates neuroinflammation during graft-versus-host disease” (DOI 10.1172/JCI175205). Table 4 is titled “Differentially Regulated Genes in WT versus CB2R−/− GVHD Microglia” and reports Gene, avg_log2FC, p_val and p_val_adj. The article states that the main 60-gene DEG subset was defined using |log2FC| > 0.2 and adjusted P < 0.01.

The direction was interpreted from the table title and cross-checked against the article text: the positive values for Ccl3, Ccl4 and Tnf are consistent with the authors' statement that these are higher in WT microglia. Thus positive avg_log2FC indicates WT-enriched expression, and negative values indicate CB2R−/−-enriched expression.

## Extracted gene-level values

| Gene | avg_log2FC (WT vs CB2R−/−) | Adjusted P | Interpretation |
|---|---:|---:|---|
| Gpr18 | −0.01478 | 1 | No differential-expression signal in this table |
| Nlrc5 | −0.17247 | 3.61 × 10⁻⁷ | Higher in CB2R−/−; adjusted P significant, but |FC| below the paper's 0.2 cutoff |
| Ctsd | +0.21653 | 5.81 × 10⁻¹⁸ | Higher in WT; passes the paper's |FC| and adjusted-P cutoffs |
| Cd63 | +0.24406 | 8.03 × 10⁻¹⁰ | Higher in WT; passes the paper's |FC| and adjusted-P cutoffs |
| Hexb | +0.19726 | 5.72 × 10⁻⁴⁸ | Higher in WT; adjusted-P significant, just below |FC| cutoff |
| Ctsl | +0.16301 | 8.13 × 10⁻¹⁵ | Higher in WT; below |FC| cutoff |
| Lamp1 | +0.13915 | 1.52 × 10⁻⁹ | Higher in WT; below |FC| cutoff |
| Npc2 | +0.13763 | 2.26 × 10⁻¹⁰ | Higher in WT; below |FC| cutoff |
| Laptm5 | +0.08347 | 4.46 × 10⁻⁴ | Higher in WT; below |FC| cutoff |
| Atp6v0c | +0.11798 | 0.01553 | Higher in WT; does not meet adjusted-P <0.01 |

The full extracted values and source page/line locations are in `MOLITOR_GSE252964_Table4_target_genes.csv`.

## Biological interpretation

This table provides a notable, previously unextracted result for our project:

1. **NLRC5 is higher in CB2R−/− GVHD microglia** in the published Table 4 (avg_log2FC −0.17247; adjusted P 3.61×10⁻⁷ under the WT-versus-knockout direction convention). This is statistically supported in the published cell-level model, but its effect size is below the authors' |log2FC| >0.2 threshold for the 60-gene main DEG subset.
2. **GPR18 is not differentially expressed** in the same comparison (avg_log2FC −0.01478; adjusted P=1). This argues against describing GPR18 itself as a demonstrated CB2-loss-responsive transcript in this study.
3. **Several lysosome/endolysosomal-associated transcripts are higher in WT**: Ctsd and Cd63 pass the paper's stated fold-change and adjusted-P thresholds; Hexb, Ctsl, Lamp1, Npc2 and Laptm5 have adjusted-P values below 0.01 but effect sizes below the fold-change threshold. This suggests a coordinated shift in selected lysosomal-associated transcripts, not proof of a global lysosomal program or altered lysosomal function.
4. The combination of higher NLRC5 in CB2R−/− and unchanged GPR18 is compatible with a context-specific association between CB2 loss and antigen-presentation/IFN-related transcription, without evidence that GPR18 mediates it.

## Critical limitations

The microglia samples were made by pooling cells from five individual mice per sample; GEO exposes one WT and one CB2R−/− microglia library. The published differential-expression statistics are therefore cell-level model results from pooled libraries, not animal-level replicated estimates. Cell-level P values must not be interpreted as independent biological replication. The extracted results are faithfully reported from the published supplement; MOLITOR has not independently recomputed them from raw count matrices.

The findings are specific to GVHD recipient microglia and cannot be generalized to neonatal in-vitro TLR stimulation, other disease contexts or humans. The table supports transcript-level observations only; it does not demonstrate NLRC5 protein abundance, MHC-I surface presentation, lysosomal flux, receptor activity or a causal GPR18–NLRC5 pathway.

## Next steps

- Independently inspect the GEO matrix for descriptive cell-level detection fractions and expression distributions, clearly labelled as pooled-library descriptions.
- Compare NLRC5, MHC-I/antigen-processing genes and the lysosomal module across annotated microglial clusters if cluster labels are available.
- Seek animal-level pseudobulk data from the authors or a separately replicated CB2-deficient microglia dataset.
- Design matched-background experiments measuring NLRC5, CIITA, MHC-I surface protein, lysosomal markers and flux after distinct IFN-γ and TLR stimuli, with and without CNR2 perturbation.

## Sources

- Moe et al. 2024, JCI article: https://www.jci.org/articles/view/175205
- Supplementary data PDF, Supplemental Table 4, pages 515–658: https://www.jci.org/articles/view/175205/sd/pdf/render/1
- GEO GSE252964: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE252964
- Pooling and scRNA-seq methods, supplementary PDF pp. 7–8: same supplementary PDF.
