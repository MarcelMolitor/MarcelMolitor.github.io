# GSE139193 — single-cell follow-up of GPR55/CNR2 detection
2026-12-03 · Exploratory secondary analysis, same parent study as bulk GSE139192; not independent validation.

[GEO source](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE139193), six author-filtered 10x matrices at 60 days, four transplanted and two in-vitro samples from one iPSC line. [Plan](gse139193-single-cell-plan.md) committed before target count inspection. Human/mouse feature IDs distinguished; eGFP excluded, at least 90% human endogenous gene UMIs and >=1000 human UMIs required. No additional cell-type or doublet identification performed. Data were processed directly from the author's published matrices.

| Condition | Samples | Eligible barcodes | GPR55 positive | CNR2 positive | Both positive |
|---|---:|---:|---:|---:|---:|
| In vitro | 2 | 13,534 | 1 | 57 | 0 |
| Transplanted | 4 | 19,090 | 25 | 157 | 2 |

Counts are descriptive totals, not independent replicates. The sample-level median aggregate human CPM was GPR55 0.0137 (in vitro) vs 0.4071 (transplanted), CNR2 0.8562 vs 2.0428. GPR55 positive in each of four transplanted samples, and one of two in vitro samples; two barcodes were positive for both genes across two transplanted samples. Each GPR55-positive barcode had one GPR55 UMI at the primary threshold. Ambient RNA, doublets, read depth and cell selection remain possible explanations. Zero counts do not establish absence; verified same-cell transcription and receptor protein are not established.

**Important counter-observation:** GPR55 direction agrees with prior bulk screen; CNR2 median aggregate CPM here is higher rather than lower after transplantation, with substantial between-sample heterogeneity (0–5.510 CPM). Thus a universal opposing GPR55/CNR2 pattern is not supported. The GPR55 direction and rare co-detection remain at thresholds 500 and 2000 human UMIs (per-sample data in JSON). No cell-level p-values or biological independence claims, no pooling across studies.

## Reproduction
[Code](gse139193_single_cell_screen.py) · [Aggregate per-sample results and checksums](gse139193-single-cell-results.json). Inputs:
- https://ftp.ncbi.nlm.nih.gov/geo/series/GSE139nnn/GSE139193/suppl/GSE139193_RAW.tar → raw.tar
- https://ftp.ncbi.nlm.nih.gov/geo/series/GSE139nnn/GSE139193/soft/GSE139193_family.soft.gz → family.gz

Run `python3 gse139193_single_cell_screen.py /path/to/files` using NumPy and SciPy (versions recorded). No barcode-level data published.
