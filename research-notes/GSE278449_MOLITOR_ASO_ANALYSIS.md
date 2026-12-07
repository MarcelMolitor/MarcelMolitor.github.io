# MOLITOR Research — GSE278449 ASO and lysosomal microglia reanalysis

**Status:** exploratory, reproducible reanalysis; not an exact reproduction of the published ASO pipeline yet  
**Dataset:** GSE278449, Mus musculus, sorted ex vivo microglia  
**Primary source:** Balak et al., *Immunity* (2026), doi:10.1016/j.immuni.2026.07.008  
**Analysis artifact:** GitHub Actions run #29, `GSE278449-reanalysis-29`

## Research question

How do age and SGSH deficiency shape microglial expression of ECS-associated and lysosomal genes, and how do Mitf/Tfe3 interventions alter that state?

## Data arms

1. Baseline age series: WT and SgshKO at 3 weeks, 4 months and 8 months (22 samples).
2. WT ASO arm: PBS, non-targeting control, Mitf-ASO, Tfeb-ASO and Tfe3-ASO (20 samples).
3. SgshKO ASO arm: non-targeting control versus combined Mitf+Tfe3 ASO (16 samples).

The three arms are modeled separately. The combined SgshKO intervention cannot resolve individual Mitf and Tfe3 effects.

## Verified Run #29 observations

### Baseline

The deposited baseline matrix contains transcript/feature annotations. The selected Cnr2 transcript NM_009924 was increased in SgshKO versus WT at all three ages (log2FC +0.660, +0.930, +0.704; adjusted p-values 4.43e-9, 3.59e-10, 7.34e-18). The selected Gpr18 transcript NM_182806 was not significant at 4 or 8 months (adjusted p=0.972 and 0.930); at 3 weeks its adjusted p-value was NA. These are transcript-feature results, not gene-level isoform aggregation.

### WT single-factor ASO — initial unblocked model

- Mitf-ASO: target Mitf log2FC -4.823; adjusted p=4.98e-164.
- Tfeb-ASO: target Tfeb log2FC -3.223; adjusted p=8.79e-142.
- Tfe3-ASO: target Tfe3 log2FC -2.371; adjusted p=6.40e-240.

These target effects are directionally consistent with substantial knockdown. However, the initial unblocked model is not the appropriate primary model if the four GEO aso_group labels encode experimental batches.

### SgshKO combined Mitf+Tfe3 ASO — batch-adjusted model

The initial batch-adjusted run identified 1,301 significant gene entries (FDR <0.05; 729 positive and 572 negative log2FC). Selected changes:

| Gene | log2FC | Adjusted p |
|---|---:|---:|
| Cnr2 | -0.354 | 1.63e-4 |
| Cst7 | -0.373 | 6.31e-10 |
| Gpnmb | -0.749 | 0.0101 |
| Clec7a | -0.549 | 1.49e-11 |
| Itgax | -0.636 | 3.99e-38 |
| Hif1a | -0.544 | 1.81e-10 |
| Isg15 | +0.836 | 7.47e-5 |
| Ifit1 | +0.500 | 0.00739 |

Ctsb, Ctsd and Lamp1 were not significant in this combo contrast (adjusted p=0.148, 0.313 and 0.231). Therefore the result should be described as selective modulation of disease-associated and immune programs, not broad reversal of the lysosomal program.

The observed Mitf and Tfe3 log2FCs correspond to approximately 79.1% and 52.6% lower transcript abundance, respectively (calculated as 1 - 2^log2FC). The paper reports 80% and 56% reduction.

## Reproduction gap and method correction

The paper reports 444 downregulated and 482 upregulated genes after combined Mitf+Tfe3 depletion (926 total; adjusted p<0.05). Run #29 identified 1,301. This difference is unresolved and must not be presented as an exact reproduction.

The published methods specify Kallisto pseudoalignment, tximport, DESeq2 v1.36.0, design `~batch + treatment`, and filtering genes with a sum of normalized counts >50 in each treatment group. The first WT analysis used an unblocked design, and the original raw supplementary count matrices are not the original Kallisto abundance files.

The updated WT and SgshKO scripts now use `~aso_group + intervention` as the primary batch-adjusted design and apply the per-treatment normalized-count sum >50 filter. The unblocked WT model is retained only as a sensitivity analysis. This is closer to the published method, but exact reproduction still requires the original Kallisto abundance files or author-provided inputs and the same tximport workflow.

## Interpretation boundaries

