# Joint MGLL–ABHD6–ABHD12 transcript-direction screen
2026-12-03 · MOLITOR Research · post hoc exploratory secondary analysis.

[GSE249315](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE249315): same 62 common matched region sets and 38 title-derived donor keys as the [regional panel](gse249315-ecs-regional-panel-report.md). For each gene average within-region log2(CPM+p) LPS minus IFNy differences per donor-title key. Count joint sign patterns in the order MGLL, ABHD6, ABHD12. No donor-level records released.

| Pattern at p=0.5 | Count |
|---|---:|
| + − − | 19 |
| + + − | 4 |
| − − + | 2 |
| + − + | 5 |
| + + + | 3 |
| − + − | 3 |
| − + + | 1 |
| − − − | 1 |

The expected +/−/− pattern occurs in 19/38 keys (50%) at all three pseudocounts 0.1, 0.5 and 1.0. Leave-one-key-out fraction ranges 48.65–51.35%. In GSE255658 each gene had its expected direction in all five matched batches in the [prior batch panel](gse255658-ecs-batch-panel-report.md), implying 5/5 jointly. The primary human pattern is thus heterogeneous, not universal. Prior work distinguishes intracellular versus secreted 2-AG regulation by MGLL and ABHD12 in animal models ([eLife 12345](https://doi.org/10.7554/eLife.12345)); the present data cannot establish that mechanism, enzyme activity, or lipid concentration. Post hoc selection, incomplete donor mapping, model differences, no p-values or confirmed novelty.

[Code](gse249315_ecs_joint_triad.py) · [Results](gse249315-ecs-joint-triad-results.json). Same inputs as regional panel. Execute `python3 gse249315_ecs_joint_triad.py /path/to/files`. Own report and derived aggregates CC BY 4.0; source material and code not relicensed.
