# MOL-ECS-001-MODEL-36 — Fixed rejection thresholds without true noise-scale access
2026-12-01 · AI-assisted synthetic benchmark, not peer reviewed.

Extends [MODEL-35](MOL-ECS-001-MODEL-35.md). Same six times, four generating families, 54 fitting templates, continuous parameter draws and independent Gaussian control variance estimators (8 and 32 degrees of freedom, nested). Score minimum SSE divided by estimated variance. Calibration uses true simulated SD grid 2,3,5,7,10 pp, 1500 draws per B and A per SD. Compare pooled 95th percentile (rank 14250 of 15000) and maximum of five per-SD 95th percentiles (rank 2850 of 3000 each). Thresholds fixed before testing; test-time decision does not use true SD. Independent test at SD 1,2,4,6,8,10,15 pp; 2000 vectors per family and SD. Seed 20261205, same LCG and Box-Muller as MODEL-35; draw five uniforms, six observation normals, 32 control normals per vector. Loop calibration SD, B/A, replicate; then test SD, B/A/H/L, replicate. No reset. 71,000 vectors total, 3,834,000 template evaluations.

| Calibration SD pp | df8 95th percentile | df32 95th percentile |
|---:|---:|---:|
| 2 | 19.87582 | 12.49549 |
| 3 | 16.45522 | 10.89874 |
| 5 | 14.96629 | 10.83543 |
| 7 | 15.63697 | 10.68436 |
| 10 | 15.85978 | 11.40513 |
 
Fixed thresholds: pooled df8/df32 16.41235 / 11.31992; max-grid df8/df32 19.87582 / 12.49549.

| Test SD pp | Family | Pooled df8 rejection % | Max-grid df8 % | Pooled df32 % | Max-grid df32 % |
|---:|---|---:|---:|---:|---:|
| 1 | B | 28.10 | 20.20 | 39.80 | 34.55 |
| 1 | A | 14.20 | 9.10 | 19.85 | 15.15 |
| 1 | H | 42.35 | 32.60 | 64.10 | 57.40 |
| 1 | L | 100.00 | 100.00 | 100.00 | 100.00 |
| 2 | B | 7.30 | 4.65 | 6.90 | 4.70 |
| 2 | A | 6.05 | 3.15 | 6.65 | 4.10 |
| 2 | H | 7.05 | 4.00 | 7.15 | 4.90 |
| 2 | L | 100.00 | 100.00 | 100.00 | 100.00 |
| 4 | B | 5.05 | 3.10 | 3.95 | 2.65 |
| 4 | A | 5.25 | 3.10 | 3.95 | 3.10 |
| 4 | H | 4.15 | 2.35 | 3.55 | 2.65 |
| 4 | L | 88.70 | 80.90 | 97.85 | 97.10 |
| 6 | B | 3.05 | 1.80 | 4.50 | 2.75 |
| 6 | A | 4.70 | 2.75 | 4.55 | 2.95 |
| 6 | H | 4.10 | 2.50 | 3.35 | 2.25 |
| 6 | L | 50.60 | 40.05 | 71.25 | 65.70 |
| 8 | B | 5.15 | 2.90 | 4.80 | 3.80 |
| 8 | A | 5.05 | 3.25 | 5.00 | 3.55 |
| 8 | H | 4.75 | 2.45 | 4.35 | 2.65 |
| 8 | L | 31.75 | 23.55 | 47.90 | 41.20 |
| 10 | B | 5.25 | 3.35 | 5.10 | 3.65 |
| 10 | A | 4.90 | 3.50 | 4.45 | 3.55 |
| 10 | H | 5.55 | 3.70 | 4.55 | 3.00 |
| 10 | L | 23.00 | 15.70 | 33.45 | 27.15 |
| 15 | B | 6.10 | 3.85 | 6.40 | 4.25 |
| 15 | A | 6.10 | 3.90 | 5.90 | 4.25 |
| 15 | H | 5.20 | 3.05 | 5.35 | 3.65 |
| 15 | L | 13.85 | 8.70 | 16.80 | 13.25 |

Computed in JavaScript. Max-grid threshold is an empirical conservative choice over five calibration scales, not a proof of uniform type-I control. Off-grid SD 4,6,8 test interpolation; SD 1 and 15 test extrapolation. Pooled calibration weights SD and candidate families equally; no real-world distribution assumed. Independent variance controls remain essential and are idealized, not biological replicates. Threshold estimation variability, correlated errors, uncertain baseline and continuous parameter fitting remain unresolved. No biological validation. Next reproduce MODEL-34–36 as executable software and prioritize independent empirical time series.
