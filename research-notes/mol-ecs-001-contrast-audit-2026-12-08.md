# MOL-ECS-001 — Contrast audit / Kontrastprüfung

2026-12-08 · Exploratory secondary analysis / Explorative Sekundäranalyse

Dataset: [GSE173337](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE173337). Two processed matrices from the same experiment are not independent biological replication.

## Method / Methode

The existing analysis uses a Welch–Satterthwaite four-group difference-in-differences contrast, followed by genome-wide Benjamini–Hochberg correction separately per matrix. The normalized counts are transformed using log2(x+1). The analysis script assigns sample groups using previously established mappings; external metadata and knockout allele validation remain necessary. Ordinary independent-group variance assumptions may not hold for paired or batch-dependent samples.

## Interpretation / Interpretation

A stimulus-dependent genotype contrast is not a time-dependent intervention effect. Neither transcript abundance nor statistical significance establishes receptor activity, lysosomal function, or causal mediation. GPR18 and NPC2 remain candidates for independent validation. No new biological replication is claimed.

## Next gate / Nächster Prüfschritt

Verify sample metadata and knockout design, reproduce contrast estimates from the input matrices, assess dependence and batch structure, and seek an independent factorial CB2 intervention time course. Report negative findings and confidence intervals; retain partially supported status until duration is tested.
