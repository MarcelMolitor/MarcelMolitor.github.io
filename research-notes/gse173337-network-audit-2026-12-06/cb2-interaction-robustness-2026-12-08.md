# GSE173337: robustness audit of archived CB2-labelled interaction estimates

MOLITOR Research | 2026-12-08 | Exploratory aggregate audit, not a new expression-matrix analysis.

Question: which of the 20 archived genotype-label × combined LPS/IFN-γ interaction estimates retain their direction and panel-adjusted q < 0.05 in both the full and balanced normalized-count OLS models?

Source: [archived interaction table](MOLITOR_GSE173337_NLRC5_ISG15_interactions.csv), pinned at e0280c777b8297bd286cc9c914c533198a19fe88; [original analysis](nlrc5-isg15-gse173337-analysis.md). The balanced subset is nested within the full analysis; agreement is sensitivity, not replication. This rule is retrospective.

Results: 20/20 same direction; 13/20 same direction and q < 0.05 in both models. Positive: Ctsd. Negative: Isg15, Ctsc, Cd63, Npc2, Gbp2, Gbp3, Gbp5, Stat1, Irf8, Tap1, B2m, H2-K1.

| Gene | Full interaction | Balanced interaction | Full q | Balanced q |
|---|---:|---:|---:|---:|
| Nlrc5 | -0.649 | -0.294 | 0.223 | 0.407 |
| Isg15 | -2.664 | -2.644 | 0.0000340 | 0.0000431 |
| Gpr18 | -1.261 | -0.852 | 0.0950 | 0.252 |
| Ctsd | 0.632 | 0.731 | 0.0403 | 0.00621 |
| Ctsb | -0.252 | -0.178 | 0.0689 | 0.0115 |
| Ctsc | -0.510 | -0.622 | 0.0282 | 0.0171 |
| Lamp1 | -0.164 | -0.085 | 0.295 | 0.339 |
| Cd63 | -1.178 | -0.923 | 0.00169 | 0.000158 |
| Hexb | -0.533 | -0.336 | 0.0510 | 0.140 |
| Npc2 | -0.593 | -0.528 | 0.00132 | 0.000295 |
| Ciita | -1.947 | -2.083 | 0.0510 | 0.0199 |
| Gbp2 | -3.413 | -3.459 | 0.0000475 | 0.000429 |
| Gbp3 | -2.864 | -3.117 | 0.0101 | 0.0188 |
| Gbp5 | -3.450 | -2.862 | 0.00707 | 0.00215 |
| Stat1 | -1.272 | -1.080 | 0.00297 | 0.000204 |
| Irf1 | -0.607 | -0.378 | 0.127 | 0.269 |
| Irf8 | -0.983 | -1.121 | 0.000354 | 0.0000826 |
| Tap1 | -1.814 | -1.836 | 0.0000340 | 0.000158 |
| B2m | -0.905 | -0.657 | 0.00707 | 0.00234 |
| H2-K1 | -0.701 | -0.547 | 0.00707 | 0.0188 |

Isg15 retains a negative interaction, while Nlrc5 and Gpr18 do not meet the two-model rule. Ctsd is positive, while Cd63 and Npc2 are negative: a uniform lysosomal response is not supported. An interaction is a difference of stimulus responses, not a comparison of absolute stimulated expression.

Limitations: genotype and strain background are confounded; normalized-count OLS, small groups, shared samples and retrospective panel assessment; no causal CB2 attribution, no inference on lysosomal function, no independent replication. Combined LPS/IFN-γ cannot resolve individual stimuli. No DOI or peer review. Next: strain-matched validation with biological replicates and stimulus-separated contrasts.

[Machine-readable results](cb2-interaction-robustness-2026-12-08.json).
