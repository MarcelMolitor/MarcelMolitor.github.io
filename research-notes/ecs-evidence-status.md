# MOLITOR ECS research: evidence status
2026-12-03 · Version 1.1 · exploratory secondary analyses; not peer-reviewed.

The [machine-readable index](microglia-research-index.json) currently lists 11 GEO accessions, 19 additional analysis entries and 99 distinct report/result/code references (including the historical reproducibility report). The historical reproducibility count does not describe all later analyses. Accessions, methods, comparisons and samples are not independent replicates.

| Candidate | Assessment | Evidence |
|---|---|---|
| GPR55 higher after xenograft | Descriptive support, weak independent contrast | Three bulk datasets; sparse signal; independent GSE226705 primary contrast +0.0165 TPM |
| Universal opposite GPR55/CNR2 regulation | Not supported universally | Bulk direction agrees; GSE139193 single-cell CNR2 direction differs |
| GPR55 as monotonic maturation marker | Not supported in tested model | [Marker comparison](../ecs-hypothesen/gse226705-marker-context-report.md) |
| MGLL higher after LPS than IFN | Descriptive cross-model support | GSE249315 31/38 title keys, GSE255658 5/5 batches, GSE241858 3/3 title keys |
| MGLL+/ABHD6−/ABHD12− joint contrast | Descriptive candidate, heterogeneous | [Joint pattern](../ecs-hypothesen/gse249315-ecs-joint-triad-report.md): 19/38 title keys, 5/5 iPSC batches, [GSE241858](../ecs-hypothesen/gse241858-triad-report.md) 0/3 short-time title keys |
| Full five-gene metabolic panel | Partial transfer only | [Three of five directions](../ecs-hypothesen/gse255658-ecs-batch-panel-report.md) agree |
| ABHD6 baseline predicts broader response | Weakened | [Component exclusion](../ecs-hypothesen/gse249315-abhd6-component-report.md), [cross-model sensitivity](../ecs-hypothesen/gse255658-abhd6-baseline-report.md) |
| Protein activity, net 2-AG, clinical effect | Not tested | RNA abundance is insufficient |

Priority: prospective MGLL-specific validation and controlled time-course data; the latest independent three-gene transfer was negative. Retain counter-observations. Novelty is not established. Original report CC BY 4.0; source data and code retain their terms.
