# ABHD6 baseline association: cross-model sensitivity
2026-12-03 · MOLITOR Research · post hoc descriptive comparison.

[GSE255658](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE255658), five WT iPSC-microglia batches, separately stimulated for 24h. Use author-normalized CPM from [prior extraction](gse255658-mgll-results.json), verifying original workbook SHA256 and batch labels. Compare untreated ABHD6 with signed LPS–IFN contrasts as in [GSE249315 component exclusion](gse249315-abhd6-component-report.md). Equal-weight scores use log2(CPM+p) differences; Spearman ranks across batches, leave one batch out.

| Outcome | Primary human rho (38 title keys) | iPSC rho (5 batches) | iPSC leave-one-out range |
|---|---:|---:|---:|
| Full score | +0.350 | +0.205 | -0.632 to +0.632 |
| Without ABHD6 | +0.071 | +0.205 | -0.632 to +0.632 |
| Negative ABHD6 contrast | +0.458 | -0.154 | -0.738 to +0.316 |

At p=0.5; iPSC ranks identical at 0.1 and 1.0. The specific ABHD6 association does not reproduce directionally in these five batches, and leave-one-batch-out values are unstable. This weakens a transferable predictor hypothesis but does not prove absence of association. Small sample size, tied baseline ranks, different cell models, timing and normalization prevent definitive conclusions. No donor inference, activity or causal claims.

[Code](gse255658_abhd6_baseline.py) · [Results](gse255658-abhd6-baseline-results.json). Run `python3 gse255658_abhd6_baseline.py processed.xlsx gse255658-mgll-results.json` with original workbook and prior extraction. Repeated output identical. Own report and derived aggregates CC BY 4.0; source data and code not relicensed.
