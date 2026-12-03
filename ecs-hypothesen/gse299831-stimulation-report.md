# GPR55 and CNR2 in stimulated human iTF-microglia
2026-12-03 · MOLITOR Research · descriptive secondary analysis.

[Plan](gse299831-stimulation-plan.md), commit 912b46c8498ae3a83d5ee602a03879b6fb760de7 before target inspection. Source [GSE299831](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE299831), PMID 42338472. Day-18 KOLF2.1J iTF-microglia, three untreated and three combined LPS+IFNG 24h samples. Six iPSC samples are exploratory comparators. All 12 matrix columns and unique symbol rows verified. GEO sample titles and series description differ in LPS concentration units; no dose-specific inference is made.

| Gene | Untreated median CPM | Stimulated median CPM | Positive pairs /9 |
|---|---:|---:|---:|
| GPR55 | 0.12129 | 0.17850 | 6 |
| CNR2 | 0.18379 | 0.32079 | 5 |
| CXCL10 | 1.54382 | 6604.52999 | 9 |
| NFKBIA | 75.53684 | 345.53761 | 9 |

GPR55 raw counts 1,3,5 versus 4,9,2; CNR2 9,4,5 versus 1,9,9. Both receptor group medians rise modestly in CPM; the paired cross-group comparisons are inconsistent. Strong contextual marker response does not imply a receptor-specific effect. This does not support a universal opposing receptor response or GPR55 as a robust inflammatory marker in this model. No separation of LPS and IFNG effects, no donor-level inference, no p-values, no protein or function measured. Pair comparisons reuse samples. Source count row sums used for CPM, not total aligned reads.

[Code](gse299831_stimulation.py) · [Results and checksum](gse299831-stimulation-results.json). Download GSE299831_RNAseq_raw_counts.txt.gz from GEO, rename counts.gz and run `python3 gse299831_stimulation.py counts.gz`. Identical repeat output verified. Own report and derived aggregates CC BY 4.0; third-party material and code not relicensed.
