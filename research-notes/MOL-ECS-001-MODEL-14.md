# MOL-ECS-001-MODEL-14 — Calibration and noise sensitivity
2026-12-01 · AI-assisted synthetic analysis; not experimental or peer reviewed.

Extends [MODEL-13](MOL-ECS-001-MODEL-13.md). Proxy Z=c g R with multiplicative calibration c. 160 paired synthetic datasets (40 per truth N,T,G,TG), same truth values, times, bounds and multistart coordinate search as MODEL-13, except calibration where free is bounded 0.5–1.5, starts at 1, updated last. Five designs: baseline R+Y; ideal calibrated proxy SD 0.1; calibrated noisy proxy SD 0.2; miscalibrated proxy SD 0.1 with c cycling 0.7/1/1.3 but fitted as 1; same miscalibrated observations with c fitted. All use identical R,Y draws and same standardized proxy error per time. Calibration is constant within each synthetic dataset. LCG seed 20261204, recurrence and Box-Muller as MODEL-13; draw R,Y,Z errors in order for each time, iterate truth then replicate. Truth calibration cycles with recycling scenario, not independently randomized. Selection weighted RSS + k log(m), m=8 or 12; free calibration adds one parameter to every candidate. No held-out observations.

## Selection counts (rows truth, columns N,T,G,TG)
### baseline
| Truth | N | T | G | TG |
|---|---:|---:|---:|---:|
| N | 27 | 6 | 7 | 0 |
| T | 0 | 37 | 0 | 3 |
| G | 6 | 2 | 26 | 6 |
| TG | 0 | 26 | 0 | 14 |

### ideal
| Truth | N | T | G | TG |
|---|---:|---:|---:|---:|
| N | 32 | 4 | 4 | 0 |
| T | 0 | 38 | 0 | 2 |
| G | 0 | 0 | 35 | 5 |
| TG | 0 | 8 | 0 | 32 |

### noisy
| Truth | N | T | G | TG |
|---|---:|---:|---:|---:|
| N | 32 | 4 | 4 | 0 |
| T | 0 | 37 | 0 | 3 |
| G | 0 | 0 | 35 | 5 |
| TG | 0 | 19 | 0 | 21 |

### miscalibrated
| Truth | N | T | G | TG |
|---|---:|---:|---:|---:|
| N | 11 | 3 | 24 | 2 |
| T | 0 | 26 | 0 | 14 |
| G | 0 | 0 | 35 | 5 |
| TG | 0 | 12 | 0 | 28 |

### free_calibration
| Truth | N | T | G | TG |
|---|---:|---:|---:|---:|
| N | 30 | 5 | 5 | 0 |
| T | 0 | 38 | 0 | 2 |
| G | 6 | 0 | 29 | 5 |
| TG | 0 | 24 | 0 | 16 |

Retained starts above step tolerance: 0, 0, 0, 0, 3. 3200 fits. With unknown c, the proxy alone identifies the product c*g, not gain separately; Y can supply additional information under the assumed dynamics. These are paired scenario comparisons, not empirical assay validation or power estimates. No independent reproduction or standalone code yet. Calibration and error assumptions are illustrative, not measured.

Deutsch: Gepaarte Sensitivitätsanalyse gegenüber Messrauschen und multiplikativer Fehlkalibrierung. Die hypothetische Messgröße ist kein validierter Biomarker.
