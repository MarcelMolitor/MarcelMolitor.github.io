# ECS-associated metabolic gene panel in stimulated iTF-microglia
2026-12-03 · MOLITOR Research · exploratory post hoc extension, same GSE299831 data.

Study: [GSE299831](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE299831); [primary screen](gse299831-stimulation-report.md). Three untreated versus three combined LPS+IFNG 24h iTF-microglia samples. Panel informed by the literature on [microglial endocannabinoid metabolism](https://pmc.ncbi.nlm.nih.gov/articles/PMC7033501/). Unique gene-symbol rows and source count matrix checked. Compare library-sum CPM and geometrically centered median-ratio size factors, using 17,802 all-positive rows in the six microglia samples. No fitted DE model.

| Gene | Untreated median CPM | Stimulated median CPM | Positive pairs /9 (CPM; median ratio) |
|---|---:|---:|---:|
| CNR1 | 7.058 | 0.998 | 0;0 |
| CNR2 | 0.184 | 0.321 | 5;6 |
| GPR55 | 0.121 | 0.179 | 6;7 |
| DAGLA | 22.439 | 12.808 | 0;0 |
| DAGLB | 45.363 | 30.907 | 0;0 |
| MGLL | 29.150 | 4.384 | 0;0 |
| ABHD6 | 15.889 | 9.082 | 0;0 |
| ABHD12 | 204.037 | 145.167 | 0;0 |
| FAAH | 13.544 | 10.337 | 0;2 |
| FAAH2 | 0.081 | 0.238 | 8;8 |
| NAPEPLD | 11.921 | 15.434 | 9;9 |
| PTGS2 | 8.329 | 6.515 | 2;3 |
| CXCL10 | 1.544 | 6604.530 | 9;9 |
| NFKBIA | 75.537 | 345.538 | 9;9 |

Candidate observation: simultaneous lower transcript abundance of 2-AG synthesis-associated DAGLA/DAGLB and hydrolysis-associated MGLL/ABHD6/ABHD12, with MGLL showing a particularly large median reduction (CPM ratio 0.150; median-ratio normalized ratio 0.177). Unlike very sparse GPR55/CNR2 signals, MGLL raw counts are 714–807 untreated and 90–123 stimulated. This prioritizes metabolic remodeling for independent testing. It cannot predict net 2-AG concentration, lipid flux, enzyme activity, receptor function or inflammatory outcome. ABHD12 has additional lipid substrates; PTGS2 and NAPEPLD are not exclusive ECS markers. Comparisons reuse samples; single model, combined stimulus, post hoc panel, no p-values or novelty claim.

[Code](gse299831_ecs_panel.py) · [Results](gse299831-ecs-panel-results.json). Run with Python and NumPy: `python3 gse299831_ecs_panel.py counts.gz` using the primary screen input. Identical repeat output verified. Own report and derived aggregates CC BY 4.0; third-party material and code not relicensed.
