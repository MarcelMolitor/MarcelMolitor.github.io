# MOL-ECS-001-MODEL-11 — Four-model synthetic benchmark
2026-12-01 · AI-assisted computational analysis; not experimental or peer reviewed.

Extends [MODEL-10](MOL-ECS-001-MODEL-10.md). Four nested candidate mechanisms: N (fixed internalization 0.2/h, gain -1), T (variable internalization), G (variable negative gain), TG (both variable). All fit unknown recycling and response decay. This is a state-B-only benchmark relative to fixed reference internalization and gain, not a joint state-A/B experiment.

All candidates use exhaustive grid least squares with the MODEL-01 analytic solution, u=1. Recycling grid 0.075/0.15/0.3; decay 0.125/0.25/0.5 per hour. Variable internalization grid 0.1/0.2/0.4/0.6/0.8/1/1.2; variable gain magnitudes 0.2/0.37/0.55/0.75/1/1.25/1.5. Candidate counts 9, 63, 63, 441. Gaussian independent errors SD R=0.05, Y=0.2. Train at 1,2,6,24 h; separate noisy test observations at 0.5,4,12,48 h from the same underlying parameter scenario. Select using training weighted RSS + k log(8), k=2,3,3,4 respectively (BIC-like heuristic, not calibrated evidence on a discrete grid). Ties resolved by model order N,T,G,TG. Test data not used for selection.

100 datasets per truth N,T,G,TG with internalization/gain magnitudes respectively (0.2,1), (0.8,1), (0.2,0.37), (0.8,0.55). Recycling and decay cycle through the stated grids by n modulo 3 and floor(n/3) modulo 3, n=0..99. Truth parameters lie on fitting grid; this favorable assumption limits generalization. LCG seed 20261201; multiplier 1664525, increment 1013904223, modulus 2^32; uniform (state+0.5)/2^32; Box-Muller cosine, two uniforms per draw. Iterate truth order then replicate; generate training then test, R then Y each time.

## Selection counts (rows truth, columns selected)
| Truth | N | T | G | TG |
|---|---:|---:|---:|---:|
| N | 91 | 1 | 6 | 2 |
| T | 0 | 75 | 0 | 25 |
| G | 1 | 0 | 99 | 0 |
| TG | 0 | 33 | 0 | 67 |

## Mean held-out weighted RSS by candidate (not selection-conditioned)
| Truth | N | T | G | TG |
|---|---:|---:|---:|---:|
| N | 8.235 | 8.806 | 9.363 | 9.759 |
| T | 100.471 | 11.513 | 91.723 | 12.250 |
| G | 27.540 | 28.220 | 11.051 | 11.770 |
| TG | 102.838 | 12.838 | 86.595 | 10.882 |

400 datasets, 1600 candidate fits. Separate time observations are synthetic, not independent donors or external validation. Correct selection is conditional on chosen truths, coarse grids, noise, penalty, and model family; no empirical power or biological inference. Unknown shared rates now fitted but no variable engagement, off-target effects or between-donor variation. Next evaluate off-grid truths and continuous optimization. Calculated in JavaScript; standalone reproduction and independent verification pending.

Deutsch: Vier konkurrierende Modelle mit einheitlicher Gittersuche, zwei zusätzlich unbekannten Raten und separaten synthetischen Testzeitpunkten. Keine experimentelle Validierung.
