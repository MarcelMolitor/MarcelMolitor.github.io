# DATA-21 — Published six-hour differential expression context

2026-12-02. Descriptive extraction from the user-supplied original supplementary workbook 41467_2025_61670_MOESM4_ESM.xlsx, associated with https://doi.org/10.1038/s41467-025-61670-9. Ten worksheets, all labeled Ctrl_vs_[stimulus] (6 hours). CNR2 ENSG00000188822 and PTGS2 ENSG00000073756 matched by symbol and Ensembl ID. Values are the authors' reported log2FoldChange, rounded to four decimals; adjusted p-values (padj) are as stored. No model was refitted.

| Stimulus label | CNR2 log2FC | PTGS2 log2FC | CNR2 padj | PTGS2 padj |
|---|---:|---:|---:|---:|
| IFNB | -2.0652 | 1.5344 | 2.62100577958963e-54 | 8.48933020070158e-39 |
| IFNG | -1.2735 | 1.9284 | 1.08071055483601e-23 | 2.04898942544176e-52 |
| IL4 | 0.1546 | -1.0722 | 0.23564813842766 | 1.47899344121831e-15 |
| R848 | -1.4791 | 4.196 | 1.40616429714327e-25 | 1.32672692819258e-206 |
| PIC | -1.0632 | 2.227 | 3.41205865266958e-15 | 1.61416366709981e-49 |
| sLPS | -3.1411 | 5.4427 | 1.22937473238809e-89 | 0 |
| P3C | -1.5245 | 4.6255 | 1.54981632040377e-28 | 6.03516496692646e-210 |
| CIL | -3.3584 | 7.0446 | 6.764547010898e-108 | 0 |
| LIL10 | -2.9852 | 4.987 | 7.79050302377035e-85 | 9.51182178908787e-287 |
| MBP | -0.1557 | 1.5862 | 0.240423458093094 | 2.77848841634662e-32 |

Eight of ten conditions have negative CNR2 and positive PTGS2 estimates with both reported padj below 0.05 (IFNB, IFNG, R848, PIC, sLPS, P3C, CIL, LIL10). MBP has the same signs but CNR2 padj is 0.2404. IL4 has the reverse signs, but CNR2 padj is 0.2356. Zero padj values are stored numerical zeros, not proof of exactly zero probability. The workbook contains no matched 24-hour sheets or individual donor metadata. CNR1 and GPR55 were not found by exact gene symbol in these worksheets; absence from the filtered tables is not absence of biological expression. Preserve source contrast labels; direction is as reported in log2FoldChange, not independently reconstructed from count data.

This is descriptive context for DATA-19, not an independent replication, a direct comparison between stimuli, a coexpression test or evidence of receptor activity. The eight-of-ten summary is post hoc and does not provide a new joint significance test. Donor and batch reconciliation remains unresolved.
