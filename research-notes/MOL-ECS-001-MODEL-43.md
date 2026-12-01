# MOL-ECS-001-MODEL-43 — Four-family recovery with nuisance-grid refitting
2026-12-01 · AI-assisted synthetic benchmark, not peer reviewed.

Based on [MODEL-42](MOL-ECS-001-MODEL-42.md). Same 243 anchor combinations and four attenuation functions, in order P1.5, P2, P3, R. For each design and noise SD 0,2,5 percentage points, each generating family and each anchor combination repeated twice, generate independent additive Gaussian observations. Fit all 243 templates in each of four families by minimum unweighted SSE; select smallest family SSE; ties within 1e-9 share credit equally. Generating templates are included in fitting grids, so this is a closed-world recovery benchmark, not independent validation. Seed 20261208, LCG multiplier 1664525, increment 1013904223, modulus 2^32, uniform (state+.5)/2^32, Box-Muller cosine; draw normals even at SD0. Loop design, SD, generating family, repetition index 0..485 (anchor index modulo 243), time. Anchor ordering s,i,m,r,h as MODEL-42. No reset. 1944 vectors per scenario, 23,328 total, 22,674,816 candidate scores. Equal family weights; eight-point design incurs higher measurement cost.

| Times min | SD pp | Balanced accuracy | P1.5 correct % | P2 correct % | P3 correct % | R correct % | Ties |
|---|---:|---:|---:|---:|---:|---:|---:|
| 10, 20, 30, 40, 45, 60 | 0 | 100.00% | 100.00 | 100.00 | 100.00 | 100.00 | 0 |
| 10, 20, 30, 40, 45, 60 | 2 | 69.08% | 66.87 | 55.97 | 81.69 | 71.81 | 0 |
| 10, 20, 30, 40, 45, 60 | 5 | 55.81% | 48.56 | 35.39 | 74.07 | 65.23 | 0 |
| 30, 35, 40, 42.5, 45, 60 | 0 | 100.00% | 100.00 | 100.00 | 100.00 | 100.00 | 0 |
| 30, 35, 40, 42.5, 45, 60 | 2 | 64.87% | 53.70 | 45.27 | 77.57 | 82.92 | 0 |
| 30, 35, 40, 42.5, 45, 60 | 5 | 56.53% | 44.24 | 33.95 | 69.55 | 78.40 | 0 |
| 30, 40, 42.5, 45, 50, 60 | 0 | 100.00% | 100.00 | 100.00 | 100.00 | 100.00 | 0 |
| 30, 40, 42.5, 45, 50, 60 | 2 | 63.68% | 50.62 | 47.33 | 78.40 | 78.40 | 0 |
| 30, 40, 42.5, 45, 50, 60 | 5 | 57.72% | 43.62 | 36.63 | 79.22 | 71.40 | 0 |
| 10, 20, 30, 35, 40, 45, 50, 60 | 0 | 100.00% | 100.00 | 100.00 | 100.00 | 100.00 | 0 |
| 10, 20, 30, 35, 40, 45, 50, 60 | 2 | 73.61% | 67.08 | 60.91 | 86.42 | 80.04 | 0 |
| 10, 20, 30, 35, 40, 45, 50, 60 | 5 | 57.61% | 49.79 | 37.24 | 74.69 | 68.72 | 0 |

Confusion matrices (rows truth, columns selected; counts, fractional tie credit):
- 10, 20, 30, 40, 45, 60; SD 0: [[486,0,0,0],[0,486,0,0],[0,0,486,0],[0,0,0,486]]
- 10, 20, 30, 40, 45, 60; SD 2: [[325,86,10,65],[103,272,95,16],[8,81,397,0],[103,28,6,349]]
- 10, 20, 30, 40, 45, 60; SD 5: [[236,113,33,104],[143,172,148,23],[24,101,360,1],[133,29,7,317]]
- 30, 35, 40, 42.5, 45, 60; SD 0: [[486,0,0,0],[0,486,0,0],[0,0,486,0],[0,0,0,486]]
- 30, 35, 40, 42.5, 45, 60; SD 2: [[261,106,11,108],[141,220,94,31],[8,95,377,6],[55,23,5,403]]
- 30, 35, 40, 42.5, 45, 60; SD 5: [[215,94,26,151],[128,165,123,70],[26,115,338,7],[74,26,5,381]]
- 30, 40, 42.5, 45, 50, 60; SD 0: [[486,0,0,0],[0,486,0,0],[0,0,486,0],[0,0,0,486]]
- 30, 40, 42.5, 45, 50, 60; SD 2: [[246,118,8,114],[120,230,86,50],[7,95,381,3],[70,31,4,381]]
- 30, 40, 42.5, 45, 50, 60; SD 5: [[212,116,28,130],[128,178,137,43],[15,84,385,2],[98,34,7,347]]
- 10, 20, 30, 35, 40, 45, 50, 60; SD 0: [[486,0,0,0],[0,486,0,0],[0,0,486,0],[0,0,0,486]]
- 10, 20, 30, 35, 40, 45, 50, 60; SD 2: [[326,107,6,47],[93,296,75,22],[12,51,420,3],[62,31,4,389]]
- 10, 20, 30, 35, 40, 45, 50, 60; SD 5: [[242,125,30,89],[137,181,131,37],[21,97,363,5],[111,31,10,334]]

Computed in JavaScript. No empirical noise, parameter probabilities, correlated errors, unknown baseline or off-grid truth. Exact noiseless recovery is favored by including generating templates. Larger maximum spread does not imply reliable four-family selection. Separate design draws are not paired comparisons. No biological validation; all curves are phenomenological. Next test continuous off-grid truth and independent primary data rather than interpret synthetic accuracy as evidence of mechanism.
