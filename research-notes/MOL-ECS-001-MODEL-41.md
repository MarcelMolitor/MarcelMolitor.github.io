# MOL-ECS-001-MODEL-41 — Competing attenuation functions with identical recovery anchors
2026-12-01 · AI-assisted synthetic hypothesis comparison, not peer reviewed.

Based on [MODEL-40](MOL-ECS-001-MODEL-40.md). Keep a=.58181541730485, b=.32593947458616, g(t,tau)=(t/tau)exp(1-t/tau), I=a*g(t,20), G=b*g(t,10). Let x=max(0,t-30)/30, q=G(60)/I(60)=0.0557825400371, L=-ln(q). Compare D=exp(-L*x^p) for p=1.5,2,3 and D=1/(1+(1/q-1)*x^2). Each satisfies D(30)=1, D'(30)=0 and D(60)=q, and all are nonincreasing, positive and bounded by 1. Net C=100*(1+G-I*D). These are alternative phenomenological functions, not demonstrated distinct molecular mechanisms. No empirical fitting. 

| Time min | Power 1.5 % | Quadratic % | Cubic % | Rational % |
|---:|---:|---:|---:|---:|
| 30 | 60.30000 | 60.30000 | 60.30000 | 60.30000 |
| 35 | 69.84457 | 64.97439 | 61.90728 | 76.65046 |
| 40 | 81.92787 | 75.42807 | 68.02346 | 91.63116 |
| 45 | 90.91090 | 86.20176 | 78.28273 | 97.26015 |
| 50 | 96.24018 | 93.98636 | 89.18501 | 99.17695 |
| 55 | 98.89739 | 98.24506 | 96.75913 | 99.81159 |
| 60 | 100.00000 | 100.00000 | 100.00000 | 100.00000 |
| 65 | 100.34112 | 100.47377 | 100.66213 | 100.03677 |
| 75 | 100.29807 | 100.34643 | 100.36670 | 100.01067 |
| 90 | 100.09615 | 100.09833 | 100.09841 | 99.98334 |
| 120 | 100.00653 | 100.00653 | 100.00653 | 99.99119 |

Over 30–120 min in .1-min increments, maximum across-model spread 23.62000 pp at 40.2 min. This is a grid-based maximum under fixed parameters, not experimental power or an optimized sampling design. Post-recovery maxima on 60–180 min grid:
- Power 1.5: 100.37799% at 68.1 min
- Quadratic: 100.50028% at 67.1 min
- Cubic: 100.66596% at 65.6 min
- Rational: 100.03699% at 65.6 min

Computed in JavaScript. Identical anchor values do not identify attenuation shape. Ideal NF449 curves differ by the same absolute amount as net curves if G is unchanged; PTX predictions are identical by assumption. Distinguishing candidate curves requires actual time-series observations, measurement error and nuisance-parameter sensitivity. Earlier onset discrepancy from MODEL-40 remains unresolved. No biological validation, no claim of receptor desensitization or direct G-protein measurement. Next prioritize numerical primary data and robustness to uncertainty in onset and recovery anchors.
