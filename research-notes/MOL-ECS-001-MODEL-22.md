# MOL-ECS-001-MODEL-22 — Pilot parametric bootstrap calibration
2026-12-01 · AI-assisted synthetic analysis; not experimental or peer reviewed.

Extends [MODEL-21](MOL-ECS-001-MODEL-21.md). Same nuisance grid, time points, observation equations and known Gaussian noise; receptor SD .05, response SD .2, independent decay calibration SD .05. 40 outer datasets with off-grid truths r=.137/.187/.237 cycling by n modulo 3, i=.673/.873/1.073 cycling by floor(n/3) modulo 3, k=.263, p=-1,q=-.6. For each dataset fit joint objective as MODEL-21; simulate 59 parametric bootstrap datasets from the unrestricted fitted parameters. For each bootstrap dataset compute unrestricted minimum and restricted minima fixing p or q individually at the original fitted value, using exact conditional quadratic projection at each nuisance triple. Bootstrap LR cutoff is the 57th order statistic of 59 draws for each coefficient (ceil(.95*(59+1))). Compare marginal profile hulls using these cutoffs with the standard chi-square cutoff 3.841458820694124. This plug-in bootstrap is not inversion of a separate constrained bootstrap at every candidate coefficient value. LCG seed 20261222 and Box-Muller as MODEL-21; outer dataset followed by its bootstrap draws, each draws four R errors, four Y errors and calibration error. First minimum on ties.

| Method | p coverage /40 | q coverage /40 | mean p width | mean q width |
|---|---:|---:|---:|---:|
| Chi-square | 39 | 37 | 1.24100 | 0.72998 |
| Bootstrap | 37 | 39 | 1.22048 | 0.76387 |

Mean bootstrap cutoffs p/q: 3.78106 / 4.24165. 40 outer + 2360 bootstrap datasets, 3553 nuisance triples per dataset. Pilot only: small outer and inner counts imply substantial Monte Carlo uncertainty. Off-grid truth, finite grid, correct model and known noise assumed; bootstrap generators use on-grid fitted nuisance values. Neither procedure is guaranteed calibrated. No biological data or independent reproduction. Calculated in JavaScript. Next prioritize executable reproduction and experimental data acquisition over repeated synthetic extensions.

Deutsch: Pilotvergleich von profilbasierten Intervallen mit parametrischer Bootstrap-Kalibrierung bei Ausgangswerten außerhalb des Anpassungsrasters. Keine biologische Validierung.
