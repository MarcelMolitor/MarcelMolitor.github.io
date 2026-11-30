# MOL-ECS-002 — global screening 01
2026-11-30. AI-assisted synthetic modeling, not peer-reviewed or biologically calibrated.
Verified CI: https://github.com/MarcelMolitor/MarcelMolitor.github.io/actions/runs/46402356306 at commit e368e7f931f786b69e3343a5da8ce7208707e4c1.
Two Latin hypercube designs of 512 scenarios each (seeds 20261130 and 20261131), 11 independent uniform parameter ranges ±50% of arbitrary baseline, four outputs, 88 marginal Spearman correlations. Code: microglia_global_sensitivity.py. Values below rounded to three decimals, each pair primary/repeat.
| Parameter | Calcium peak | Calcium AUC | ERK peak | ERK AUC |
|---|---|---|---|---|
| c1 | .171/.231 | .020/.056 | .352/.469 | .180/.203 |
| c2 | .848/.840 | .316/.349 | .308/.300 | .125/.171 |
| d1 | -.063/-.126 | -.137/-.151 | -.514/-.502 | -.339/-.355 |
| d2 | -.143/-.161 | -.242/-.244 | -.176/-.186 | -.155/-.142 |
| r1 | .079/.045 | .100/-.019 | .153/.167 | .158/.030 |
| r2 | .104/-.008 | .193/.123 | .106/.075 | .156/.100 |
| pulse | -.038/.020 | .875/.866 | .053/.046 | .875/.867 |
| tau_ca | -.328/-.212 | -.001/-.052 | -.024/-.027 | -.003/-.070 |
| tau_erk | -.053/.025 | -.044/-.016 | -.583/-.525 | -.093/-.058 |
| ca_interaction | .315/.280 | .137/.104 | .076/.029 | .031/-.015 |
| erk_interaction | .034/-.071 | -.003/-.078 | .130/.069 | .063/.008 |
Largest absolute correlation in both designs: c2 for calcium peak, pulse for both AUCs, tau_erk for ERK peak. Finite-sample correlations between structurally unrelated inputs and outputs illustrate sampling noise. Rankings conditional on model form and assumed input distributions; marginal rank correlations do not decompose variance or identify interactions, establish causality, or demonstrate biological importance. No empirical calibration. Next: parameter identifiability and explicit synthetic recovery experiments, including confounded parameters, measurement noise and independent validation. No conclusions about human receptor interaction.
