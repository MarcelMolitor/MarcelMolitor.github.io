# MOL-ECS-001-MODEL-13 — Paired additional-observation benchmark
2026-12-01 · AI-assisted synthetic analysis; not experimental or peer reviewed.

## Hypothesis and design
Extend MODEL-12 by adding a hypothetical gain-sensitive proxy Z(t)=g R(t), where g=-b>0, with known calibration. This is a new observation assumption, not the original proximal activity A=uR and not a validated CB2 assay. It is intentionally informative about gain; no real molecular marker has been shown to obey it. Compare three paired designs: D0 R+Y, D1 R+Y+Z, D2 R+Y+independent repeat R (equal number of scalar observations as D1, not equal monetary or biological cost). Independent Gaussian noise SD R=0.05, Y=0.2, Z=0.1, repeat R=0.05. Times 1,2,6,24 h. 40 datasets per truth N/T/G/TG; same R,Y draws across designs. Same truth parameters, bounds, starting points, pattern search and stopping rules as [MODEL-12](MOL-ECS-001-MODEL-12.md), with n=0..39. Weighted RSS plus k log(m), m=8 or 12 scalar observations; BIC-like selection rule, not evidence calibration. LCG seed 20261203, same recurrence and Box-Muller as MODEL-12; draw R,Y,Z,repeat R at each time in order, iterate truth then replicate. No held-out test in this benchmark.

## Selection counts (rows truth, columns selected N,T,G,TG)
### D0
| Truth | N | T | G | TG |
|---|---:|---:|---:|---:|
| N | 30 | 1 | 7 | 2 |
| T | 0 | 34 | 0 | 6 |
| G | 2 | 2 | 31 | 5 |
| TG | 0 | 24 | 0 | 16 |

### D1
| Truth | N | T | G | TG |
|---|---:|---:|---:|---:|
| N | 32 | 3 | 3 | 2 |
| T | 0 | 36 | 0 | 4 |
| G | 0 | 0 | 36 | 4 |
| TG | 0 | 4 | 0 | 36 |

### D2
| Truth | N | T | G | TG |
|---|---:|---:|---:|---:|
| N | 30 | 3 | 5 | 2 |
| T | 0 | 35 | 0 | 5 |
| G | 4 | 2 | 31 | 3 |
| TG | 0 | 25 | 0 | 15 |

Retained starts above step tolerance per design: 1, 0, 1. 160 paired synthetic datasets, 1920 model fits. Different seed and sample count from MODEL-12; compare only within MODEL-13. Added Z assumes direct known gain coupling and independent noise; results cannot establish that an actual assay will provide this information. A=uR at u=1 would be redundant with R apart from independent noise. D2 controls observation count but not assay precision, cost or correlation. No biological validation or empirical power estimate. Calculations in JavaScript; standalone reproduction and independent verification pending.

Deutsch: Gepaarter synthetischer Vergleich einer hypothetischen gain-sensitiven Messgröße mit einer zusätzlichen Rezeptormessung. Die neue Messgleichung ist eine Annahme, kein etablierter CB2-Biomarker.
