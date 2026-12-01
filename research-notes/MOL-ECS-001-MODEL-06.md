# MOL-ECS-001-MODEL-06 — Robust sampling design under noise and duration constraints
2026-12-01 · AI-assisted mathematical analysis; no experimental measurements.

## Methods
Same analytic MODEL-01 trajectories, four parameter scenarios, log-magnitude finite differences (step 0.0001), four distinct observation times and candidate grid as [MODEL-05](MOL-ECS-001-MODEL-05.md). Independent additive errors, both R and Y measured at each time. Five illustrative noise pairs (SD R, SD Y): [[0.025,0.2],[0.05,0.2],[0.1,0.2],[0.05,0.1],[0.05,0.4]]. No correlation, time-dependent noise or replicate variation modeled. For each duration cap, enumerate all eligible schedules. For each noise pair j calculate the mean log determinant L_j over four equally weighted parameter scenarios. Relative D-efficiency E_j=exp((L_j-max L_j)/4), with maximum restricted to schedules under the same cap. Select schedule maximizing min_j E_j. This is robustness across five chosen noise scenarios, not across all possible errors.

## Results
| Cap (h) | Eligible schedules | Maximin schedule (h) | Worst relative D-efficiency |
|---:|---:|---|---:|
| 24 | 70 | 1, 2, 6, 24 | 0.997000 |
| 48 | 126 | 1, 2, 6, 48 | 0.993478 |
| 72 | 210 | 1, 2, 6, 72 | 0.987905 |

### Noise-specific optima and robust schedule efficiencies
| Cap | SD R | SD Y | Optimal schedule (h) | Mean log determinant | Maximin schedule efficiency |
|---:|---:|---:|---|---:|---:|
| 24 | 0.025 | 0.2 | 2, 4, 12, 24 | 16.732740 | 0.997000 |
| 24 | 0.05 | 0.2 | 1, 2, 6, 24 | 14.024166 | 1.000000 |
| 24 | 0.1 | 0.2 | 1, 2, 6, 24 | 11.497499 | 1.000000 |
| 24 | 0.05 | 0.1 | 1, 2, 6, 24 | 17.042677 | 1.000000 |
| 24 | 0.05 | 0.4 | 2, 4, 12, 24 | 11.187563 | 0.997000 |
| 48 | 0.025 | 0.2 | 2, 4, 24, 48 | 16.859505 | 0.993478 |
| 48 | 0.05 | 0.2 | 1, 2, 6, 48 | 14.138437 | 1.000000 |
| 48 | 0.1 | 0.2 | 1, 2, 6, 48 | 11.615642 | 1.000000 |
| 48 | 0.05 | 0.1 | 1, 2, 6, 48 | 17.160820 | 1.000000 |
| 48 | 0.05 | 0.4 | 2, 4, 24, 48 | 11.314327 | 0.993478 |
| 72 | 0.025 | 0.2 | 2, 4, 48, 72 | 16.891274 | 0.987905 |
| 72 | 0.05 | 0.2 | 2, 4, 48, 72 | 14.154202 | 0.998300 |
| 72 | 0.1 | 0.2 | 1, 2, 6, 72 | 11.623800 | 1.000000 |
| 72 | 0.05 | 0.1 | 1, 2, 6, 72 | 17.168977 | 1.000000 |
| 72 | 0.05 | 0.4 | 2, 4, 48, 72 | 11.346096 | 0.987905 |

Efficiencies normalized within each cap are not directly measures of absolute information across caps. Compare scores only under the same noise pair. Four parameter scenarios are averaged, not individually protected by maximin. No experimental power, sample size, biological validity or clinical recommendations. Calculated in JavaScript using Cholesky log determinants; independent code verification pending.

Deutsch: Maximin-Auswahl über fünf illustrative Messfehlerszenarien und drei Zeitgrenzen. Die Effizienzen beziehen sich auf das jeweilige Zeitlimit, nicht auf absolute biologische Aussagekraft. Keine experimentelle Validierung.
