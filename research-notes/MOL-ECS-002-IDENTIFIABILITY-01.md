# MOL-ECS-002 — conditional identifiability 01
2026-11-30. AI-assisted synthetic modeling, not peer-reviewed or biologically calibrated.
Verified CI: https://github.com/MarcelMolitor/MarcelMolitor.github.io/actions/runs/46402757165 ; commit 89f128dd8fe305e8d3aa9161d455628824d5042d.
Code: microglia_identifiability.py. Fixed known receptor kinetics and calcium response time constant. Linear least squares recovery of weights [0.2,1.0,0.5], independent Gaussian measurement noise SD 0.02, 100 seeded replicates per design.
| Design | Timepoints | Rank | Condition number | Interaction median | Empirical p05 | Empirical p95 |
|---|---:|---:|---:|---:|---:|---:|
| Combined only | 61 | 3 | 1243.463 | 1.302446 | -10.423228 | 8.686406 |
| Factorial | 244 | 3 | 8.476 | .500367 | .405251 | .572376 |
| Factorial multiple doses | 488 | 3 | 7.596 | .504462 | .463611 | .540455 |
All designs recover the truth numerically without noise. Combined-only design is full rank but poorly conditioned and practically unstable under assumed noise. Factorial multiple doses has narrowest empirical interval among tested designs, but measurement budgets differ, and comparison cannot isolate the effect of design from number of observations. These empirical quantiles are not confidence intervals for real biology. Noise model, fixed kinetics and arbitrary parameter scale limit conclusions. Next compare equal measurement budgets, then investigate unknown kinetic parameters, correlated noise and independent synthetic validation. No evidence of actual receptor interaction or clinical effects.
