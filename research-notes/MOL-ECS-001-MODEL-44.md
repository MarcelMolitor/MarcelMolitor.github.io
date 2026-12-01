# MOL-ECS-001-MODEL-44 — Off-grid four-family recovery with paired design comparisons
2026-12-01 · AI-assisted synthetic benchmark, not peer reviewed.

Based on [MODEL-43](MOL-ECS-001-MODEL-43.md) and MODEL-42. Keep the 243 fitting templates per family, but generate continuous independent uniform s=8+4u, i=18+4u, m=28+4u, r=55+10u, h=.369+.056u; same amplitude construction and attenuation equations. All parameters remain within assumed bounds; no outside-family truth. For each SD 0,2,5 pp, each of four families P1.5,P2,P3,R, generate 600 vectors across the union of candidate times (10, 20, 30, 35, 40, 42.5, 45, 50, 60 min). Add iid Gaussian errors; each design sees the corresponding subset of the same observations, allowing paired design comparisons. Fit by minimum unweighted SSE across all 972 templates; ties within 1e-9 share credit equally. Seed 20261209, LCG multiplier 1664525, increment 1013904223, modulus 2^32, uniform (state+.5)/2^32, Box-Muller cosine; draw five uniforms then normals in ascending union-time order even at SD0. Loop SD, truth family, replicate, design. No reset. 7200 independently generated union-time vectors, 28,800 design-specific fits and 27,993,600 template scores. Equal family weights, illustrative uniform distributions, no empirical priors.

| Times min | SD pp | Balanced accuracy | P1.5 correct % | P2 correct % | P3 correct % | R correct % | Ties |
|---|---:|---:|---:|---:|---:|---:|---:|
| 10, 20, 30, 40, 45, 60 | 0 | 79.46% | 72.83 | 74.00 | 88.67 | 82.33 | 0 |
| 30, 35, 40, 42.5, 45, 60 | 0 | 79.21% | 57.67 | 78.83 | 94.17 | 86.17 | 0 |
| 30, 40, 42.5, 45, 50, 60 | 0 | 78.33% | 66.33 | 74.17 | 93.17 | 79.67 | 0 |
| 10, 20, 30, 35, 40, 45, 50, 60 | 0 | 83.29% | 78.00 | 77.33 | 92.00 | 85.83 | 0 |
| 10, 20, 30, 40, 45, 60 | 2 | 66.38% | 60.50 | 52.17 | 78.33 | 74.50 | 0 |
| 30, 35, 40, 42.5, 45, 60 | 2 | 67.50% | 58.67 | 47.67 | 77.33 | 86.33 | 0 |
| 30, 40, 42.5, 45, 50, 60 | 2 | 67.29% | 55.83 | 52.50 | 80.50 | 80.33 | 0 |
| 10, 20, 30, 35, 40, 45, 50, 60 | 2 | 69.42% | 61.33 | 51.50 | 83.67 | 81.17 | 0 |
| 10, 20, 30, 40, 45, 60 | 5 | 55.92% | 48.33 | 36.00 | 70.00 | 69.33 | 0 |
| 30, 35, 40, 42.5, 45, 60 | 5 | 57.29% | 48.00 | 35.17 | 67.83 | 78.17 | 0 |
| 30, 40, 42.5, 45, 50, 60 | 5 | 57.46% | 45.33 | 35.17 | 70.17 | 79.17 | 0 |
| 10, 20, 30, 35, 40, 45, 50, 60 | 5 | 57.29% | 51.33 | 37.67 | 70.83 | 69.33 | 0 |

Confusion matrices (rows truth, columns selected):
- 10, 20, 30, 40, 45, 60; SD 0: [[437,77,0,86],[93,444,39,24],[0,68,532,0],[100,6,0,494]]
- 30, 35, 40, 42.5, 45, 60; SD 0: [[346,143,0,111],[28,473,72,27],[0,35,565,0],[71,12,0,517]]
- 30, 40, 42.5, 45, 50, 60; SD 0: [[398,140,0,62],[91,445,48,16],[0,41,559,0],[87,35,0,478]]
- 10, 20, 30, 35, 40, 45, 50, 60; SD 0: [[468,71,0,61],[91,464,27,18],[0,48,552,0],[79,6,0,515]]
- 10, 20, 30, 40, 45, 60; SD 2: [[363,139,12,86],[143,313,114,30],[8,121,470,1],[133,19,1,447]]
- 30, 35, 40, 42.5, 45, 60; SD 2: [[352,122,13,113],[152,286,114,48],[6,129,464,1],[68,14,0,518]]
- 30, 40, 42.5, 45, 50, 60; SD 2: [[335,104,6,155],[135,315,101,49],[5,112,483,0],[94,24,0,482]]
- 10, 20, 30, 35, 40, 45, 50, 60; SD 2: [[368,132,14,86],[138,309,120,33],[4,93,502,1],[87,24,2,487]]
- 10, 20, 30, 40, 45, 60; SD 5: [[290,151,42,117],[142,216,199,43],[31,147,420,2],[144,33,7,416]]
- 30, 35, 40, 42.5, 45, 60; SD 5: [[288,109,23,180],[162,211,150,77],[24,158,407,11],[116,14,1,469]]
- 30, 40, 42.5, 45, 50, 60; SD 5: [[272,125,34,169],[162,211,167,60],[28,144,421,7],[104,17,4,475]]
- 10, 20, 30, 35, 40, 45, 50, 60; SD 5: [[308,133,45,114],[134,226,184,56],[25,143,425,7],[152,27,5,416]]

Computed in JavaScript. Off-grid noise-free errors can arise purely from grid discretization, not biology. Differences versus MODEL-43 also reflect a different truth distribution and random draws, not a paired comparison across studies. Eight-point plan costs more observations than six-point plans. No measured assay errors, donor data, independent reproduction or biological validation. Next compare continuous fitting using variable projection and seek primary paired experimental measurements.
