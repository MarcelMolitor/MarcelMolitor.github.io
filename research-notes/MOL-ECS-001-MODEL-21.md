# MOL-ECS-001-MODEL-21 — Synthetic marginal interval coverage
2026-12-01 · AI-assisted synthetic analysis; not experimental or peer reviewed.

Extends [MODEL-20](MOL-ECS-001-MODEL-20.md). Identical design, grid, truth cycling and Gaussian error SDs as MODEL-20, but new LCG seed 20261221; same draw order. 100 datasets per receptor SD. Joint weighted least squares over 3553 nuisance triples and conditional unconstrained p,q least squares. Compare nominal 95% conditional Wald intervals at the best nuisance triple (estimate ±1.96 conditional SE, known Y SD .2) against grid-profile likelihood-ratio intervals. At each nuisance triple with objective S <= S_min+3.841458820694124, project the quadratic conditional objective onto each coefficient separately: center at its conditional estimate and radius sqrt((S_min+3.841458820694124-S)*conditional variance). Report enclosing hull over all eligible triples. Conditional covariance is .04*(X'X)^(-1). Profile hull may include gaps; marginal intervals, not simultaneous joint confidence regions. Chi-square threshold is asymptotic and not guaranteed calibrated for small samples, finite grids or bounded nuisance parameters.

| R SD | Conditional p coverage /100 | Conditional q coverage /100 | Profile p coverage /100 | Profile q coverage /100 | Mean conditional p width | Mean conditional q width | Mean profile p width | Mean profile q width |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.025 | 93 | 69 | 95 | 96 | 1.09549 | 0.36460 | 1.18029 | 0.72733 |
| 0.05 | 92 | 64 | 94 | 95 | 1.09753 | 0.36777 | 1.21060 | 0.74433 |
| 0.1 | 92 | 70 | 96 | 96 | 1.06361 | 0.36514 | 1.22950 | 0.77827 |

300 synthetic datasets; 1,065,900 conditional fits. Coverage is empirical simulation frequency, not guaranteed confidence level. Truth nuisance parameters on grid, exact model, known noise, ideal calibration. No experimental data or biological validation, no independent reproduction yet. Next test off-grid truth and bootstrap calibration or acquire experimental data.

Deutsch: Vergleich bedingter und profilbasierter marginaler Unsicherheitsintervalle. Keine empirische biologische Parameterschätzung.
