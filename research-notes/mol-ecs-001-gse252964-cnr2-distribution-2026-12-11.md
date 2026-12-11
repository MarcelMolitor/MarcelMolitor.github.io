# MOL-ECS-001 — Cnr2 barcode distribution / Cnr2-Verteilung

2026-12-11 · Exploratory QC audit · Marcel Molitor / MOLITOR Research · AI-assisted (ChatGPT) · Not peer reviewed.

Source Moe et al., [DOI 10.1172/JCI175205](https://doi.org/10.1172/JCI175205), [GSE252964](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE252964). Same archive SHA256 473130e21e20d1733de3e37dea43df38b7a4d14ece552ac462c962e15f4b105d. QC >=200 detected genes and <=20% mitochondrial UMIs, one pooled library per genotype (5 brains each). Not independent observations for inference.

| Metric | WT | KO label |
|---|---:|---:|
| QC barcodes | 3137 | 2716 |
| Cnr2 positive | 952 (30.35%) | 1001 (36.86%) |
| Mean Cnr2 UMIs among positives | 1.77 | 2.14 |
| CPM all | 37.81 | 53.65 |
| CPM after removing top 1% by Cnr2 count | 34.21 | 49.49 |
| CPM after top 5% removal | 26.22 | 40.04 |
| CPM after top 10% removal | 19.60 | 30.86 |
| P2ry12/Tmem119 double detected CPM | 38.26 | 54.09 |

Common total UMI quartile boundaries 8927, 12058, 16433. WT versus KO CPM within strata: 39.61 vs 45.15; 34.61 vs 55.34; 33.18 vs 51.00; 41.08 vs 55.85. Ranking uses raw Cnr2 count, stable ordering for ties; trimming is a diagnostic, not a biological filter. No p-values. 

DE: Die QC-Auffälligkeit bleibt nach Entfernen der höchsten 10% und in jeder Sequenziertiefenklasse bestehen. Ein einzelner Extremwert erklärt das Muster nicht; Markerdetektion ist keine validierte Zellidentifikation oder Herkunftsbestimmung. Keine Aussage über intaktes Cnr2-Protein. Die Originalstudie beschreibt exon-3-Deletion einschließlich 3'UTR; Gen-Level-UMIs können Exonabdeckung nicht auflösen. Donor-Ursprung, Mapping, Ambient-RNA, Doublets und Genotypverifikation bleiben offen. Keine Schlussfolgerung über fehlerhaften Knockout oder neue biologische Entdeckung.

EN: The excess is distributed across barcodes and robust to these descriptive filters, not proof of functional receptor or a biological genotype effect. Read-level allele/exon mapping is needed; no BAM/FASTQ coverage analysis was performed. One pool per genotype precludes independent inference. 
[Python](mol-ecs-001-gse252964-cnr2-distribution.py) · [JSON](mol-ecs-001-gse252964-cnr2-distribution-results.json).
