# MOL-ECS-001-MODEL-31 — Sensitivity of competing cAMP recovery curves
2026-12-01 · AI-assisted synthetic sensitivity analysis, not peer reviewed.

Based on [MODEL-30](MOL-ECS-001-MODEL-30.md). No new experimental data. Enumerate amplitude a=.369,.397,.425 (illustrative ±.028 around reference, not a confidence interval), inhibitory delay d=5,10,15 min with tau=30-d, opposing delay ds=35,40,45 min with tau_s=60-ds, adaptation exponent r=.75,1,1.5. I=a*g(t;d,30-d); G=I(60)*g(t;ds,60-ds); adaptation A=I for t<=30, a*((1+cos(pi*(t-30)/30))/2)^r for 30<t<60, zero thereafter. Both models match the selected 30-minute amplitude and 60-minute recovery by construction. Difference B-A=100*(G-I+A). All 81 combinations equally counted, not a probability distribution. Candidate times below. Thresholds 2,5,10 pp are illustrative absolute separation benchmarks, not statistical power or measured assay noise.

| Time min | Min signed difference pp | Max signed difference pp | Mean absolute difference pp | Fraction >=2 pp | >=5 pp | >=10 pp |
|---:|---:|---:|---:|---:|---:|---:|
| 35 | -3.4534 | -0.2232 | 1.6911 | 33.33% | 0.00% | 0.00% |
| 40 | -12.2795 | 6.9029 | 5.5024 | 83.95% | 51.85% | 12.35% |
| 45 | -22.2932 | 8.4770 | 6.9813 | 85.19% | 55.56% | 23.46% |
| 50 | -10.7774 | 5.8597 | 3.8511 | 66.67% | 32.10% | 3.70% |
| 55 | -4.6146 | 1.8437 | 2.0725 | 43.21% | 0.00% | 0.00% |
| 65 | 1.5212 | 3.2152 | 2.4541 | 85.19% | 0.00% | 0.00% |
| 75 | 0.9113 | 6.6880 | 4.2160 | 88.89% | 40.74% | 0.00% |
| 90 | -1.6749 | 7.5417 | 4.0877 | 77.78% | 37.04% | 0.00% |
| 120 | -2.7628 | 4.7157 | 2.2591 | 59.26% | 0.00% | 0.00% |

Computed in JavaScript. No measurement noise was sampled: thresholds assess separation relative to hypothetical error scales only. Neither ranges nor fractions are empirical uncertainty or statistical significance. Grid is arbitrary, covers only specified model families, and does not establish a universal optimal sample time. Direct branch activity and donor-level data remain necessary. Next compare designs under explicit noise and nuisance parameter refitting, then seek original time-series data.
