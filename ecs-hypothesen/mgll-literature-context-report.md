# MGLL stimulus response: literature context and batch sensitivity
2026-12-03 · MOLITOR Research · targeted, non-systematic literature search and post hoc analysis.

Queries: microglia MGLL/MAGL LPS IFN gamma expression; human microglia MGLL LPS increased; GSE249315/GSE255658 MGLL. Most relevant published comparator: PMID 36150252, DOI [10.1016/j.jneuroim.2022.577971](https://doi.org/10.1016/j.jneuroim.2022.577971), reports reduced MGLL mRNA under both stimuli in mouse SIM-A9 microglia. Thus ECS regulation by these stimuli is established, not new. Functional context: [eLife 12345](https://doi.org/10.7554/eLife.12345) describes MGLL/ABHD12 lipid pathway differences; [PMC8522274](https://pmc.ncbi.nlm.nih.gov/articles/PMC8522274/) describes PLCG2/DAGLB/MGLL contributions to prostaglandin production. Neither establishes the human transcript contrast by itself. A limited search cannot establish priority.

## Batch-matched sensitivity
GSE255658 GEO reports five experiments on separate days. Match WT normalized CPM within the five author batch labels (59,63,70,73,77 days in vitro), verifying one sample per treatment per batch against the original annotations and input hash. All five LPS/untreated log2 ratios are positive (median 1.492, range 1.256–1.968); all five IFN/untreated ratios negative (median -0.245, range -0.617 to -0.044). The direction remains in the within-batch comparison. This is a post hoc sensitivity, not independent replication or donor-level inference.

The human primary study [GSE249315](gse249315-mgll-report.md) supports the same directions descriptively, while combined stimulation in [GSE299831](gse299831-ecs-panel-report.md) shows a decline. Differences in species, dose, time, culture and assay prevent attributing the contrast to species or stimulus interaction alone. No enzyme activity, lipid flux or therapeutic outcome inferred.

[Code](gse255658_mgll_batch.py) · [Results](gse255658-mgll-batch-results.json). Run `python3 gse255658_mgll_batch.py processed.xlsx gse255658-mgll-results.json` with openpyxl. Repeat output verified. Own report and derived aggregates CC BY 4.0; third-party data and code not relicensed.
