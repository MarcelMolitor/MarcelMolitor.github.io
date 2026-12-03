# GPR55/CNR2 sparse single-cell detection: conditional overlap benchmark
2026-12-03. Post-result descriptive mathematical reference, not a test of biological co-expression.

Inputs: [GSE139193](gse139193-single-cell-report.md) and [GSE133433](gse133433-single-cell-report.md), primary 1000 human UMI filters without marker selection. For each sample, conditional on observed numbers N eligible, A GPR55-positive and B CNR2-positive barcodes, the hypothetical random placement of B detections among N barcodes gives an overlap with hypergeometric distribution (N,A,B). Convolve distributions within the stated study/condition, without pooling studies, to illustrate sparsity. Expected overlap = sum(A*B/N). The calculation assumes independent random placement within each sample; real data violate this through unequal depth, differences in cell identity, dropout, ambient RNA and doublets. These are reference probabilities, not inferential p-values or estimates of biological co-expression.

| Study / group | Observed double-positive | Hypothetical expected overlap | Probability of zero under reference |
|---|---:|---:|---:|
| GSE139193 transplanted | 2 | 0.27362 | 0.75844 |
| GSE139193 in vitro | 0 | 0.00639 | 0.99361 |
| GSE133433 transplanted | 0 | 0.02084 | 0.97936 |

The latter zero is unsurprising under this simplistic reference. The two first-study double-positive barcodes do not establish an enrichment effect or receptor interaction. The probability of two or more under the reference for the first transplanted group is 0.02964, but **must not be treated as a scientific significance test**; depth and other confounders are not adjusted, candidate selection was post hoc, and all GPR55 positive barcodes in that group have a single target UMI. The independent dataset has particularly sparse CNR2 detection.

[Code](codetection_reference.py) · [Results](codetection-reference-results.json). Execute `python3 codetection_reference.py` beside the two source aggregate result JSONs; Python standard library only. Independently computed in JavaScript and Python, agreeing to floating point precision.

Decision: do not claim a replicated co-expression or interaction finding. Targeted orthogonal measurement (or a deeper, appropriately annotated independent dataset) is necessary.
