# Equal-UMI-depth sensitivity of GPR55 and CNR2 detection in GSE139193
2026-12-03 · MOLITOR Research · Post hoc exploratory secondary analysis.

## Method
Reprocess the six original author-filtered matrices from [GSE139193](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE139193) using the [original human fraction and UMI filters](gse139193-single-cell-report.md). For each eligible barcode with H human UMIs and K target UMIs, calculate the expected count after hypothetical uniform sampling without replacement of d UMIs (d=500,1000,2000): d K/H. The probability of at least one target UMI is the hypergeometric survival function at zero. Average over eligible barcodes separately within each sample. This is deterministic count-level rarefaction, not read-level resampling or a simulation of expression biology. Equal-barcode-weight CPM is 1e6 times mean(K/H). Unlike aggregate CPM, each eligible barcode has equal weight. Compare sample medians descriptively, without pooled inference.

## Results
| UMI depth | Gene | In-vitro sample median equal-weight CPM | Transplant sample median equal-weight CPM | Positive cross-condition pairs |
|---:|---|---:|---:|---:|
| 500 | GPR55 | 0.015509 | 0.358278 | 8/8 |
| 1000 | GPR55 | 0.015845 | 0.384365 | 8/8 |
| 2000 | GPR55 | 0.016414 | 0.457999 | 8/8 |
| 500 | CNR2 | 1.036785 | 2.335809 | 4/8 |
| 1000 | CNR2 | 1.061108 | 2.499937 | 4/8 |
| 2000 | CNR2 | 0.958444 | 1.796055 | 4/8 |

GPR55 remains directionally separated after equal barcode weighting. CNR2 remains heterogeneous. At 1000 UMI depth, GPR55 expected detectable fractions are 0.0257–0.0510% in the four transplant samples and 0–0.00317% in the two in-vitro samples. These fractions are mathematical expectations under the sampling model, not observed cell-positive fractions. Source file SHA256 hashes, eligible barcode counts and original aggregate CPM all match the prior analysis.

## Limits
Nested thresholds and repeated sample pairs are not independent. Count-level rarefaction does not correct capture efficiency, ambient RNA, doublets, cell composition, batch or differences in original RNA content. The target signal is extremely sparse. This does not constitute independent replication, causality, receptor activity, or biological novelty.

[Code](gse139193_depth_standardization.py) · [Full aggregate output](gse139193-depth-standardization-results.json). Run `python3 gse139193_depth_standardization.py /path/to/files` using the original inputs documented in the [primary report](gse139193-single-cell-report.md); NumPy and SciPy versions in output. Original report and derived aggregates: CC BY 4.0; code and third-party material are not relicensed by this notice.
