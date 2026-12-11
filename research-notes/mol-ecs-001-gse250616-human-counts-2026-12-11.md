# MOL-ECS-001 — Human RNA-seq GSE250616: paired treatment-by-cell-type analysis

2026-12-11 | AI-assisted exploratory secondary analysis of original deposited gene counts. Not peer-reviewed.

## Source and design
[GEO GSE250616](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE250616), [PMID 41075102](https://pubmed.ncbi.nlm.nih.gov/41075102/), DOI 10.1007/s11481-025-10254-x. Homo sapiens. Deposited featureCounts files (not sequencing-read reprocessing) downloaded from https://ftp.ncbi.nlm.nih.gov/geo/series/GSE250nnn/GSE250616/suppl/GSE250616_RAW.tar. Archive SHA-256: `e25a139621f2c1cd7fc1b57837f45b4f73cf9b84ed7140a1dd2f373ae949953f`. All 16 archive members listed; 8 HIV libraries selected from the four matched source pairs defined before this analysis in [2026-12-08 design audit](mol-ecs-001-gse250616-design-audit-2026-12-08.md). Two MDM sources (ND410, ND607) and two iPSC microglia sources (WT10, WT14); vehicle and JWH133 paired within source. Cell types are not paired across sources. RNA sampled at one duration, therefore duration and treatment-by-infection effects are not estimable.

## Method
58,143 unique shared gene IDs; 15,009 positive in all eight libraries used for median-ratio normalization. Candidate family of nine genes from earlier design audit. Human stable Ensembl IDs checked against NCBI Gene and Human Protein Atlas. Within-source log2(normalized count+0.5) treated minus vehicle; primary contrast mean(iMg changes) minus mean(MDM changes). Equal-variance two-sample t test on four source-level changes (df=2); 95% t intervals are model-dependent, not reliable with n=2 per group. Exploratory eligibility: raw count >=10 in at least four of eight samples; this allows genes with inadequate counts in one cell type (explicitly flagged below). BH correction over all nine prespecified genes, with excluded gene assigned p=1 solely for correction. Sensitivity: pseudocount 1 and raw library CPM +0.5. No genome-wide inference, no claim of DESeq2 replication. No inference on protein or signaling activity.

| Gene | MDM mean change | iMg mean change | Interaction | p | q | CPM sensitivity interaction |
|---|---:|---:|---:|---:|---:|---:|
| CNR2 | 0.919 | -0.033 | -0.951 | 0.611 | 1.000 | -0.092 |
| GPR18 | 0.805 | 0.151 | -0.655 | 0.583 | 1.000 | -0.009 |
| NPC2 | -0.107 | -0.077 | 0.030 | 0.915 | 1.000 | -0.036 |
| TNF | 1.358 | -0.003 | -1.361 | 0.501 | 1.000 | -0.048 |
| NLRP3 | -0.084 | -0.055 | 0.029 | 0.888 | 1.000 | -0.016 |
| ISG15 | 0.116 | -0.248 | -0.364 | 0.500 | 1.000 | -0.424 |
| USP18 | 0.193 | -0.628 | -0.821 | 0.457 | 1.000 | -0.703 |
| ABHD12 | 0.037 | -0.006 | -0.044 | 0.908 | 1.000 | -0.110 |
| GPR55 | -0.043 | 1.140 | 1.183 | NA | NA | 0.323 |

## Result
No candidate passed nominal p<0.05; all eight eligible tests had BH q=1. GPR55 failed the count filter. CNR2, GPR18 and TNF have low counts in MDM libraries (one MDM source has zero vehicle TNF and CNR2); apparent interactions are strongly attenuated by alternative normalization. USP18 and ISG15 preserve a negative direction across the two normalization schemes, but their intervals include zero; no independent validation. NPC2 and NLRP3 show near-zero interaction estimates with scale-sensitive sign. This is lack of convincing evidence, not evidence of equivalence. Cell-type baseline differences, low counts, small n, inflammatory context, and distinct source origins limit interpretation.

## Reproducibility
[Python](mol-ecs-001-gse250616-paired.py), [full output JSON](mol-ecs-001-gse250616-paired-results.json). Download the source archive (not republished here) and run `python research-notes/mol-ecs-001-gse250616-paired.py GSE250616_RAW.tar`. Software versions are in output. Two local executions produced byte-identical JSON. No independent biological replication; no new DOI.

## Deutsche Zusammenfassung
Das öffentliche Originalarchiv wurde vollständig bezogen und acht passend gepaarte HIV-Bibliotheken ausgewertet. Bei acht auswertbaren Kandidatengenen wurde kein signifikanter Zelltyp-mal-Behandlung-Effekt beobachtet (alle q=1); GPR55 wurde wegen geringer Counts nicht getestet. Zwei biologische Quellen pro Zelltyp sind sehr wenig. Das Ergebnis schließt relevante Effekte nicht aus und bestätigt weder Rezeptorspezifität noch Interventionsdauer. Der Arbeitsschritt ist abgeschlossen; MOL-ECS-001 bleibt teilweise gestützt und nicht vollständig bestätigt.
