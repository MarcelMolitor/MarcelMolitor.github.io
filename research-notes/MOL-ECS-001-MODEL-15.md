# MOL-ECS-001-MODEL-15 — Independent calibration observation benchmark
2026-12-01 · AI-assisted synthetic analysis; not experimental or peer reviewed.

Extends [MODEL-14](MOL-ECS-001-MODEL-14.md). All candidates fit calibration c in Z=c g R. Add one hypothetical independent calibration observation C=c+epsilon, with known Gaussian SD 0.2, 0.1 or 0.05; compare with no calibration observation. Same 160 paired synthetic datasets, truth mechanisms, times, R/Y/Z noise (0.05/0.2/0.1), parameter bounds and multistart coordinate optimization as MODEL-14. Calibration truth cycles 0.7/1/1.3 by floor(n/9) modulo 3, recycling by n modulo 3, decay by floor(n/3) modulo 3; not a fully balanced factorial sample. LCG seed 20261205, recurrence and Box-Muller as MODEL-14; iterate truth then replicate, draw R/Y/Z noise at each time, then one independent standardized calibration error shared across calibration precision designs. Add squared standardized calibration residual to weighted RSS. Select with RSS+k log(m), m=12 or 13; k includes calibration in every model. No held-out observations. Calibration observation directly measures c by construction, not an available or validated biological assay.

## Selection counts (rows truth, columns N,T,G,TG)
### No independent calibration
| Truth | N | T | G | TG |
|---|---:|---:|---:|---:|
| N | 31 | 3 | 5 | 1 |
| T | 0 | 37 | 0 | 3 |
| G | 3 | 1 | 32 | 4 |
| TG | 0 | 24 | 0 | 16 |

### Calibration SD 0.2
| Truth | N | T | G | TG |
|---|---:|---:|---:|---:|
| N | 32 | 4 | 3 | 1 |
| T | 0 | 37 | 0 | 3 |
| G | 0 | 0 | 35 | 5 |
| TG | 0 | 18 | 0 | 22 |

### Calibration SD 0.1
| Truth | N | T | G | TG |
|---|---:|---:|---:|---:|
| N | 32 | 3 | 5 | 0 |
| T | 0 | 36 | 0 | 4 |
| G | 0 | 0 | 35 | 5 |
| TG | 0 | 14 | 0 | 26 |

### Calibration SD 0.05
| Truth | N | T | G | TG |
|---|---:|---:|---:|---:|
| N | 33 | 2 | 4 | 1 |
| T | 0 | 36 | 0 | 4 |
| G | 0 | 0 | 35 | 5 |
| TG | 0 | 12 | 0 | 28 |

Retained starts above step tolerance per design: 0, 0, 0, 0. 2560 fits. These are paired illustrative comparisons, not empirical assay accuracy or power. Calibration is assumed independent, unbiased, and specific to the same measurement scale. Real assays may violate these assumptions. No biological validation, standalone reproduction code or independent numerical verification. Next prioritize reproducible code and evidence for a feasible measurement model rather than further idealized benchmarks.

Deutsch: Eine hypothetische unabhängige Kalibrierungsmessung mit drei Genauigkeitsstufen wurde simuliert. Keine validierte biologische Messmethode oder experimentelle Bestätigung.
