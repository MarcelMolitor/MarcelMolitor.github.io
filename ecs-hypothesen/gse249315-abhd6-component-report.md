# ABHD6 baseline association: component exclusion sensitivity
2026-12-03 · MOLITOR Research · post hoc same-dataset analysis.

Reuse [GSE249315 baseline screen](gse249315-triad-baseline-report.md), 38 donor-title keys, 62 common region sets. Compare untreated ABHD6 log2(CPM+p) with full score (MGLL−ABHD6−ABHD12 LPS–IFN contrasts)/3, score excluding ABHD6 (MGLL−ABHD12)/2, and individual signed gene contrasts. All values descriptive Spearman correlations.

| Outcome at p=0.5 | rho |
|---|---:|
| Full score | +0.350 |
| Without ABHD6 | +0.071 |
| MGLL contrast | +0.126 |
| Negative ABHD6 contrast | +0.458 |
| Negative ABHD12 contrast | -0.021 |

At p=0.1–1.0 the exclusion correlation remains 0.068–0.076, whereas the negative ABHD6 contrast association is 0.444–0.471. The original full-score association appears largely concentrated in the ABHD6 component; evidence for baseline ABHD6 as a broader metabolic-pattern predictor is weak. Baseline and contrast use separate conditions but share gene identity, biology and normalization; no claim of mathematical circularity or causal mechanism. No inference, independent validation or individual records; title-derived donor mapping remains incomplete.

[Code](gse249315_abhd6_component.py) · [Results](gse249315-abhd6-component-results.json). Same inputs as baseline report, run `python3 gse249315_abhd6_component.py /path/to/files`. Own report and aggregates CC BY 4.0; code and third-party materials not relicensed.
