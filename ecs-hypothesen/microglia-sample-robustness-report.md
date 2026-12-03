# Sample-level robustness of GPR55 and CNR2 detection contrasts
2026-12-03 · Exploratory post hoc secondary analysis by MOLITOR Research.

## Method
Use published aggregate results from [GSE139193](gse139193-single-cell-results.json), derived from [GEO GSE139193](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE139193). Compare four transplanted samples with two in-vitro samples from one iPSC line at each of three human UMI thresholds (500, 1000, 2000). Calculate all eight cross-condition differences in aggregate human counts per million (CPM) and six leave-one-sample-out differences of group medians. The comparisons reuse samples and thresholds; they are not independent tests. No p-values or confidence intervals are claimed.

## Results
| Human UMI threshold | Gene | Positive cross-group differences | Positive leave-one-out median differences | Leave-one-out range (CPM) |
|---:|---|---:|---:|---:|
| 500 | GPR55 | 8/8 | 6/6 | +0.347 to +0.464 |
| 1000 | GPR55 | 8/8 | 6/6 | +0.351 to +0.435 |
| 2000 | GPR55 | 8/8 | 6/6 | +0.371 to +0.399 |
| 500 | CNR2 | 4/8 | 4/6 | −0.487 to +2.814 |
| 1000 | CNR2 | 4/8 | 4/6 | −0.483 to +2.857 |
| 2000 | CNR2 | 4/8 | 4/6 | −0.468 to +2.448 |

The descriptive GPR55 separation does not depend on retaining any one sample and persists across all three filters; CNR2 group-median direction can reverse when a single sample is omitted. This prioritizes GPR55 for independent validation rather than a universal opposing or coordinated receptor pattern.

## Limitations
The analysis is post hoc, reuses the same six samples and nested thresholds, and does not control for cell composition, sequencing depth, ambient RNA, batch, or transplantation-related confounding. GPR55 detection is sparse; no receptor protein or activity was measured. The independent transplant-only dataset GSE133433 cannot reproduce the environment contrast because it lacks in-vitro controls. The result is not evidence of causation or biological novelty.

## Reproducibility
Run `python3 microglia_sample_robustness.py` adjacent to the original aggregate JSON. [Code](microglia_sample_robustness.py) · [Full output](microglia-sample-robustness-results.json) · [Original analysis](gse139193-single-cell-report.md).

Original report and derived aggregate output: CC BY 4.0; third-party material and code are not relicensed by this notice.
