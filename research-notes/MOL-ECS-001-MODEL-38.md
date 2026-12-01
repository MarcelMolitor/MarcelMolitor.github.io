# MOL-ECS-001-MODEL-38 — Variable projection for bounded cAMP fitting
2026-12-01 · AI-assisted synthetic optimizer comparison, not peer reviewed.

Based on [MODEL-37](MOL-ECS-001-MODEL-37.md). For either candidate family, prediction is 100+a*b(t;d,z), where b=100 times the unit-amplitude signed response. With fixed d,z, the exact bounded least-squares amplitude is clip(sum b_i(y_i-100)/sum b_i^2,.369,.425). Denominator nonzero because t=30 is included and b=-100 there. Thus remove amplitude from numerical search. Compare MODEL-37's two-start three-coordinate search against two-dimensional profiled search initialized at the best four of a uniform 11x11 grid over d=5..15 and z=35..45 (B) or .75..1.5 (A). Initial steps one tenth range; same coordinate order negative then positive, improvement >1e-10, halve if no move, stop relative step <1e-6 or 150 sweeps. Both are heuristic nonlinear searches; only amplitude minimization is exact. Different restart budgets, no speed comparison. Six times 30,40,45,75,90,120 min. Generate 100 off-grid vectors per family per SD 0,1,5,10, fitting only the known generating family to isolate optimization. Continuous uniforms same bounds, iid Gaussian noise. Seed 20261207, same LCG and Box-Muller as MODEL-36; loop SD, family B/A, replicate; draw amplitude, delay, third parameter, then six normals even at SD0. 800 vectors, 1600 fits. 

| SD pp | Profile better (>1e-5 SSE) | Tie within 1e-5 | Profile worse | Mean SSE old | Mean SSE profile | Max SSE old | Max SSE profile | Max profile-minus-old (nonnegative) |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 13 | 187 | 0 | 0.063731173 | 3.1756371e-8 | 6.3848020 | 0.0000043223029 | 1.0065898e-10 |
| 1 | 9 | 190 | 1 | 3.4505253 | 3.3451037 | 13.997475 | 13.997475 | 0.30676158 |
| 5 | 5 | 195 | 0 | 100.44809 | 100.36091 | 261.01033 | 260.37641 | 6.5369932e-12 |
| 10 | 3 | 197 | 0 | 502.82605 | 502.66843 | 1732.0534 | 1732.0534 | 8.0078166e-11 |

Computed in JavaScript. No rejection thresholds or family classification evaluated; improved objective is not equivalent to improved classification. No global optimum guarantee, no independent numerical implementation, no real data or biological validation. Profile amplitude is conditional on fixed baseline, homoscedastic residual objective and given bounds. Next verify against independent software and obtain numerical primary pathway time series rather than indefinitely expanding synthetic scenarios.
