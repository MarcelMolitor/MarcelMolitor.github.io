# MOL-ECS-001-VALID-05 — Competing reduced trafficking models and blocked time-point prediction
2026-12-01 · AI-assisted exploratory analysis; not peer reviewed.

Input: [VALID-04](MOL-ECS-001-VALID-04.md) and [approximate Fig. 2 readings](cb2-valid03-fig2-approx.csv). Same observation map, fixed reserve total 1.5, bounds and unweighted objective as VALID-04. Compare nested reduced models: N, P=0 (k=1,d=0 placeholders, four free parameters); I, d=0 (six free); D, all seven free. These compare additional delivery and hard delay, not synthesis versus recycling specifically. Each fit uses 40 starts and coordinate search exactly as VALID-04, seed 20261225, continuing PRNG stream in model order N,I,D, full fit then folds in ascending time order. Random draws for all seven coordinates before fixing inactive parameters; first start MODEL-23 with fixed coordinates overridden. Fit all 15 nonbaseline observations, then leave out all three observations at one time point jointly, refit remaining 12, predict omitted values. Aggregate RMSE in percentage points over all 15 omitted predictions. No guarantee global optimum.

| Model | Free parameters | Training RMSE | Leave-one-time-out RMSE |
|---|---:|---:|---:|
| No additional delivery | 4 | 11.10216 | 11.72724 |
| Immediate reserve delivery | 6 | 3.45055 | 7.64903 |
| Delayed reserve delivery | 7 | 3.18610 | 9.36092 |

## Full-fit parameters (v,l,a,m,P,k,d)
- No additional delivery: 0.0000000, 0.1915126, 0.4462559, 30.0000000, 0.0000000, 1.0000000, 0.0000000
- Immediate reserve delivery: 0.0309884, 0.1180752, 0.3433771, 30.0000000, 0.4524947, 0.4363188, 0.0000000
- Delayed reserve delivery: 0.0000000, 0.1145808, 0.3479953, 30.0000000, 0.3730704, 0.7698542, 0.3301027

## Held-out predictions (A vehicle, A agonist, B agonist; percentage)
| Model | Time h | Predictions | Fold RMSE |
|---|---:|---|---:|
| No additional delivery | 0.5 | 91.265, 46.938, 51.430 | 9.9041 |
| No additional delivery | 1 | 82.834, 45.651, 55.111 | 7.1686 |
| No additional delivery | 2 | 67.451, 42.892, 63.590 | 12.3515 |
| No additional delivery | 4 | 45.434, 43.261, 95.217 | 14.4803 |
| No additional delivery | 6 | 31.309, 44.358, 141.675 | 13.2636 |
| Immediate reserve delivery | 0.5 | 94.536, 35.218, 46.756 | 3.5105 |
| Immediate reserve delivery | 1 | 89.205, 34.011, 58.578 | 3.9943 |
| Immediate reserve delivery | 2 | 80.413, 34.155, 68.872 | 9.0126 |
| Immediate reserve delivery | 4 | 60.869, 33.862, 115.701 | 7.1508 |
| Immediate reserve delivery | 6 | 54.770, 34.198, 125.505 | 11.4848 |
| Delayed reserve delivery | 0.5 | 94.285, 35.501, 37.652 | 4.1491 |
| Delayed reserve delivery | 1 | 88.907, 34.500, 59.752 | 4.6023 |
| Delayed reserve delivery | 2 | 79.177, 34.622, 87.824 | 4.1685 |
| Delayed reserve delivery | 4 | 61.104, 35.654, 122.201 | 10.5052 |
| Delayed reserve delivery | 6 | 59.617, 35.252, 117.858 | 16.4925 |

The validation is internal interpolation/extrapolation of the same approximate published mean curves; folds are not independent biological replicates and no external validation is claimed. Time-point errors may be correlated. No replicate-level uncertainty, statistical significance, mechanistic causal identification or central state-by-duration test. Additional delivery can represent multiple biological processes; relative surface recovery may also reflect control denominator decline. The hard delay and fixed reserve are assumptions. JavaScript calculations executed; standalone reproduction pending. Next independently verify figure extraction, reproduce the fit in an executable script and seek primary replicate data.

Deutsch: Drei verschachtelte Modelle, fünf zeitpunktweise Auslassungen; keine unabhängige biologische Validierung.
