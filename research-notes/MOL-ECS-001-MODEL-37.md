# MOL-ECS-001-MODEL-37 — Continuous fitting versus discrete templates
2026-12-01 · AI-assisted synthetic pilot, not peer reviewed.

Based on REPRO-11 / MODEL-36. Same six times, four generating families, parameter bounds and independent 32-df variance controls. Compare minimum SSE over 54 templates to bounded continuous coordinate search per family, initialized from its best two grid templates. Initial steps one quarter of parameter range, sweep coordinates negative then positive, accept improvement >1e-10, halve steps on no improvement, stop when every relative step <1e-5 or after 100 sweeps. No global optimum guarantee. Both methods share identical data. Score SSE / estimated variance. Calibrate separately: 200 samples per candidate family at each SD 2,5,10; threshold maximum of three per-SD empirical 95th percentiles (rank 380 of 400). Test 300 fresh samples per family per SD 1,2,5,10. Seed 20261206, LCG and Box-Muller as MODEL-36, five parameter uniforms then six observation normals then 32 control normals. Loop calibration SD, B/A, replicate, then test SD, B/A/H/L, replicate. No reset. 6,000 vectors total. 

Calibration quantiles (grid / continuous): 2: 12.61866 / 10.48819; 5: 11.63164 / 11.25719; 10: 12.24985 / 12.13880. Fixed thresholds 12.61866 / 12.13880.

| SD pp | Family | Grid rejected /300 | Continuous rejected /300 | Mean standardized SSE grid | Continuous |
|---:|---|---:|---:|---:|---:|
| 1 | B | 87 | 4 | 10.47005 | 3.41010 |
| 1 | A | 38 | 9 | 7.67852 | 4.20723 |
| 1 | H | 162 | 52 | 14.68346 | 7.97078 |
| 1 | L | 300 | 300 | 454.14459 | 450.80934 |
| 2 | B | 17 | 9 | 5.93074 | 3.81664 |
| 2 | A | 7 | 5 | 5.11627 | 4.23960 |
| 2 | H | 11 | 6 | 5.71599 | 4.08488 |
| 2 | L | 300 | 300 | 121.20916 | 120.34100 |
| 5 | B | 9 | 7 | 4.20043 | 3.90148 |
| 5 | A | 17 | 18 | 4.64269 | 4.47730 |
| 5 | H | 9 | 9 | 4.51005 | 4.27084 |
| 5 | L | 254 | 257 | 23.59268 | 23.48982 |
| 10 | B | 11 | 11 | 4.55820 | 4.49532 |
| 10 | A | 7 | 8 | 4.47936 | 4.43418 |
| 10 | H | 9 | 12 | 4.44068 | 4.38637 |
| 10 | L | 69 | 79 | 9.71437 | 9.69044 |

Computed in JavaScript. Smaller pilot than MODEL-36; separate calibration means rejection rates need not decrease just because residual SSE decreases. Empirical quantiles have sampling uncertainty. Off-grid SD1 is extrapolation. Continuous fitting only addresses discretization within the assumed families, not biological misspecification. No original data, biological validation, or independent software reproduction. Next prioritize primary data and verify the optimizer against an independent implementation.
