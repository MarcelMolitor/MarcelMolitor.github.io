# MOL-ECS-002 — local model sensitivity 01
2026-11-30. AI-assisted synthetic modeling, not peer-reviewed or biologically calibrated.
Verified CI: https://github.com/MarcelMolitor/MarcelMolitor.github.io/actions/runs/46401979085 ; commit c33ac98200e02928229b1ac7d27cb7994ef686a9.
Code: microglia_sensitivity_model.py. Eleven parameters, one-at-a-time ±20%, 23 scenarios including baseline, 44 normalized central finite-difference slopes.
Baseline calcium peak 0.5854508955, AUC 14.7910707851; ERK peak 0.4497180480, AUC 15.3564975616.
| Parameter | Calcium peak | Calcium AUC | ERK peak | ERK AUC |
|---|---:|---:|---:|---:|
| c1 | .111512 | .070024 | .184744 | .185124 |
| c2 | .393823 | .332718 | .165390 | .162652 |
| d1 | -.056971 | -.100676 | -.280115 | -.277000 |
| d2 | -.091518 | -.225399 | -.102467 | -.109006 |
| r1 | .005290 | .037430 | .078878 | .104507 |
| r2 | .008219 | .079412 | .026541 | .038146 |
| pulse | 0 | .791029 | 0 | .727204 |
| tau_ca | -.140467 | -.000000599 | 0 | 0 |
| tau_erk | 0 | 0 | -.282065 | -.053705 |
| ca_interaction | .146448 | .117126 | 0 | 0 |
| erk_interaction | 0 | 0 | .067834 | .066892 |
Largest absolute slopes: c2 for calcium peak; tau_erk for ERK peak, closely followed by d1; pulse for both AUCs. Results conditional on arbitrary baseline, perturbation range and finite simulation window. Zero slopes may reflect model construction or local behavior, not biological absence of influence. No global sensitivity, parameter uncertainty, identifiability or empirical validation established. Next: joint parameter variation and identifiability diagnostics using synthetic data, with explicit distinction from observed biological evidence.
