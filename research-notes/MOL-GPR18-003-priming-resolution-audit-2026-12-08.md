# MOL-GPR18-003 — priming and resolution: evidence boundary audit

2026-12-08. Secondary arithmetic summary of archived source extracts and interaction estimates. No new raw-data fit or independent literature verification.

The archived [GSE319753 source audit](gse173337-network-audit-2026-12-06/gse319753-source-gene-audit.md) reports 141 decreased and 119 increased DEGs at 24 h following zymosan, n=3 per genotype, FDR<0.05, in sorted resolution-phase peritoneal macrophages. Of these 260 reported DEGs, 54.23% decreased and 45.77% increased. These proportions describe selected significant genes, not all expressed genes or pathway enrichment. The single RNA-seq timepoint cannot establish a temporal transition. The archived [priming literature update](gpr18-inflammatory-priming-resolution-literature-update.md) describes TLR/NF-kB and IFN-gamma/IRF1 induction of Gpr18 from the same paper (DOI 10.1073/pnas.2612173123). Neither macrophage result is an independent microglial replication.

## Archived GSE173337 slope sensitivity

Source [CSV](gse173337-network-audit-2026-12-06/MOLITOR_GSE173337_GPR18_NLRC5_interactions.csv), pinned at d652bf312f3d8f196065f511517fb97bf4289e2a. Reconstruct KO-labelled slope as WT slope plus slope difference, with no new uncertainty estimate.

| Matrix | Test | WT slope | KO-labelled slope | p | BH q (six tests) |
|---|---|---:|---:|---:|---:|
| corrected | slope_by_treatment | NA | NA | 0.79931 | 0.79931 |
| corrected | slope_by_8_cells | NA | NA | 0.24901 | 0.49801 |
| corrected | slope_by_genotype | 0.94552 | 0.37734 | 0.03857 | 0.11572 |
| lognorm | slope_by_treatment | NA | NA | 0.42581 | 0.51097 |
| lognorm | slope_by_8_cells | NA | NA | 0.33595 | 0.50393 |
| lognorm | slope_by_genotype | 0.74906 | 0.17860 | 0.01871 | 0.11225 |

None of the six tests passes q<0.05. Nominal genotype slope differences do not survive the archived correction. The two representations reuse the same samples. Genotype and strain are confounded. These tests concern GPR18–NLRC5 association, not GPR18 induction, resolution or a time-course interaction. No evidence of heterogeneity is not equivalence.

Next: verify GSE319753 counts and metadata; compare its late macrophage endpoint with a separate matched stimulus-by-time experiment, including baseline, early and late measurements, and receptor-specific perturbation. Do not equate late-state expression with resolution kinetics. Use biological-unit interaction estimates; distinguish Gpr18 induction from receptor function. Original hypothesis remains unvalidated.
