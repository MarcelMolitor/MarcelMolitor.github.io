# MOL-ECS-001-MODEL-35 — Noise scale uncertainty and independent calibration
2026-12-01 · AI-assisted synthetic benchmark, not peer reviewed.

Extends [MODEL-34](MOL-ECS-001-MODEL-34.md), six-point design 30,40,45,75,90,120 min, same four generating families, continuous parameter ranges and 54 fitting templates. True Gaussian SD 2,5,10 pp. Compare known scale, scale underestimated by 30%, overestimated by 30%, and two independent residual variance estimators with 8 or 32 degrees of freedom. Simulate independent standard normals Z_j; estimated variance = true variance * sum(Z_j^2)/df. First eight draws nested in the 32. This models ideal independent noise controls with known zero mean, not donor replicates or empirical variance. Score minimum SSE divided by assumed variance. Calibrate known-scale and each estimated-scale score separately at each true SD using 2000 B and 2000 A samples, rank 3800. Misestimated-scale methods reuse known-scale threshold. Test with 2000 fresh samples per family; all methods share each vector and control draws. Seed 20261204, same LCG and Box-Muller as MODEL-34. Draw five uniforms, six observation normals, 32 control normals per vector. Loop SD, calibration B/A, test B/A/H/L, replicate; no reset. 36,000 vectors, 1,944,000 template evaluations. Thresholds depend on true SD because the fixed fitting grid introduces mismatch; estimated-scale calibration is therefore an oracle scenario, not a fully noise-agnostic method.

| True SD pp | Known threshold | df8 threshold | df32 threshold |
|---:|---:|---:|---:|
| 2 | 10.77104 | 18.87539 | 12.28135 |
| 5 | 9.46676 | 15.94155 | 10.69213 |
| 10 | 9.85666 | 16.26073 | 10.99495 |

| True SD pp | Family | Known rejection % | Underestimate % | Overestimate % | df8 estimate % | df32 estimate % |
|---:|---|---:|---:|---:|---:|---:|
| 2 | B | 5.55 | 41.85 | 0.45 | 5.45 | 6.30 |
| 2 | A | 4.30 | 36.75 | 0.40 | 4.15 | 3.90 |
| 2 | H | 5.15 | 48.05 | 0.10 | 5.40 | 5.00 |
| 2 | L | 100.00 | 100.00 | 100.00 | 100.00 | 100.00 |
| 5 | B | 6.50 | 32.10 | 0.60 | 4.10 | 5.40 |
| 5 | A | 4.65 | 33.45 | 0.20 | 4.35 | 4.15 |
| 5 | H | 4.45 | 30.95 | 0.20 | 4.40 | 4.20 |
| 5 | L | 94.15 | 99.70 | 71.35 | 70.05 | 89.30 |
| 10 | B | 5.35 | 36.95 | 0.25 | 5.05 | 5.55 |
| 10 | A | 5.65 | 37.00 | 0.40 | 5.30 | 5.50 |
| 10 | H | 5.05 | 34.40 | 0.20 | 4.70 | 5.40 |
| 10 | L | 37.70 | 79.00 | 8.35 | 21.15 | 32.50 |

Computed in JavaScript. Independent controls can reduce systematic scale misspecification, but finite calibration degrees of freedom introduce uncertainty and require separately calibrated thresholds. No real data, inferred biological noise, unknown-SD universal threshold, or biological validation. Next calibrate across a range of unknown SD values without oracle access, and prioritize original donor-level data.
