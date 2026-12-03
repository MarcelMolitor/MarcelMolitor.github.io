# GPR55 versus microglial identity markers in GSE226705
2026-12-03 · MOLITOR Research · exploratory post hoc analysis.

Use the author TPM matrix from [GSE226705](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE226705), six groups and 25 samples as in the [primary study screen](gse226705-validation-report.md). Compare GPR55 and CNR2 with P2RY12, TMEM119, SALL1, CX3CR1 and AIF1. The first three are commonly used microglial homeostatic identity markers, while CX3CR1 and AIF1 are broader myeloid-associated markers. No composite maturity score is fitted. All target rows uniquely identified by symbol.

| Gene | 7d | 12d | 3wk | 8wk | Spearman vs ordered time |
|---|---:|---:|---:|---:|---:|
| GPR55 | 0.039 | 0 | 0 | 0.033 | -0.316 |
| CNR2 | 0.209 | 0.354 | 0.089 | 0 | -0.800 |
| P2RY12 | 143.475 | 1387.614 | 5773.049 | 2808.305 | 0.800 |
| TMEM119 | 0.165 | 2.908 | 113.710 | 209.682 | 1.000 |
| SALL1 | 0.086 | 8.214 | 63.122 | 109.268 | 1.000 |
| CX3CR1 | 263.618 | 996.216 | 2149.065 | 1871.273 | 0.800 |
| AIF1 | 1002.668 | 830.593 | 268.052 | 477.976 | -0.800 |

Group median TPM, chronological order of four cross-sectional xenograft groups. GPR55 does not follow the monotonic rise of TMEM119 or SALL1. Thus the endpoint contrast alone is insufficient to propose GPR55 as a general maturation marker. The CNR2 decline is more consistent with time ordering but not monotonic either. No inference from four group medians, no paired longitudinal data, no cell-level association or causal conclusion. Sparse target counts, assay, composition and batch may account for the pattern. Correlations merely descriptive; no p-values reported.

[Code](gse226705_marker_context.py) · [Full results](gse226705-marker-context-results.json). Run `python3 gse226705_marker_context.py tpm.gz` with SciPy and the original TPM file. Identical repeat output verified. Original report and derived aggregates CC BY 4.0; no relicensing of source data or code.
