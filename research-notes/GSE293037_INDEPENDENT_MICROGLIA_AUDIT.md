# GSE293037 — independent human microglia study inventory

**Status:** GEO metadata inventory completed successfully; 32 samples mapped into a balanced 4-genotype × 2-treatment design. Processed expression/count matrix retrieval and gene-level analysis remain pending.

## Why this dataset matters

GSE293037 is a separate Denali Therapeutics study of wild-type, GPR34-knockout, TREM2-knockout and GPR34/TREM2 double-knockout human iPSC-derived microglia, treated with PBS or myelin. It is particularly relevant to the MOLITOR question because it perturbs GPR34 and TREM2 genetically and includes a myelin challenge. It is not the same experiment or research group as GSE219284/GSE243243.

## Sample design verified from GEO SOFT metadata

- 32 samples total.
- 4 genotypes: WT, GPR34 KO, TREM2 KO, GPR34+TREM2 double KO.
- 2 conditions: PBS and myelin.
- 4 replicates per genotype × condition cell (balanced 4 × 2 × 4 design).
- Samples are human iPSC-derived microglia.
- The sample records describe a QuantSeq 3' mRNA-seq workflow and GRCh38 reference.
- GEO metadata describes processed workbook sheets for sample annotations, raw count matrix and normalized CPM. The initial SOFT inventory did not expose a supplementary-file URL, so the exact downloadable count-matrix location must still be resolved before statistical testing.

## Primary contrasts planned

1. TREM2 KO vs WT under PBS.
2. TREM2 KO vs WT under myelin.
3. GPR34 KO vs WT under PBS and myelin.
4. Double KO vs TREM2 KO under myelin — key test of whether GPR34 loss modifies the TREM2-deficient myelin response.
5. Genotype × myelin interaction, where the design and available sample annotations support it.

## Prespecified MOLITOR marker panel

ECS: CNR1, CNR2, GPR18, GPR34, GPR55, FAAH, MGLL, NAPEPLD, DAGLA, DAGLB, ABHD6, ABHD12, TRPV1–4, PPARA, PPARG.

Lysosome/lipid: TFEB, TFE3, MITF, CTSB, CTSD, CTSL, CTSS, LAMP1, LAMP2, GPNMB, NPC1, NPC2, LPL, APOE, ABCA1, ABCA7, HEXB.

Microglia/inflammation: P2RY12, TMEM119, CX3CR1, AIF1, CSF1R, TREM2, TYROBP, C1QA/B/C, SPP1, IL1B, TNF, NLRP3.

## Method and limitations

If the workbook raw-count sheet is obtained, use a count-based model such as DESeq2/edgeR with genotype, myelin condition and their interaction; do not use normalized CPM as raw counts. If only normalized CPM is available, use an appropriate linear-model approach on transformed values and state the limitations. Four replicates per cell are modest; examine sample QC, batch/sex effects, gene filtering and dispersion. RNA expression does not demonstrate receptor protein abundance, lysosomal flux or functional lipid handling.

## Reproducibility

- GEO series: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE293037
- Inventory workflow: https://github.com/MarcelMolitor/MarcelMolitor.github.io/actions/runs/47782259792
- Inventory artifact: `GSE293037-human-microglia-inventory` (90-day retention)
- Script: `audit_gse293037_inventory.R`

**Interpretation status:** study design verified; no differential-expression result has been calculated yet.
