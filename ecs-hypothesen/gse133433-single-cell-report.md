# GSE133433 — independent xenograft single-cell receptor detection
2026-12-03. Exploratory secondary analysis; not direct replication of environment contrast or confirmed biological discovery.

[Source](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE133433), Hasselmann et al. (2019). Four transplant-only samples, one named human iPSC line, two MITRG and two 5X-MITRG hosts. [Plan](gse133433-single-cell-plan.md) recorded before target counts. The count matrices contain human Ensembl features only; mouse-barcode lists were applied (overlap per sample 58, 1252, 58, 25). Human/mouse fraction cannot be independently calculated from human-only matrices. No in-vitro controls, no host genotype comparisons.

Primary 1000 human UMI threshold, with and without detection of >=2 of P2RY12, TMEM119, AIF1, CX3CR1:

| Filter | Eligible barcodes | GPR55 positive | CNR2 positive | Both positive | GPR55 >1 UMI |
|---|---:|---:|---:|---:|---:|
| No marker filter | 24,651 | 31 | 17 | 0 | 1 |
| >=2 markers | 23,122 | 31 | 16 | 0 | 1 |

GPR55 detected in all four samples, but simultaneous barcode GPR55/CNR2 detection was absent at all tested depth/marker thresholds. At >=2 markers, 2000 UMI, 19,886 barcodes, 30 GPR55+ and 16 CNR2+, zero both-positive. These are descriptive counts, not independent biological replicates. Rare positive UMIs may arise from ambient RNA or other technical effects; zero co-detection may arise from sparse counts, so absence of same-cell expression or receptor interaction cannot be inferred. Marker filter is not full annotation.

Compared with [GSE139193](gse139193-single-cell-report.md), GPR55 rarity is consistent descriptively; the two previously observed double-positive barcodes were not reproduced in this dataset. Different source lines, host age and assays preclude a pooled comparison. No receptor protein/activity measured, scientific novelty unconfirmed.

[Code](gse133433_single_cell_screen.py) · [Aggregate JSON and checksums](gse133433-single-cell-results.json). Download https://ftp.ncbi.nlm.nih.gov/geo/series/GSE133nnn/GSE133433/suppl/GSE133433_RAW.tar as raw.tar and https://ftp.ncbi.nlm.nih.gov/geo/series/GSE133nnn/GSE133433/soft/GSE133433_family.soft.gz as family.gz; run `python3 gse133433_single_cell_screen.py /path/to/files` with NumPy/SciPy. No barcode-level records released.
