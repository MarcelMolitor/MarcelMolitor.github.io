# MOL-ECS-001-MODEL-09 — Fixed-mechanism discrimination design
2026-12-01 · AI-assisted synthetic mathematical comparison; not peer reviewed.

## Methods
Use the two fixed trajectories from [MODEL-08](MOL-ECS-001-MODEL-08.md), with the gain recomputed exactly to match Y at 24 h. Candidate times: 0.25, 0.5, 1, 2, 4, 6, 12, 24, 48, 72 hours. Enumerate 210 distinct four-time schedules. Observe both normalized surface receptor R and arbitrary response Y at each time. For independent Gaussian errors with common covariance under both models, squared standardized separation Q=sum[(R_T-R_G)^2/sigma_R^2+(Y_T-Y_G)^2/sigma_Y^2]; KL divergence for the two fixed mean vectors is Q/2. Five illustrative SD pairs: [[0.05,0.2],[0.1,0.2],[0.05,0.1],[0.025,0.2],[0.05,0.4]]. For each duration cap and noise pair normalize Q by the highest Q among schedules with the same cap, then maximize the minimum ratio across noise pairs. These are fixed simple hypotheses, not refitted composite mechanisms. No sample size or empirical power estimate.

| Hours | R_T minus R_G | Y_T minus Y_G |
|---:|---:|---:|
| 0.25 | -0.130149 | -0.132845 |
| 0.5 | -0.226674 | -0.223366 |
| 1 | -0.347679 | -0.316446 |
| 2 | -0.428487 | -0.319598 |
| 4 | -0.392751 | -0.162136 |
| 6 | -0.337834 | -0.054409 |
| 12 | -0.279236 | 0.011494 |
| 24 | -0.270805 | 0.000000 |
| 48 | -0.270677 | -0.001749 |
| 72 | -0.270677 | -0.001754 |

| Duration cap h | Maximin schedule h | Worst relative Q | MODEL-07 schedule worst relative Q |
|---:|---|---:|---:|
| 24 | 1, 2, 4, 6 | 1.000000 | 0.858924 |
| 48 | 1, 2, 4, 6 | 1.000000 | 0.858803 |
| 72 | 1, 2, 4, 6 | 1.000000 | 0.858803 |

Duration cap means maximum allowed time, not a required final observation. Calculated in JavaScript from analytic equations. Relative Q is not D-efficiency, biological accuracy or probability of selecting a mechanism. The objective favors times of greatest fixed-trajectory separation and can omit late observations; MODEL-07 instead targets parameter estimation. Actual model discrimination must allow competing models to refit nuisance parameters, account for donor and assay variability, include null and combined models, and use held-out experimental data. Independent computational reproduction pending.

Deutsch: Auswahl informativer Messzeitpunkte für zwei festgelegte hypothetische Mechanismen. Keine experimentelle Validierung. Die Zielfunktion unterscheidet sich von MODEL-07; die Messpläne sind nicht unmittelbar austauschbar.
