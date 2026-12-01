# MOL-ECS-001-MODEL-03 — Global discrete factorial sensitivity
2026-12-01 · AI-assisted mathematical analysis; no experimental measurements.

## Design
The exact MODEL-01 response equation is evaluated at all 81 combinations of four independent, equally weighted three-level parameters. Levels are half, nominal and twice the illustrative state A values from MODEL-02: recycling 0.075/0.15/0.30; internalization 0.10/0.20/0.40; response decay 0.125/0.25/0.50 (all per hour); gain -0.5/-1/-2 (arbitrary units per hour). Stimulation u=1, initial R=1 and Y=0. These are chosen scenarios, not empirically justified distributions.

For each time, calculate population variance V of Y over the full grid. First-order index S_j=Var(E[Y|p_j])/V; total-effect index T_j=E[Var(Y|p_-j)]/V. These are exact finite-grid variance decompositions, not continuous-distribution estimates. Equal-rate limit handled analytically.

## First-order indices
| Hours | Recycling | Internalization | Decay | Gain | Interaction fraction |
|---:|---:|---:|---:|---:|---:|
| 0.5 | 0.0000 | 0.0031 | 0.0051 | 0.9894 | 0.0024 |
| 6 | 0.0124 | 0.1023 | 0.2263 | 0.5499 | 0.1091 |
| 24 | 0.0769 | 0.0939 | 0.3126 | 0.3217 | 0.1949 |
| 72 | 0.0884 | 0.0884 | 0.3090 | 0.3090 | 0.2051 |

## Total-effect indices
| Hours | Recycling | Internalization | Decay | Gain |
|---:|---:|---:|---:|---:|
| 0.5 | 0.0000 | 0.0041 | 0.0066 | 0.9918 |
| 6 | 0.0178 | 0.1425 | 0.3016 | 0.6499 |
| 24 | 0.1226 | 0.1545 | 0.4580 | 0.4725 |
| 72 | 0.1474 | 0.1475 | 0.4626 | 0.4626 |

## Response ranges (arbitrary units)
| Hours | Minimum | Maximum |
|---:|---:|---:|
| 0.5 | -0.9465 | -0.1999 |
| 6 | -7.0255 | -0.2857 |
| 24 | -11.4930 | -0.1580 |
| 72 | -11.9987 | -0.1579 |

## Interpretation
Gain dominates early variation under this particular grid. Later times admit greater contributions from response decay and receptor trafficking. Interaction fractions describe nonadditive model response across the chosen parameter grid, not biological interactions between cell states. Rankings depend on parameter ranges and weighting; no inference to measured CB2 kinetics or population distributions. Next compare alternative ranges and measurement designs, and release a reproducible script.

Deutsch: Vollständiges diskretes 3^4-Faktordesign mit 81 frei gewählten Parameterkombinationen. Varianzzerlegung erster Ordnung und totale Effekte. Keine experimentelle Validierung, keine biologisch kalibrierten Parameter.
