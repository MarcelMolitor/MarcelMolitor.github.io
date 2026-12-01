# MOL-ECS-001-MODEL-08 — Competing trafficking and gain mechanisms
2026-12-01 · AI-assisted synthetic model comparison; not peer reviewed.

## Design
Use MODEL-01 equations, u=1, k_rec=0.15/h, k_y=0.25/h, R(0)=1 and Y(0)=0. Reference state A has k_int=0.2/h, b=-1. Compare two explanations of a hypothetical state B response:
- T (trafficking): k_int=0.8/h, b=-1.
- G (gain): k_int=0.2/h, b=-0.367397750. Gain is chosen analytically to match T's Y at 24 h, not fitted to real data.
Both explanations have one state-specific parameter. The common rates are held fixed; this is a constructive comparison, not a statistical model selection experiment.

| Hours | R_T | Y_T | R_G | Y_G |
|---:|---:|---:|---:|---:|
| 0.25 | 0.821976 | -0.219698 | 0.952125 | -0.086853 |
| 0.5 | 0.681587 | -0.387730 | 0.908261 | -0.164365 |
| 1 | 0.483571 | -0.611356 | 0.831250 | -0.294910 |
| 2 | 0.283847 | -0.798236 | 0.712334 | -0.478638 |
| 6 | 0.160712 | -0.755057 | 0.498547 | -0.700648 |
| 24 | 0.157895 | -0.632995 | 0.428700 | -0.632995 |
| 48 | 0.157895 | -0.631582 | 0.428571 | -0.629834 |
| 72 | 0.157895 | -0.631579 | 0.428571 | -0.629825 |

## Discriminating predictions
At 24 h the downstream responses match by construction, while surface receptor abundance differs. Earlier Y trajectories also differ. Under T, state B has a smaller surface receptor trajectory than A for all positive times; under G, R_B=R_A exactly. At t=0, Y'_T=-1 while Y'_G=-0.367398 in arbitrary units/h. This separation depends on shared fixed rates and known receptor stimulation. Unknown engagement, receptor synthesis, baseline normalization, coupled trafficking/gain and state changes could invalidate either simple explanation.

## Next experimental comparison
Include shared-state null, trafficking-only, gain-only and combined models. Jointly fit R and Y time series with donor/batch effects and assay error, evaluate held-out biological units and report uncertainty; do not select a mechanism from a single endpoint. Include CNR2-deficient and vehicle controls as in REVIEW-01. The 1,2,6,24 h design from MODEL-07 is a candidate, not optimized for model discrimination. Earlier proximal measurements can help if technically feasible. No sample size or empirical effect magnitude established.

Calculated directly from analytic equations in JavaScript. No experimental measurements or independent validation.

Deutsch: Zwei konkurrierende Modellmechanismen liefern bei 24 Stunden dieselbe hypothetische Zellantwort, aber unterschiedliche Rezeptorverfügbarkeit. Gemeinsame Zeitreihenmessungen können unter den Modellannahmen helfen, die Mechanismen zu unterscheiden.
