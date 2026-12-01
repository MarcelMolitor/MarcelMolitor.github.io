# MOL-ECS-001-MODEL-25 — Ligand-dependent delivery amplitude hypothesis
2026-12-01 · AI-assisted conditional simulation, not fitted to 2-AG or peer reviewed.

Motivation: [VALID-06](MOL-ECS-001-VALID-06.md), supplementary Fig. 2 of https://doi.org/10.1007/s00018-025-05961-w reports no detectable anterograde trafficking with 2-AG and JZL184 in the tested condition. Non-detection is not evidence of exactly zero delivery. No new extraction of supplementary values in this report.

Use rounded immediate-delivery parameters from [VALID-05](MOL-ECS-001-VALID-05.md): v=.0309884,l=.1180752,a=.3433771,m=30,P=.4524947,k=.4363188,d=0. Hold labelled cohort and vehicle fixed solely to isolate delivery amplitude. Define hypothetical ligand factor f in [0,1], U_f=f*P*(1-exp(-k*t)), B_f=100*(A+U_f)/S_vehicle. f=1 reproduces the rounded CP 55,940 exploratory fit; f=0 is a counterfactual, NOT a measured 2-AG trajectory. Intermediate f values arbitrary. Labelled cohort A unchanged by construction; activation efficacy not measured or assumed equivalent biologically.

| Time h | A percent basal | B f=0 | B f=.25 | B f=.5 | B f=1 |
|---:|---:|---:|---:|---:|---:|
| 0.5 | 34.33773 | 36.25517 | 38.59624 | 40.93731 | 45.61944 |
| 1 | 34.33771 | 38.26964 | 42.72758 | 47.18552 | 56.10141 |
| 2 | 34.33771 | 42.60489 | 50.77594 | 58.94700 | 75.28910 |
| 3 | 34.33771 | 47.37380 | 58.76534 | 70.15689 | 92.93998 |
| 4 | 34.33771 | 52.60641 | 66.91138 | 81.21635 | 109.82628 |
| 6 | 34.33771 | 64.57734 | 84.29989 | 104.02244 | 143.46755 |

Computed in JavaScript. At fixed time and common vehicle, B_f is affine in f. A single time point identifies only the delivery product f*P*(1-exp(-k*t)) if A and absolute S_vehicle are known; unknown delivery kinetics and amplitude cannot be separated from that endpoint. Relative surface recovery can occur even for f=0 because the control denominator declines. A ligand-specific comparison requires matched time series, independent calibrated surface abundance and engagement, and control for ligand metabolism; do not infer signaling bias from trafficking alone. Test shared versus ligand-specific labelled kinetics and delivery parameters on independent biological replicates. No 2-AG parameter estimates, new fit, causal attribution or biological validation.

Deutsch: Hypothetische Variation der Nachlieferungsamplitude bei unveränderten übrigen Parametern. Keine gemessene 2-AG-Zeitreihe; fehlende Nachweisbarkeit ist nicht gleich null.
