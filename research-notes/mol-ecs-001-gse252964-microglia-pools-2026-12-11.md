# MOL-ECS-001 — Independent microglial pooled-library audit

2026-12-11 · Exploratory descriptive reanalysis / explorative Sekundäranalyse · Marcel Molitor / MOLITOR Research · AI-assisted (ChatGPT) · Not peer reviewed.

Moe et al. 2024 [DOI 10.1172/JCI175205](https://doi.org/10.1172/JCI175205), [GSE252964](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE252964). Downloaded [archive](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE252nnn/GSE252964/suppl/GSE252964_RAW.tar), SHA256 473130e21e20d1733de3e37dea43df38b7a4d14ece552ac462c962e15f4b105d. Figure 5 genotype comparison: 5 brains pooled per genotype, day 14 post transplant, one sorted microglia library per genotype GSM8011198 WT and GSM8011199 KO. Other libraries use different sorting/chemistry and cannot form a matched factorial genotype-by-state comparison.

Methods: read gene × barcode sparse matrices and feature symbols. Aggregate UMI counts within each pool, CPM from all retained features, calculate log2((KO CPM+0.5)/(WT CPM+0.5)). QC all nonzero barcodes; >=200 detected genes and <=20% mitochondrial UMIs; >=500 and <=10%. No cell-level p-values or donor-level inference, no additional cell-type annotation/doublet correction. 

| QC | WT barcodes | KO barcodes |
|---|---:|---:|
| All | 3330 | 2926 |
| QC200 | 3137 | 2716 |
| QC500 | 3059 | 2627 |

| Gene | All | QC200 | QC500 |
|---|---:|---:|---:|
| CTSD | −0.261 | −0.260 | −0.258 |
| NPC2 | −0.202 | −0.202 | −0.200 |
| GPR18 | +0.121 | +0.122 | +0.124 |
| TNF | −0.426 | −0.425 | −0.424 |
| LAMP1 | −0.174 | −0.174 | −0.172 |
| CNR2 | +0.495 | +0.499 | +0.504 |

Critical QC flag: Cnr2 feature abundance is unexpectedly higher in the labeled KO pool (QC200 WT 1687 UMIs/37.81 CPM, KO 2146/53.65 CPM). Authors describe deletion of exon 3 including 3' UTR via Cre. Gene-level counts cannot establish intact functional receptor; verify allele, feature mapping, read coverage and cellular origin before mechanistic interpretation. Do not relabel samples, infer contamination, or assert KO invalid from this observation alone. 

DE: CTSD, NPC2 und TNF zeigen deskriptiv niedrigere Werte im KO-Pool, GPR18 höhere. Das ist ein Genotyp-Haupteffekt in einem anderen Kontext, keine Replikation eines Genotyp-mal-Stimulus-Kontrasts. Ein Pool pro Genotyp erlaubt keine biologische Replikation oder Signifikanzprüfung. CNR2-Kontrolle bleibt offen. EN: Independent biological source, not an exact replicated interaction; no time dimension; full hypothesis remains open. All code/results archived, no new discovery claim.
[Python](mol-ecs-001-gse252964-pools.py) · [JSON](mol-ecs-001-gse252964-pools-results.json).
