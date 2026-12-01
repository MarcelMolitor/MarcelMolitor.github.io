# MOL-ECS-001-MODEL-04 — Parameter-range robustness
2026-12-01 · AI-assisted exploratory mathematical analysis; no experimental measurements.

Three equally weighted independent factorial grids, each with 81 combinations evaluated at four times (972 evaluations). Baseline reproduces MODEL-03. Narrow-gain changes only gain to -0.9/-1/-1.1. Wide-trafficking changes recycling to 0.03/0.15/0.75 and internalization to 0.04/0.2/1 per hour; other parameters unchanged. All ranges illustrative, not empirical priors. Exact MODEL-01 response equation; first-order variance decomposition as in MODEL-03.

| Scenario | Hours | Recycling | Internalization | Decay | Gain | Interaction fraction |
|---|---:|---:|---:|---:|---:|---:|
| baseline | 0.5 | 0.0000 | 0.0031 | 0.0051 | 0.9894 | 0.0024 |
| baseline | 6 | 0.0124 | 0.1023 | 0.2263 | 0.5499 | 0.1091 |
| baseline | 24 | 0.0769 | 0.0939 | 0.3126 | 0.3217 | 0.1949 |
| baseline | 72 | 0.0884 | 0.0884 | 0.3090 | 0.3090 | 0.2051 |
| narrow_gain | 0.5 | 0.0001 | 0.1003 | 0.1623 | 0.7355 | 0.0018 |
| narrow_gain | 6 | 0.0340 | 0.2801 | 0.6196 | 0.0351 | 0.0312 |
| narrow_gain | 24 | 0.1428 | 0.1744 | 0.5804 | 0.0139 | 0.0885 |
| narrow_gain | 72 | 0.1612 | 0.1613 | 0.5637 | 0.0132 | 0.1006 |
| wide_trafficking | 0.5 | 0.0001 | 0.0298 | 0.0050 | 0.9551 | 0.0101 |
| wide_trafficking | 6 | 0.0351 | 0.2594 | 0.1504 | 0.3866 | 0.1686 |
| wide_trafficking | 24 | 0.1171 | 0.1874 | 0.2118 | 0.2190 | 0.2646 |
| wide_trafficking | 72 | 0.1555 | 0.1582 | 0.2026 | 0.2023 | 0.2814 |

## Interpretation
Parameter rankings depend on the assumed ranges. Narrowing gain shifts variance to other parameters; widening trafficking can increase its contribution. These are scenario-dependent properties of a mathematical model, not biological effect sizes. No claim of robust universal ordering. The signed response remains negative by construction; sign reversal has not been modeled. No independent experimental validation.

## Reproduction
[CB2 simulation code](cb2_model04.py). Run python cb2_model04.py to emit CSV. Values above were calculated independently in JavaScript using the same analytic equations; the published Python implementation has not yet been executed.

Deutsch: Drei illustrative Parameterbereiche mit je 81 Kombinationen. Die Rangfolge hängt von den angenommenen Bereichen ab. Keine empirische Kalibrierung.
