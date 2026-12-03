# MGLL stimulus-specific transfer screen in GSE255658
2026-12-03 · MOLITOR Research · descriptive secondary analysis.

[Prospective plan](gse255658-mgll-plan.md), commit 5de1331d6c659f6c13d9bf6077c0f0d96d1068b2 before target inspection. [GSE255658](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE255658): WT iPSC-derived microglia, five sample labels per condition, author normalized CPM. Separate 24h LPS and IFN contrasts, no PILRA KO samples.

| Gene | Untreated median CPM | LPS | IFN |
|---|---:|---:|---:|
| MGLL | 69 | 210 | 54 |
| DAGLA | 9.5 | 7.7 | 8.5 |
| DAGLB | 8.9 | 13 | 9.9 |
| ABHD6 | 20 | 11 | 20 |
| ABHD12 | 71 | 53 | 81 |
| NAPEPLD | 7.4 | 5.1 | 4.8 |
| FAAH | 0.21 | 0.49 | 0.19 |
| CNR1 | 0.21 | 0 | 0.42 |
| CXCL10 | 6 | 330 | 130 |
| NFKBIA | 190 | 1300 | 200 |

Primary prediction of lower MGLL under LPS is contradicted: 25/25 cross-condition pair differences positive, raw counts 840–1300 vs 270–490 untreated. IFN shows 20/25 negative pairs, none tied. Previous GSE299831 combined LPS+IFNG results showed lower MGLL. Across separate studies and models the contrast does not isolate stimulus interaction; different differentiation, cell line and preparation can contribute. No pooled inference, donor independence, statistical tests, flux, enzyme activity or novelty claim. CXCL10 and NFKBIA provide response context, not an independent validation of receptor biology.

[Code](gse255658_mgll_transfer.py) · [Results](gse255658-mgll-results.json). Download GSE255658_processed_counts.xlsx from GEO, rename processed.xlsx. Run `python3 gse255658_mgll_transfer.py processed.xlsx` with openpyxl. Own report and derived aggregates CC BY 4.0; no relicensing of source data or code.
