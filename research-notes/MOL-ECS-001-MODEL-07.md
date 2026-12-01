# MOL-ECS-001-MODEL-07 — Correlated errors and shared sample offsets
2026-12-01 · AI-assisted mathematical design analysis, not experimental.

Retain MODEL-06 candidate times and four parameter scenarios; use baseline SD R=0.05, SD Y=0.2. For standardized observations ordered R,Y at each of four times, covariance C has diagonal 1, same-time cross-endpoint correlation rho, plus tau² shared offset covariance for every pair of observations of the same endpoint (including diagonal). This represents hypothetical endpoint-specific random intercepts for repeated observations from one biological unit, not measured biological variability; independent offsets between endpoints. Five scenarios (rho,tau): [[0,0],[0.5,0],[0,1],[0.5,1],[-0.5,1]]. Actual marginal SD increases when tau>0. No parameter random effects or destructive sampling model. Jacobian of standardized MODEL-01 predictions by log parameter magnitude, central step 0.0001. Information Jᵀ C⁻¹ J via Cholesky whitening. Average log determinant over four parameter scenarios; maximize minimum relative D-efficiency across covariance scenarios within each cap, as in MODEL-06.

| Cap h | Maximin schedule h | Worst efficiency | MODEL-06 schedule worst efficiency |
|---:|---|---:|---:|
| 24 | 1, 2, 6, 24 | 0.995029 | 0.995029 |
| 48 | 1, 2, 6, 48 | 0.991778 | 0.991778 |
| 72 | 1, 2, 6, 72 | 0.990838 | 0.990838 |

Covariance-specific optimal schedules in scenario order:
- 24 h: 1, 2, 6, 24 / 2, 4, 12, 24 / 1, 2, 6, 24 / 1, 2, 6, 24 / 0.25, 2, 6, 24
- 48 h: 1, 2, 6, 48 / 2, 4, 12, 48 / 1, 2, 6, 48 / 1, 2, 6, 48 / 0.25, 2, 6, 48
- 72 h: 2, 4, 48, 72 / 2, 4, 12, 72 / 1, 2, 6, 72 / 1, 2, 6, 72 / 0.25, 2, 6, 72

210 unique schedules, 5 covariance scenarios, 4 parameter scenarios, 4200 information evaluations. Calculated in JavaScript. Independent implementation verification pending. Relative efficiencies are normalized within duration cap, not absolute information or statistical power. The shared-offset model is suitable only as an illustrative covariance sensitivity analysis; real biological replication and assay covariance require empirical estimation. No biological validation.

Deutsch: Korrelierte Messfehler und hypothetische gemeinsame Probenoffsets untersucht. Keine gemessene biologische Variabilität; Ergebnisse gelten nur für die gewählten Kovarianzszenarien.
