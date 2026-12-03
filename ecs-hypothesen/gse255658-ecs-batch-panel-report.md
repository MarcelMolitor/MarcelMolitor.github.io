# Batch-matched transfer of the 2-AG-associated transcript panel
2026-12-03 · MOLITOR Research · exploratory post hoc comparison.

[GSE255658](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE255658), five WT iPSC-microglia batches, 24h separate LPS and IFN conditions. Match the author batch labels using original workbook annotations and the previously extracted [counts and CPM](gse255658-mgll-results.json). Compare five genes to the prior [primary human GSE249315 panel](gse249315-ecs-regional-panel-report.md). Within-batch log2((LPS CPM+0.5)/(IFN CPM+0.5)); median across batches. Primary human comparison uses matched region sets averaged by donor-title keys; estimators and normalization differ.

| Gene | Primary human median log2 contrast | iPSC median log2 contrast | iPSC positive/negative batches |
|---|---:|---:|---:|
| MGLL | +0.338 | +1.728 | 5/0 |
| DAGLA | +0.131 | -0.488 | 1/4 |
| DAGLB | -0.417 | +0.103 | 3/2 |
| ABHD6 | -0.562 | -0.903 | 0/5 |
| ABHD12 | -0.239 | -0.535 | 0/5 |

Three of five gene directions agree descriptively; DAGLA and DAGLB do not. MGLL positive, ABHD6 and ABHD12 negative in all five iPSC batches. Thus a narrower hydrolysis-associated transcriptional pattern is supported across these models, not the full panel. Both data sets were previously inspected for related targets, so this is not a blinded independent validation. No donor independence, statistical tests, lipid flux, enzyme activity or novelty established. Stimulus duration, cell model, normalization and sample composition differ.

[Code](gse255658_ecs_batch_panel.py) · [Results](gse255658-ecs-batch-panel-results.json). Run `python3 gse255658_ecs_batch_panel.py processed.xlsx gse255658-mgll-results.json`. Original workbook hash verified; repeat output identical. Own report and aggregates CC BY 4.0; source material and code not relicensed.
