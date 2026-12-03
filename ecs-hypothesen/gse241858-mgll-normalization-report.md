# Short-time MGLL normalization and untreated-control sensitivity
2026-12-03 · MOLITOR Research · post hoc descriptive analysis.

Reuse the three WT complete title keys in [GSE241858](gse241858-triad-report.md), 9 samples total. Compare within-title MGLL log2 ratios (positive raw counts, no pseudocount) under raw counts, library-row sum, median-ratio (15,205 all-positive reference rows) and positive upper-quartile factors, geometrically centered. No fitted differential expression model.

| Scaling | LPS/control median log2 (positive/3) | IFN/control | LPS/IFN |
|---|---:|---:|---:|
| Raw | +0.936 (2) | +0.139 (2) | +0.699 (3) |
| Library sum | +0.132 (3) | -0.196 (0) | +0.289 (3) |
| Median ratio | +0.175 (3) | -0.120 (0) | +0.294 (3) |
| Upper quartile | +0.217 (2) | -0.159 (0) | +0.377 (3) |

Direct LPS–IFN is positive in all three title keys under all four methods. Relative to untreated controls, normalized medians rise for LPS and fall for IFN; raw IFN count median instead rises. This reinforces the importance of scaling and supports the descriptive relative-abundance contrast, not absolute transcript number. Prior screens GSE249315 and GSE255658 have the same median direction. No controlled time course, donor independence, statistical inference, protein activity, causal or novelty claim.

[Code](gse241858_mgll_normalization.py) · [Results](gse241858-mgll-normalization-results.json). Same source as primary report; run `python3 gse241858_mgll_normalization.py counts.gz` with NumPy. Own report and derived aggregates CC BY 4.0; source material and code not relicensed.
