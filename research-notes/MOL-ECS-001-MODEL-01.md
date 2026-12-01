# MOL-ECS-001-MODEL-01 — Exploratory state-dependent CB2 model
2026-12-01 · AI-assisted mathematical hypothesis; not fitted or peer reviewed.

## Model
Motivated by [REVIEW-01](MOL-ECS-001-REVIEW-01.md), not a direct inference of kinetic parameters from literature.

For fixed baseline cell state s and constant normalized stimulation u in [0,1]:
- dR/dt = k_rec(1-R) - k_int(s) u R
- A = u R
- dY/dt = -k_y Y + b(s) A
- R(0)=1, Y(0)=0.

R is normalized surface receptor availability, A a hypothetical signaling proxy and Y a signed receptor-mediated response relative to matched vehicle, not absolute TNF concentration. Time in hours; rates in inverse hours; b in arbitrary response units per hour. This omits arrestin-specific pathways, receptor synthesis, endogenous ligand dynamics and state transitions. CNR2-deficient control has A=0 in this toy model. Off-target effects are not modeled.

## Analytic solution
For positive lambda = k_rec + k_int(s) u,
R(t)=R_inf+(1-R_inf) exp(-lambda t), R_inf=k_rec/lambda.
Y(t)=b(s)u [R_inf (1-exp(-k_y t))/k_y + (1-R_inf)(exp(-lambda t)-exp(-k_y t))/(k_y-lambda)].
At equal rates replace the second exponential quotient with t exp(-k_y t).

## Illustrative scenarios (arbitrary, not measured)
k_rec=0.15, k_y=0.25, u=1. State A: k_int=0.2, b=-1. State B: k_int=0.8, b=-1. These values deliberately isolate a hypothetical difference in internalization. No assignment to actual inflammatory phenotypes is justified.

| Time (h) | R A | R B | Y A | Y B |
|---:|---:|---:|---:|---:|
| 0.5 | 0.9083 | 0.6816 | -0.4474 | -0.3877 |
| 6 | 0.4985 | 0.1607 | -1.9071 | -0.7551 |
| 24 | 0.4287 | 0.1579 | -1.7229 | -0.6330 |
| 72 | 0.4286 | 0.1579 | -1.7143 | -0.6316 |

## Testable implications and alternatives
If the states differ only in k_int with shared b and recovery, stronger internalization predicts lower sustained receptor availability and weaker magnitude of response. If downstream gain b differs, response differences may instead arise without differential receptor trafficking. Response-only measurements cannot generally distinguish these mechanisms. Measure receptor surface abundance, proximal signaling and downstream response together. Compare a shared-kinetics null model with state-specific kinetics and gain models using held-out donor/batch predictions. Quantify the treatment-by-genotype-by-state-by-time contrast described in REVIEW-01. Use matched time since inflammatory stimulus and distinguish continuous exposure from pulse/washout. A negligible interaction within a prospectively justified margin weakens the joint hypothesis. No fitted estimates, uncertainty intervals, clinical predictions or biological validation.

Deutsch: Illustratives mathematisches Modell mit frei gewählten Parametern, keine Messdaten. Rezeptorverfügbarkeit und nachgeschaltete Zellantwort müssen gemeinsam gemessen werden, um Internalisierung von verändertem Signalgewinn zu unterscheiden.
