# MOL-ECS-001-MODEL-20 — Joint versus plug-in estimation with noisy receptor measurements
2026-12-01 · AI-assisted synthetic analysis; not experimental or peer reviewed.

Extends [MODEL-19](MOL-ECS-001-MODEL-19.md). Times .5,2,6,24 h; R(t)=r/(r+i)+(1-r/(r+i))*exp(-(r+i)t), Y=p J+q(H-J) as in MODEL-18, u_s=1. Truth p=-1,q=-.6,k=.25; r cycles .125/.175/.225 by n modulo 3 and i cycles .65/.85/1.05 by floor(n/3) modulo 3. 100 datasets per receptor SD .025/.05/.1. Independent Gaussian R and Y errors (Y SD .2), independent decay calibration C=k+error SD .05/h. Fit r grid .05 to .30 step .025; i grid .30 to 1.20 step .05; k grid .10 to .50 step .025. Unconstrained least squares p,q conditional on each r,i,k. Plug-in first minimizes standardized R residuals over r,i, then minimizes standardized Y and calibration residuals over k. Joint minimizes sum of all three standardized residual terms over all grids. Same paired observations, first minimum on tie. Truths on grid. LCG seed 20261220, multiplier 1664525, increment 1013904223, modulus 2^32, uniform (state+.5)/2^32; Box-Muller cosine; iterate SD then replicate, draw all R errors, all Y errors, then calibration error.

| R SD | Plug-in p/q RMSE | Joint p/q RMSE | Plug-in r/i RMSE | Joint r/i RMSE | Plug-in k RMSE | Joint k RMSE | Joint lower p/q squared error /100 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.025 | 0.23062 | 0.22903 | 0.05123 | 0.05154 | 0.04486 | 0.04486 | 5 |
| 0.05 | 0.22334 | 0.22510 | 0.09503 | 0.09439 | 0.04730 | 0.04730 | 6 |
| 0.1 | 0.22984 | 0.23285 | 0.15167 | 0.14979 | 0.04670 | 0.04670 | 18 |

300 paired synthetic datasets, 600 final estimator outputs; 3553 candidate grid triples per dataset evaluated for joint estimation. Pooled RMSE over coefficient pairs; k RMSE per scalar. Joint fitting minimizes training objective but need not reduce parameter error. Conditional on known Gaussian SDs, correct model, on-grid truths, finite bounds and ideal independent calibration. No coverage intervals, donor effects, biological measurements, independent reproduction or standalone executable. Calculated in JavaScript. Next assess uncertainty coverage and off-grid truths, or prioritize experimental time-series acquisition.

Deutsch: Gepaarter Vergleich zweistufiger und gemeinsamer Parameterschätzung bei verrauschter Rezeptorverfügbarkeit. Keine biologische Validierung.
