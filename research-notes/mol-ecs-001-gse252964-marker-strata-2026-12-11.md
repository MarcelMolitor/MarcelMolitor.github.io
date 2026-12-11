# MOL-ECS-001 — Cnr2 marker-stratified sensitivity / Markersensitivität

2026-12-11 · Exploratory QC audit · Marcel Molitor / MOLITOR Research · AI-assisted · Not peer reviewed.

Source [GSE252964](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE252964), [10.1172/JCI175205](https://doi.org/10.1172/JCI175205), archive SHA256 473130e21e20d1733de3e37dea43df38b7a4d14ece552ac462c962e15f4b105d. Marker motivation: [10.1038/s41467-021-21407-w](https://doi.org/10.1038/s41467-021-21407-w), marker specificity limitations [10.1186/s13024-026-01003-6](https://doi.org/10.1186/s13024-026-01003-6). Same pooled libraries, QC200, no independent biological replication.

Descriptive marker rule: count detected genes in five microglial markers P2ry12, Tmem119, Sall1, Hexb, Gpr34; monocyte Ccr2/Ly6c2/Ly6i; BAM Mrc1/Ms4a7/Lyve1/Cd163/Pf4; T cell Cd3d/Cd3e/Trac. Strict subset all five core and fewer than two detected markers in each other panel. Marker detection is not cell-origin proof; activated microglia may express alternative markers and donor-derived cells may acquire core markers.

| subset | WT n | KO n | WT Cnr2 CPM | KO CPM |
|---|---:|---:|---:|---:|
| All | 3137 | 2716 | 37.81 | 53.65 |
| >=4 core markers | 2870 | 2410 | 38.36 | 54.12 |
| All 5 | 2390 | 1925 | 38.60 | 55.28 |
| Sall1 detected | 2684 | 2280 | 38.06 | 54.69 |
| Strict | 2357 | 1900 | 38.18 | 54.52 |

Strict subset Cnr2 detection WT 32.84%, KO 41.68%; CPM ratio 1.428. Other marker-rich strata small (monocyte 27/21, BAM 34/33, T 13/17), overlapping. No p-values or classification claims.

DE: Die erhöhte Cnr2-Feature-Abundanz bleibt nach Ausschluss der anhand dieser Regeln auffälligen Barcodes bestehen. Eine einfache Erklärung ausschließlich durch solche Barcodes wird weniger plausibel; Zellherkunft, Ambient-RNA, Doublets, Allelstatus und Exonabdeckung sind nicht geklärt. EN: Descriptive marker exclusion does not resolve the KO read-level flag and cannot establish host genotype or functional receptor. No biological discovery or confirmation of MOL-ECS-001.
[Python](mol-ecs-001-gse252964-marker-strata.py) · [JSON](mol-ecs-001-gse252964-marker-strata-results.json).
