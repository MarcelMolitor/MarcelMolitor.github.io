# MOL-ECS-001 — Cholesterol and receptor trafficking audit

2026-12-08. Exploratory, not peer-reviewed. GSE173337; rounds 44–51.

Five derived panels were checked against the existing CpG–Poly I:C contrast matrix by versioned Ensembl ID. Normalized and batch-corrected effects and q values matched exactly in all five files. Robustness = q < 0.05 in both processing variants and concordant effect signs. No new model fitting or independent replication.

| Panel | Rows | Robust |
|---|---:|---:|
| Receptor trafficking |25|1|
| Cholesterol recycling |27|3|
| ER-endosome contacts |20|5|
| SREBF2 homeostasis |29|4|
| SQLE ERAD |23|1|
| Deduplicated union |94|6|

124 rows before deduplication. Results (rounded):

| Gene | Normalized effect | Batch effect | Normalized q | Batch q |
|---|---:|---:|---:|---:|
| Rab11a |1.100708|0.849907|0.029547|0.002228|
| Stard3 |1.034743|0.857457|0.007714|0.001649|
| Npc2 |1.521356|1.140072|0.019603|0.000224|
| Gramd1a |1.474981|1.028496|0.020392|0.030272|
| Stard3nl |0.872457|0.493965|0.040457|0.040101|
| Sqle |-3.510040|-2.589519|0.018843|0.031269|

March6 (MARCHF6), Ube2j2 and Vcp did not meet the dual significance threshold. Prior studies establish MARCH6-dependent SQLE degradation (PMID 24449766), cholesterol-dependent MARCH6 protein regulation (30545937), UBE2J2 involvement (30658189), and endothelial effects (32755570). These are mechanistic context, not independent replication of CB2 effects. Transcript levels cannot establish protein turnover, cholesterol flux, receptor recycling or intervention duration.

Deutsch: 124 Einträge aus fünf überlappenden Panels ergeben 94 eindeutige Gen-IDs und sechs robuste Kontraste. SQLE ist der einzige negative Kontrast unter diesen sechs. Keine neue Modellschätzung; beide Matrizen stammen aus demselben Experiment. Interventionsdauer bleibt offen. Priorität: unabhängige Daten mit kontrollierter CB2-Intervention und mehreren Zeitpunkten.
