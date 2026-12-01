# MOL-ECS-001-MODEL-32 — Monte Carlo model selection with nuisance-grid refitting
2026-12-01 · AI-assisted synthetic benchmark, not peer reviewed.

Extends [MODEL-31](MOL-ECS-001-MODEL-31.md). Two families B (opposing branches) and A (finite adaptation), same equations as MODEL-31. Each family has 27 templates: amplitude .369,.397,.425; inhibitory delay 5,10,15; opposing delay 35,40,45 for B or adaptation exponent .75,1,1.5 for A. For each design, noise SD 2,5,10 percentage points, each family and each of its 27 templates, generate 100 independent synthetic vectors with additive iid Gaussian noise. Refit both families by exhaustive minimum unweighted SSE across all 27 templates each; select lower SSE. Ties within 1e-10 count half in balanced accuracy, otherwise neither family gets a correct count for ties. Both families equally represented. LCG seed 20261201, multiplier 1664525, increment 1013904223, modulus 2^32, uniform (state+.5)/2^32; Box-Muller cosine, two draws per observation. Loop order design, SD, family B then A, amplitude, inhibitory delay, third parameter, replicate, time. No resetting seed. 5,400 vectors per design/noise combination. The six-point design has higher measurement cost than the four-point designs.

| Times min | Noise SD pp | B correct / 2700 | A correct / 2700 | Ties | Balanced accuracy |
|---|---:|---:|---:|---:|---:|
| 30, 40, 45, 60 | 2 | 2250 | 1864 | 0 | 76.19% |
| 30, 40, 45, 60 | 5 | 1964 | 1262 | 0 | 59.74% |
| 30, 40, 45, 60 | 10 | 1973 | 1026 | 0 | 55.54% |
| 30, 45, 60, 75 | 2 | 2538 | 2320 | 0 | 89.96% |
| 30, 45, 60, 75 | 5 | 2081 | 1715 | 0 | 70.30% |
| 30, 45, 60, 75 | 10 | 1898 | 1416 | 0 | 61.37% |
| 30, 40, 60, 90 | 2 | 2517 | 2234 | 0 | 87.98% |
| 30, 40, 60, 90 | 5 | 2193 | 1445 | 0 | 67.37% |
| 30, 40, 60, 90 | 10 | 2153 | 999 | 0 | 58.37% |
| 20, 30, 60, 75 | 2 | 2403 | 1950 | 0 | 80.61% |
| 20, 30, 60, 75 | 5 | 1889 | 1571 | 0 | 64.07% |
| 20, 30, 60, 75 | 10 | 1668 | 1469 | 0 | 58.09% |
| 30, 40, 45, 75, 90, 120 | 2 | 2660 | 2557 | 0 | 96.61% |
| 30, 40, 45, 75, 90, 120 | 5 | 2332 | 1829 | 0 | 77.06% |
| 30, 40, 45, 75, 90, 120 | 10 | 2129 | 1282 | 0 | 63.17% |

Computed in JavaScript. This is a closed-world template recovery benchmark: generating models are included in fitting grids; no held-out parameter values, biological replicates, correlated errors, unknown baselines, or model misspecification. Accuracy is not clinical or experimental power. Both anchor points are constrained in the model families; no empirical fit. No biological validation. Next test off-grid generating parameters, correlated donor errors and independent pathway data.
