# PILRA genotype context of the MGLL stimulus contrast
2026-12-03 · MOLITOR Research · post hoc descriptive analysis.

Source [GSE255658](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE255658), PMID 41337541. Use original normalized CPM workbook, five batches per genotype; verify one LPS, IFN and untreated sample per batch. Within-batch log2((LPS CPM+0.5)/(IFN CPM+0.5)); report median by genotype. No assumption of donor independence or inference of genotype effect.

| Gene | WT median | PILRA KO median | WT positive /5 | KO positive /5 |
|---|---:|---:|---:|---:|
| MGLL | +1.728 | +0.938 | 5 | 5 |
| ABHD6 | -0.903 | -0.111 | 0 | 2 |
| ABHD12 | -0.535 | -0.694 | 0 | 0 |

MGLL remains positive in all ten genotype-specific batches; the KO median is smaller. ABHD6 direction is mixed in KO. Joint expected sign pattern occurs in WT 5/5, KO 3/5 (MGLL and ABHD12 directions invariant). Same dataset, small repeated experiments; no validated genotype interaction, protein activity, clinical effects or scientific novelty. Compare [WT previous screen](gse255658-ecs-batch-panel-report.md). No pooling across studies.

[Code](gse255658_pilra_mgll.py) · [Results](gse255658-pilra-mgll-results.json). Run `python3 gse255658_pilra_mgll.py processed.xlsx` with openpyxl and original workbook. Own report and aggregates CC BY 4.0; third-party data and code not relicensed.
