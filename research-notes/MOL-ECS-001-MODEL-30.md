# MOL-ECS-001-MODEL-30 — Competing explanations of cAMP recovery
2026-12-01 · AI-assisted synthetic counterexamples; not fitted or peer reviewed.

Based on [MODEL-29](MOL-ECS-001-MODEL-29.md) and [VALID-07](MOL-ECS-001-VALID-07.md), not a new primary data extraction. Define I(t)=.397*g(t;10,20) using MODEL-29 pulse. Model B (opposing branches): G(t)=I(60)*g(t;40,20), C_B=100*(1+G-I). Model A (finite adaptation): inhibitory A(t)=I(t) for t<=30, .397*(1+cos(pi*(t-30)/30))/2 for 30<t<60, zero thereafter; C_A=100*(1-A). Model N (no additional adaptation): C_N=100*(1-I). Time in minutes. A is a phenomenological smooth shutoff, not a receptor mechanism. B and A exactly reproduce 30 and 60 min anchors by construction; N is a negative comparator. 

| Time min | B opposing branches % | A adaptation % | N unmodified inhibitory pulse % |
|---:|---:|---:|---:|
| 0 | 100.00000 | 100.00000 | 100.00000 |
| 10 | 100.00000 | 100.00000 | 100.00000 |
| 20 | 67.27288 | 67.27288 | 67.27288 |
| 30 | 60.30000 | 60.30000 | 60.30000 |
| 35 | 61.35201 | 62.95940 | 61.35201 |
| 40 | 63.88110 | 70.22500 | 63.88110 |
| 45 | 78.90293 | 80.15000 | 67.18233 |
| 50 | 89.04639 | 90.07500 | 70.79037 |
| 55 | 95.73466 | 97.34060 | 74.40796 |
| 60 | 100.00000 | 100.00000 | 77.85433 |
| 65 | 102.58706 | 100.00000 | 81.02823 |
| 75 | 104.70739 | 100.00000 | 86.40087 |
| 90 | 104.44723 | 100.00000 | 92.09381 |
| 120 | 101.98462 | 100.00000 | 97.57435 |

Over a grid 30–120 min in .1 min increments, maximum absolute B–A separation is 6.3439 percentage points at 40.0 min. This is conditional on arbitrary curve shapes and an equal absolute error criterion, not a universal optimal sample time. At 60 min both models predict the same net cAMP yet B has I=G=0.221457, A has neither. Ideal removal of the stimulatory term without changing inhibition would give B 77.8543% at 60 min versus A 100%; this is a mathematical intervention, not an assertion that a real pharmacological perturbation is selective. Direct branch activity and receptor engagement measurements, matched vehicle and receptor-specific controls, donor-level uncertainty, and measurements after the recovery point are needed. Net cAMP can remain observationally equivalent under more flexible models. No empirical fitting, biological validation, or new experiment. JavaScript calculations executed.
