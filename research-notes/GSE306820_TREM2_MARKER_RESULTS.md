# GSE306820 — TREM2 agonist marker audit

**Run:** https://github.com/MarcelMolitor/MarcelMolitor.github.io/actions/runs/47789484852  
**Artifact:** `GSE306820-published-DEG-marker-audit` (90-day retention)  
**Source:** two author-provided GEO DEG tables; 57 prespecified markers per table. This is a secondary analysis of published DE results, not a new raw-count reanalysis.

## Key result: TREM2 agonist vs isotype IgG

The GEO file is named `GSE306820_IgG_vs_Trem2_DEGs.csv.gz`, but the sign of the reported fold changes matches the original paper's stated TREM2-antibody-induced upregulation for LAMP3, TNC, CCL22, CCL1 and NR4A3. Accordingly, positive log2FC is interpreted here as higher expression after TREM2 agonist than IgG. The article labels the contrast “TREM2 Antibody_vs_IgG_DEGs”; always retain this explicit orientation when reusing the table.

Among the 57 prespecified markers, six met BH-adjusted FDR < 0.05:

| Gene | log2FC | Approx. fold change | p-value | FDR |
|---|---:|---:|---:|---:|
| CCL22 | +1.968 | 3.91× | 4.20e-38 | 9.58e-34 |
| TNC | +2.070 | 4.20× | 8.76e-10 | 2.85e-06 |
| NR4A3 | +1.092 | 2.13× | 1.63e-10 | 7.60e-07 |
| LAMP3 | +1.725 | 3.31× | 3.18e-09 | 7.24e-06 |
| CCL1 | +1.717 | 3.29× | 3.70e-18 | 4.22e-14 |
| LGI2 | -0.591 | 0.66× | 4.90e-06 | 5.08e-03 |

Fold changes are calculated as 2^log2FC. Rounded values.

**Direct ECS finding:** none of the prespecified canonical ECS genes (CNR1, CNR2, GPR18, GPR55, FAAH, MGLL, NAPEPLD, DAGLA/B, ABHD6/12, TRPV1–4, PPARA/G) met FDR < 0.05 in this contrast. Do not claim that TREM2 agonism changed canonical ECS expression on this evidence.

**Lysosomal finding:** LAMP3 was significantly increased (log2FC +1.725, FDR 7.24e-06), while LAMP1, LAMP2, TFEB, TFE3, CTSD, CTSB, CTSS and other prespecified lysosomal genes did not meet FDR < 0.05. This supports a selective LAMP3-associated transcriptional response, not a global lysosomal program or measured lysosomal flux.

## IgG vs untreated control

None of the 57 prespecified markers met FDR < 0.05. This is consistent with the paper's report that isotype IgG did not materially alter the selected transcript response.

## Interpretation and limitations

- The six FDR-significant genes are within a **prespecified 57-gene panel**; their p-adjustment in the author-supplied whole-transcriptome table is retained. The panel extraction itself does not recalculate FDR.
- The original paper describes a broader threshold for DEG designation (absolute log2FC > 0.58 and nominal p < 0.05), whereas this audit emphasizes the stricter whole-table adjusted FDR < 0.05. Some genes discussed by the authors may therefore be nominally significant without surviving whole-table FDR.
- Four biological replicates per treatment; iPSC-derived microglia in vitro.
- Transcript abundance is not receptor activity, protein abundance, lysosomal function, phagocytic flux or endocannabinoid concentrations.
- No direct ECS transcriptional response was detected in this targeted panel; this does not exclude changes in lipid mediators, enzyme activity or cell-state-specific signaling.

## Main scientific conclusion

The strongest reproducible signal in this TREM2-agonist contrast is a chemokine/extracellular-matrix and selective LAMP3 response. The targeted canonical ECS panel does not show FDR-significant differential expression. This refines the MOLITOR hypothesis: investigate whether ECS function or lipid mediator flux changes independently of canonical ECS transcript abundance, and whether LAMP3 induction represents a selective lysosome-associated response.

## Sources

- Haskell et al., *Alzheimer's & Dementia* (2026), DOI 10.1002/alz.71117: https://pmc.ncbi.nlm.nih.gov/articles/PMC12872402/
- GEO GSE306820: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE306820