- Cnr2 mRNA is not CB2 protein abundance, receptor activation, ligand tone or causal proof.
- The combined intervention cannot separate Mitf-specific from Tfe3-specific effects.
- A reduction in selected disease-associated genes does not prove complete state reversal.
- Gpr18 is not significantly altered in the older baseline comparisons in the selected transcript feature; this does not establish biological irrelevance.
- Baseline and ASO arms differ in design and should not be combined into one factorial model.
- The baseline matrix uses transcript/feature identifiers; gene-level claims require validated annotation and careful isoform aggregation.

## Next steps

1. Complete and inspect GitHub Actions run #33 using the corrected batch-aware WT model and normalized-count filter.
2. Compare the updated WT and SgshKO results with the Run #29 outputs; retain both for audit.
3. Reconcile the 926-versus-1,301 discrepancy using the exact published tximport workflow and filtering.
4. Quantify overlap between baseline SGSH-upregulated genes and combo-ASO-downregulated genes using harmonized gene IDs and the paper's stated cutoffs.
5. Test Cnr2/Gpr18 patterns in independent microglia datasets before making broader ECS claims.

## Reproducibility

- [GSE278449 GEO record](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE278449)
- [Published article](https://doi.org/10.1016/j.immuni.2026.07.008)
- [Run #29 artifact and logs](https://github.com/MarcelMolitor/MarcelMolitor.github.io/actions/runs/47721356651)
- [Reanalysis README and scripts](./GSE278449_REANALYSIS_README.md)
- [Updated WT ASO runner](./run_gse278449_wt_aso_deseq2.R)
- [Updated SgshKO combo runner](./run_gse278449_sgshko_combo_deseq2.R)

**License:** CC BY 4.0 for MOLITOR-authored analysis notes and derived reports. Original GEO data and published article remain subject to their own terms.


## Update 2026-12-07 — batch-adjusted Run #33

The latest successful run is GitHub Actions run #33: https://github.com/MarcelMolitor/MarcelMolitor.github.io/actions/runs/47722401738 . Its artifact is `GSE278449-reanalysis-33` (SHA256 digest `f4d78812e518e697c1188c887f9571d6600f6d36b83d2b5af05161f1403ab4f`).

### Method update
The WT primary DESeq2 model now uses `~aso_group + intervention`, with the unblocked model retained as sensitivity analysis. The SgshKO combo model uses `~aso_group + intervention`. Both use the paper-aligned normalized-count sum >50 filter per treatment group. This provisionally maps GEO `aso_group` to the paper's batch term; that mapping still needs confirmation against supplementary metadata.

The published methods specify Kallisto pseudoalignment, tximport v1.24.0, DESeq2 v1.36.0, design `~batch + treatment`, and the normalized-count filter. Our input remains the GEO supplementary count matrices rather than the original Kallisto abundance files. Therefore this is method-aligned, but not an exact reproduction.

### Updated WT single-factor contrasts
At FDR <0.05, batch-adjusted results contain 1,318 MITF-ASO, 212 TFEB-ASO and 402 TFE3-ASO significant genes. Under the stricter FC>2 and FDR<0.05 threshold these become 27, 5 and 15, respectively. Target knockdown is confirmed at transcript level: Mitf log2FC -4.813, Tfeb -3.234, Tfe3 -2.371.

Selected ECS/lysosomal markers:
- MITF-ASO: Cnr2 +0.242 (FDR 0.0527; not significant); Ctsb +0.821, Ctsd +0.503, Lamp1 +0.524, Cst7 +1.460 (all FDR <0.05).
- TFEB-ASO: Cnr2 +0.059 (not significant); Ctsb +0.282, Ctsd +0.181 and Lamp1 +0.150 (FDR <0.05); Cst7 not significant.
- TFE3-ASO: Cnr2 +0.049 (not significant); Ctsb +0.406, Ctsd +0.389 and Cst7 +1.176 (FDR <0.05); Lamp1 not significant.

### SgshKO combo result
At FDR <0.05, 1,301 genes are significant (729 up, 572 down); only 11 pass the additional FC>2 threshold. Cnr2 decreases (log2FC -0.354, FDR 1.63e-4), as do Cst7, Gpnmb, Clec7a, Itgax and Hif1a. Ctsb, Ctsd and Lamp1 are not significant in this contrast. This is selective modulation, not global reversal of all lysosomal genes.

### Replication status
The paper reports 444 downregulated and 482 upregulated genes after combined Mitf+Tfe3 depletion (FDR<0.05), whereas our current count is 1,301. Exact reproduction remains unresolved because of input provenance, transcript-to-gene aggregation, batch mapping and filter implementation. Do not call these results an exact replication.

The exploratory baseline/combo overlap is documented in `GSE278449_REANALYSIS_README.md`; it uses provisional alias mapping and must be treated as a screening analysis only.
