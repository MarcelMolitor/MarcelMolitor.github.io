# Inflammatory response marker context of the MGLL–ABHD6–ABHD12 pattern
2026-12-03 · MOLITOR Research · post hoc exploratory analysis.

Reuse the 62 matched region sets and 38 donor-title keys in [GSE249315](gse249315-ecs-joint-triad-report.md). For each gene compute within-region log2(CPM+p) LPS minus IFNy, averaging across regions per key. Compare CXCL10 and NFKBIA contrasts between the 19 keys with joint MGLL+/ABHD6-/ABHD12- signs and the other 19. Define a descriptive directional score (MGLL contrast minus ABHD6 contrast minus ABHD12 contrast)/3, and report Spearman rank correlation with each marker contrast. The score is not validated and is not an enzyme activity measure.

| Marker | Median contrast, triad | Median contrast, other | Spearman with score |
|---|---:|---:|---:|
| CXCL10 | -5.928 | -5.437 | -0.001 |
| NFKBIA | +0.649 | +0.640 | +0.108 |

At p=0.5; correlations across p=0.1,0.5,1.0 range approximately 0.000 to -0.001 for CXCL10 and 0.108–0.136 for NFKBIA. This descriptive screen finds no strong monotonic association with either of the chosen marker contrasts. It cannot exclude association with inflammation generally, other markers, baseline expression, nonlinear effects or different sampling times. CXCL10 response is stimulus- and time-dependent (https://pmc.ncbi.nlm.nih.gov/articles/PMC12894321/). These are LPS-versus-IFN contrasts, not a general inflammation severity score. Same dataset, post hoc selection, incomplete donor mapping, no inferential or causal claims.

[Code](gse249315_triad_marker_context.py) · [Results](gse249315-triad-marker-context-results.json). Use same inputs as joint triad report and run `python3 gse249315_triad_marker_context.py /path/to/files`. Own report and aggregates CC BY 4.0; source material and code not relicensed.
