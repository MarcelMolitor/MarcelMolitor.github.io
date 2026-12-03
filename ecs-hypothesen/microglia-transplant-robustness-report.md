# GPR55 and CNR2: two-study transplant sensitivity screen
2026-12-03 · Post-result exploratory sensitivity, not independent validation.

Inputs: [GSE139192](gse139192-environment-report.md) (six samples/group, 60 days) and [GSE133432](gse133432-environment-report.md) (three samples/group, DPBS controls). No pooling of studies. Exact count-file hashes in result JSON; identical group selections to original reports. Thresholds chosen for descriptive sensitivity after seeing initial results, not calibrated detection limits.

| Study | GPR55 median CPM in vitro → transplanted | CNR2 median CPM in vitro → transplanted | GPR55 ≥10 reported counts in vitro → transplanted | GPR55 ≥0.5 CPM in vitro → transplanted |
|---|---|---|---|---|
| GSE139192 | 0.0146 → 0.6754 | 0.5877 → 0.1432 | 0/6 → 6/6 | 0/6 → 4/6 |
| GSE133432 | 0.0465 → 0.3670 | 3.4697 → 0.7055 | 0/3 → 2/3 | 0/3 → 1/3 |

At ≥1 CPM all selected samples in both studies are below threshold for GPR55. The source files contain reported counts, which may be fractional (GSE133432); they are not necessarily integer sequencing reads. At lower thresholds the directional pattern persists in both datasets, but sensitivity is substantial.

**Candidate observation:** In both selected comparisons GPR55 median CPM is higher after transplantation while CNR2 median CPM is lower. This is a descriptive opposite-direction pattern, not measured receptor interaction, a molecular switch or a proven universal effect. The contrast was recognized after prior analyses. Different cell lines, sample preparations, selection and library characteristics remain confounded; no donor-level inference or causal effects. Neither dataset measured receptor protein or activity. Prior mouse microglia work described context-dependent receptor expression (https://doi.org/10.1016/j.febslet.2009.05.028); the precise human transplantation pattern is not established as novel by a limited search.

[Code](microglia_transplant_robustness.py) · [Aggregate JSON](microglia-transplant-robustness-results.json). Download exact count matrices per linked dataset reports, rename to counts.gz in separate folders; run `python3 microglia_transplant_robustness.py /path/to/GSE139192 /path/to/GSE133432`.

Next: register a future independent matched-model analysis and verify target abundance and receptor function; retain negative and threshold-sensitive findings. Do not claim a discovery without stronger evidence.
