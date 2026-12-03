# GSE178846 — GPR55/CNR2 model screen in a uniformly reprocessed matrix
2026-12-03 · Exploratory descriptive secondary analysis. No scientific novelty, functional receptor activity or causal relationship established.

[Original GEO dataset](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE178846) combines newly generated iPSdMiG from three named lines and reprocessed external datasets (Abud GSE89189 and Galatro GSE99074), alongside other cell types. Raw matrix: 82 columns. Sample names matched the GEO SOFT metadata and author accession spreadsheet. The seven previously selected targets were defined in the [plan](gse178846-model-screen-plan.md) before target count inspection.

| Group | GPR55 positive counts | Median GPR55 CPM | CNR2 positive counts | Median CNR2 CPM |
|---|---:|---:|---:|---:|
| Newly generated iPSdMiG | 2/9 | 0 | 7/9 | 0.426 |
| Reprocessed Abud iMGL | 9/9 | 1.454 | 9/9 | 24.599 |
| Reprocessed Galatro primary microglia | 27/39 | 1.010 | 22/39 | 0.129 |

CPM uses the sum across all matrix rows; no batch correction was applied for this descriptive detection screen. Positive counts are sequencing observations, not proof of functional receptor protein; zero counts are not proof of absence. The raw input matrix is a single harmonized/reprocessed resource, but study, protocol, culture, library and cellular composition remain confounded. Replicate-labelled samples are not treated as independent donors. The Abud and Galatro data are reused external cohorts, not newly generated independent measurements. These results indicate that iPSC-derived microglia cannot all be considered GPR55-negative. The large CNR2 differences also underscore that a high receptor RNA count alone is not a model validation.

## Reproduce
[Code](gse178846_model_screen.py), [aggregate JSON](gse178846-model-screen-results.json), [previous three-dataset report](gpr55-microglia-model-detection-report.md).
Download from https://ftp.ncbi.nlm.nih.gov/geo/series/GSE178nnn/GSE178846/:
- suppl/GSE178846_Raw_gene_counts.csv.gz → counts.gz
- soft/GSE178846_family.soft.gz → family.gz
- suppl/GSE178846_Third-party-reanalysis_Sample-accession-numbers.xlsx → map.xlsx

Verify SHA-256 in JSON; run `python3 gse178846_model_screen.py /path/to/files` with openpyxl. No individual human expression measurements published.

Next: test reproducibility across independently generated microglia models using matched assay design and orthogonal expression/function evidence. Literature novelty of the exact target pattern is not yet established.
