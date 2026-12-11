# MOL-ECS-002 — evidence synthesis / Evidenzbilanz
Marcel Molitor · 2026-12-11 · AI-assisted exploratory secondary research, not peer-reviewed.
Question: functional CB2–GPR55 interaction in microglia. Status: not established; current screening completed, experimental validation open.

## Audit trail
| Dataset | What was checked | Main limitation |
|---|---|---|
| [GSE293037](gse293037-ecs-expression-audit/README.md) | 32 human iPSC libraries, CNR2 21/32, GPR55 13/32 positive | Very low abundance; GPR34/TREM2 perturbation, not CB2/GPR55 |
| [GSE99074](gse99074-ecs-expression-audit/README.md) | 38 matched primary human microglia samples, GPR55 25/38 | CNR2 row absent under verified ID; one unmatched title |
| [GSE133432](gse133432-ecs-expression-audit/README.md) | 32 libraries, CNR2 32/32, GPR55 23/32 | Small groups, distinct models, no targeted receptor perturbation |
| [GSE255658](gse255658-ecs-expression-audit/README.md) | 30 libraries and 20 matched batch contrasts | Low values; PILRA intervention only |
| [GSE241858](gse241858-ecs-expression-audit/README.md) | 23 acute-response libraries | GPR55 mostly zero despite large library totals |
| [GSE249315](gse249315-ecs-expression-audit/README.md) | 398 libraries, 109 LPS region pairs, 55 title-derived labels | Donor identity unresolved, no robust global LPS decrease |
| [GSE221013](gse221013-ecs-expression-audit/README.md) | 12 human time-course libraries | GPR55 zero in all provided rows, no informative contrast |

## Deutsch
Die zunächst gleichgerichtete deskriptive Abnahme von GPR55 nach LPS in kleineren iPSC-Datensätzen ist **nicht schwellenrobust**: [Schwellenwert-Audit](mol-ecs-002-gpr55-threshold-audit/README.md). Die größere humane Kohorte GSE249315 liefert einen Gegenbefund (36 von 55 Kennungen höher, 18 niedriger, 1 gleich; mittlere log2-Differenz bei 0,5 CPM −0,081, deskriptiver Bootstrapbereich umfasst null). Der innerhalb von 16 Kennungen beobachtete SVZ–GFM-Unterschied bleibt ein post-hoc Kandidat, nicht unabhängig repliziert: [Regionsaudit](gse249315-ecs-expression-audit/REGION-AUDIT.md), [QC-Abgleich](gse249315-ecs-expression-audit/QC-RECONCILIATION.md). 69 Probenpräfixe vs. 67 berichtete Spender nicht abschließend erklärt.

Literatur: [vorherige Evidenzprüfung](mol-ecs-002-literature-gate-2026-12-11.md). Erneute gezielte Suche nach mikroglialer GPR55/CNR2-KO- oder faktorieller Rezeptorintervention (GEO, PubMed, Suchbegriffe „microglia GPR55 knockout transcriptome RNA-seq GEO“, „microglia cannabinoid receptor 2 GPR55 agonist antagonism receptor knockdown RNA sequencing“) identifizierte keinen passenden direkten 2×2-Datensatz. GSE252964 (CB2-Intervention; bereits MOL-ECS-001 geprüft) ist kein dualer Rezeptortest. GPR55-Pharmakologie und RNA-Korrelationen ersetzen keine funktionelle Interaktion. Die Hypothese wird nicht als bestätigt oder widerlegt bezeichnet. Kein neuer biologischer Mechanismus, keine DOI.

**Entscheidung:** weitere rein deskriptive Screeningläufe ohne neue Eignungskriterien pausieren. Wiederaufnahme mit hinreichend detektierbaren Rezeptoren, kontrollierter dualer Perturbation, bestätigter Replikateinheit und vorab definiertem funktionellem Endpunkt. Unabhängige regionale Replikation ebenfalls offen.

## English
The initially concordant descriptive GPR55 reduction after LPS in smaller iPSC studies is **not robust to measurement thresholds** (see threshold audit). The larger GSE249315 cohort contradicts a general reduction: 36/55 labels higher, 18 lower, one tied; mean log2 contrast −0.081 at 0.5 CPM, descriptive bootstrap range spans zero. A within-label SVZ–GFM contrast across 16 labels is a post-hoc candidate, not independently replicated; donor identity remains unresolved (69 title prefixes versus 67 reported donors). See regional and QC audits above.

A focused search for microglial GPR55/CNR2 knockout or factorial receptor perturbation did not identify an eligible direct 2×2 dataset; GSE252964 tests CB2, not both receptors. The prior literature gate documents relevant pharmacology and counterevidence. These observations do not establish or refute functional interaction. No new biological mechanism or DOI. Pause repeated descriptive screening without new eligibility criteria; reopen with adequate receptor detection, controlled dual perturbation, verified biological replicate unit and prespecified functional endpoint. Independent regional validation remains open.

No pooled estimates across distinct units, no claims of independent donor replication from sample labels, no external deposit.
