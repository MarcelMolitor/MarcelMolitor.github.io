# MOL-ECS-001-MODEL-02 — Sensitivity and identifiability
2026-12-01 · AI-assisted mathematical analysis; no experimental data.

Uses the exact equations and illustrative state A parameters of [MODEL-01](MOL-ECS-001-MODEL-01.md): k_rec=0.15, k_int=0.2, k_y=0.25 per hour, b=-1, u=1. Local dimensionless sensitivity of Y is approximated by [Y(1.01p)-Y(0.99p)]/(0.02Y(p)), varying one parameter at a time. For signed negative b this corresponds to varying its magnitude. These are deterministic calculations, not confidence intervals.

| Time (h) | k_rec | k_int | k_y | b |
|---:|---:|---:|---:|---:|
| 0.5 | 0.001 | -0.049 | -0.062 | 1.000 |
| 6 | 0.148 | -0.433 | -0.646 | 1.000 |
| 24 | 0.555 | -0.575 | -1.008 | 1.000 |
| 72 | 0.571 | -0.571 | -1.000 | 1.000 |

## Structural identifiability under ideal observations
With known constant u>0, exact normalized surface-receptor observations R(t), R(0)=1 and a nonconstant trajectory, the decay rate lambda and plateau q identify k_rec=q lambda and k_int=(1-q)lambda/u. At u=0 or k_int=0 the constant R trajectory cannot identify both rates. If u is unknown, only the product k_int u is identifiable from R. Plateau alone identifies only the ratio of rates.

With exact continuous R and Y, known u>0 and nonzero b, the initial slope Y'(0)=bu identifies b, and k_y=(buR-Y')/Y at nonzero Y. These arguments concern ideal noiseless observations; practical identifiability requires sampling, measurement error and fitted uncertainty. At equilibrium Y_inf=b u q/k_y, so downstream gain and decay cannot be separated from a single equilibrium response. Response-only finite noisy data should not be presumed sufficient; no general structural nonidentifiability theorem for full Y trajectories is claimed.

## Design implications
Early measurements constrain internalization and gain, later receptor measurements constrain plateau, pulse/washout may help constrain recycling. Measure surface receptor abundance and response jointly; measure receptor engagement separately if u is uncertain. Include matched vehicle and genotype controls, independent batches, and held-out predictions. A model with fixed cell states cannot capture state transitions. No biological parameter estimates, novelty or clinical claims.

Deutsch: Lokale Sensitivitäten wurden aus dem illustrativen Modell berechnet. Ideale Rezeptorzeitreihen können bei bekannter Stimulation Internalisierung und Recycling trennen. Einzelne Gleichgewichtsmessungen reichen dafür nicht. Praktische Identifizierbarkeit und experimentelle Validierung bleiben offen.
