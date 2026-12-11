# MOL-ECS-002 — Technical interim report / Technischer Zwischenbericht
2026-12-11 · GSE252964 · Status: technical evidence only / ausschließlich technischer Befund

## English
Eight technical sequencing runs from two pooled libraries were sampled at 5,000 initial spots each. The 40,000 spot pairs are nonrandom prefixes, not biological replicates. The historical barcode list contains 6,794,880 rows; its identity with the original Cell Ranger reference has not been established. The gzip SHA-256 is d16d6ffb664df4c54de960199b31cf482945d2daeca27f14e2641c966dde7934.

| Metric | WT | KO |
|---|---:|---:|
| Exact forward barcode matches | 16,616/20,000 (83.080%) | 18,025/20,000 (90.125%) |
| Non-ACGT UMI | 2,389/20,000 (11.945%) | 1,261/20,000 (6.305%) |
| Range of run barcode match percentages | 70.10–88.28 | 86.78–91.34 |

The KO-minus-WT difference is 7.045 percentage points. Excluding WT run SRR27484507 reduces it to 2.718 points. Across all 16 combinations excluding one run per group, the difference remains positive (2.313–9.893 points). This is a descriptive library-associated observation with overlapping run ranges, not evidence of a genotype effect. No inferential test of biological differences is justified. Aggregate barcode quality cannot correct Cnr2 expression directly.

## Deutsch
In acht technischen Sequenzierungsläufen aus zwei gepoolten Bibliotheken wurden jeweils die ersten 5.000 Spots untersucht. Insgesamt wurden 40.000 Read-Paare ausgewertet. Die exakten Barcode-Trefferraten betragen 83,080 % (WT) und 90,125 % (KO). Der Unterschied beträgt 7,045 Prozentpunkte; ohne den auffälligen WT-Lauf SRR27484507 verbleiben 2,718 Prozentpunkte. Bei allen 16 paarweisen Ausschlusskombinationen bleibt die Differenz positiv (2,313–9,893 Prozentpunkte). Nicht-ACGT-UMIs treten in 11,945 % (WT) und 6,305 % (KO) der untersuchten Reads auf.

Die Stichproben sind nicht zufällig und die technischen Läufe keine unabhängigen biologischen Replikate. Die Identität der historischen Barcode-Liste mit der ursprünglichen Cell-Ranger-Referenz ist ungeprüft. Keine Barcode-Korrektur oder Zellzuordnung wurde durchgeführt. Ein Einfluss auf die Cnr2-Expression ist nicht quantifiziert. Die Hypothese einer CB2–GPR55-Interaktion bleibt unvalidiert.

## Reproducibility / Reproduzierbarkeit
- [Successful workflow](https://github.com/MarcelMolitor/MarcelMolitor.github.io/actions/runs/48742041449)
- [Run-level results](mol-ecs-002-barcode-replication-results-2026-12-11.json)
- [Sensitivity analysis](mol-ecs-002-barcode-sensitivity-2026-12-11.json)
- [Workflow source](../.github/workflows/mol-ecs-002-barcode-replication.yml)
- [Interpretation gates](mol-ecs-002-pilot-interpretation-gates-2026-12-11.md)

Genome-wide alignment results are not included here. This is not a final report or a new biological discovery. No Zenodo release is warranted on these findings alone.
