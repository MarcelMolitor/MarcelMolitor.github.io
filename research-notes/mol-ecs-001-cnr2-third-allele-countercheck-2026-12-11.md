# MOL-ECS-001 — third-allele countercheck / Gegenprüfung eines dritten Allels

2026-12-11 · Exploratory descriptive QC · Marcel Molitor / MOLITOR Research · AI-assisted · Not peer reviewed.

Lingegowda et al. [10.7554/eLife.96523](https://doi.org/10.7554/eLife.96523), [source XLSX](https://cdn.elifesciences.org/articles/96523/elife-96523-data1-v1.xlsx), SHA256 1f3be4e9fa15a7f2a311836acb5038b020f06ea56d2e321d0d32b727f20c53b1. Methods specify B6.129P2-Cnr2tm1Dgen/J, [MGI:3604531](https://www.informatics.jax.org/allele/MGI%3A3604531), distinct from tm1Zim and Cre exon-3 deletion. Six genotype/tissue groups mapped from Sample ID sheet. Descriptive means from published TPM, FPKM and read_count (not verified integer counts); no significance tests, no pooling across studies.

| Cnr2 | WT mean TPM | KO mean TPM | KO/WT TPM | KO/WT FPKM | KO/WT read_count |
|---|---:|---:|---:|---:|---:|
| UnD (5/5) | 1.978 | 0.696 | 0.352 | 0.385 | 0.370 |
| DD (3/6) | 2.740 | 0.713 | 0.260 | 0.292 | 0.277 |

Cnr2 detected in all 11 CB2-KO samples, yet lower mean in both tissue states. Internal comparator: Cnr1 detectable in all 11 CNR1-KO samples, mean TPM KO/WT 0.1875 (UnD) and 0.0444 (DD). Thus nonzero target-gene signal is not unique to Cnr2 in this workbook. Alleles, tissues, sequencing and normalization differ across studies, so no causal attribution to allele design alone or direct comparison of absolute expression. 

DE: Gegenbefund zur universellen Erhöhung des Cnr2-Signals im KO. In zwei Mikroglia-Datensätzen nachweisbar erhöht; im dritten, anderen Gewebemodell erniedrigt, aber nicht null. Das widerlegt keine vollständige MOL-ECS-001-Hypothese; es zeigt Grenzen einer pauschalen Knockout-Interpretation. Keine funktionelle Rezeptoraussage. EN: The cross-study QC observation is context dependent; gene-level signal is not an intact-protein assay. Exon-specific read retrieval for GSE252964 remains blocked. Return research priority to matched CB2 state-by-duration experiments and independent replication.
[Python](mol-ecs-001-cnr2-third-allele.py) · [JSON](mol-ecs-001-cnr2-third-allele-results.json).
