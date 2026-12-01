# MOL-ECS-001-MODEL-05 — Candidate sampling-time design
2026-12-01 · AI-assisted mathematical design analysis; not experimental or peer reviewed.

## Design
Use the analytic MODEL-01 R and Y trajectories with u=1, R(0)=1 and Y(0)=0. Candidate hours: 0.25, 0.5, 1, 2, 4, 6, 12, 24, 48, 72. Choose four distinct times (210 possible schedules), observe both R and Y once per time, and assume independent additive Gaussian measurement errors with illustrative standard deviations 0.05 (R) and 0.2 (Y units). Treat these as design assumptions, not estimated noise. Baseline normalization is assumed known. Use four equally weighted illustrative parameter scenarios [k_rec,k_int,k_y,b]: [[0.15,0.2,0.25,-1],[0.15,0.8,0.25,-1],[0.075,0.4,0.5,-0.5],[0.3,0.1,0.125,-2]]. Derivatives with respect to log magnitude of each parameter calculated by central differences with step 0.0001. Information matrix F=sum J^T W J, W=diag(1/0.05^2,1/0.2^2). Rank schedules by mean log determinant of F across scenarios (local D criterion averaged across scenarios). No fitted parameters, no donor effects, no experimental sample size inference.

## Results
| Rank | Times (hours) | Mean log determinant |
|---:|---|---:|
| 1 | 2, 4, 48, 72 | 14.154202 |
| 2 | 2, 4, 12, 72 | 14.149169 |
| 3 | 1, 2, 6, 72 | 14.147397 |
| 4 | 1, 2, 6, 48 | 14.138437 |
| 5 | 2, 4, 12, 48 | 14.138378 |
| Reference | 0.5, 6, 24, 72 | 12.885148 |

Best grid schedule: 2, 4, 48, 72 h. Reference relative geometric D-efficiency exp((reference-best)/4) = 0.7281. This is a relative model-based design metric, not statistical power or biological accuracy. Scores for the four scenarios in best design: 16.240118, 11.657234, 8.234635, 20.484820; reference: 14.384952, 11.007574, 6.852240, 19.295825. Calculated in JavaScript using Cholesky log determinants; no independent implementation check yet.

## Limitations
Only the specified grid, equal scenario weighting, fixed noise and four distinct measurements are considered. No time cost or maximum exposure constraint is modeled. Late time points may be nearly redundant in the model; real cells can change state, viability and receptor abundance. Do not equate local information with practical identifiability. Preserve early signaling-specific endpoints and matched vehicle/genotype controls from REVIEW-01. Before experimental use, estimate assay noise, include biological replicates and test robustness to correlated errors and alternative kinetics.

Deutsch: Modellbasierte Auswahl von vier Messzeitpunkten aus zehn Kandidaten. Das Ergebnis gilt nur für die gewählten Modellannahmen und ist kein experimentell bestätigter optimaler Zeitplan.
