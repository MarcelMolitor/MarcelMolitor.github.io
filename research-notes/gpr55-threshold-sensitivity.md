# GPR55: descriptive threshold sensitivity (SENS-01)
2026-12-01 · AI-assisted secondary analysis · Not peer reviewed.

## Question
How sensitive is the geometric sign pattern to a symmetric abstention margin around zero? This is a retrospective robustness check, not a held-out test.

Use D = distance(Arg253) − distance(Glu98), in Å. Define positive if D > m, negative if D < −m, otherwise indeterminate. Margins selected for descriptive illustration, not calibrated measurement uncertainty.

| Margin m (Å) | Positive | Negative | Indeterminate |
|---:|---:|---:|---:|
| 0 | 4 | 2 | 0 |
| 1 | 4 | 2 | 0 |
| 2 | 4 | 2 | 0 |
| 3 | 4 | 2 | 0 |
| 4 | 4 | 1 | 1 |
| 4.5 | 2 | 0 | 4 |
| 5 | 2 | 0 | 4 |
| 6 | 0 | 0 | 6 |

All six retain their original sign outside the abstention region up to m = 3 Å. At m = 4 Å one structure becomes indeterminate. The smallest absolute index is 3.953613 Å (9GE3). These margins are not empirical coordinate error estimates. The two BI-6229 structures are repeated observations of one ligand, not independent ligand groups.

## Inputs
- [Discovery-set results](gpr55-proximity-discovery-results.md): 9TC8, 9GE2, 9GE3, 8ZX4.
- [Same-ligand comparison](gpr55-bi6229-proximity-test.md): 9TC7, 9TC9.

No new coordinates, pharmacological labels or independent structures were analyzed. No classifier performance is estimated. A genuine validation requires unseen ligand groups with independently established pharmacology and frozen analysis rules.

## Deutsch
Retrospektive Sensitivitätsanalyse des geometrischen Differenzindex. Bei einer symmetrischen Unentscheidbarkeitszone von ±3 Å behalten alle sechs Strukturen ihr Vorzeichen außerhalb dieser Zone. Bei ±4 Å wird eine Struktur unentscheidbar. Keine Messfehlerabschätzung, keine unabhängige Validierung und keine Aussage zur pharmakologischen Wirkung.
