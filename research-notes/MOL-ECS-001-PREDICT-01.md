# MOL-ECS-001-PREDICT-01 — Pulse/washout discriminating predictions
2026-12-01 · AI-assisted mathematical predictions; not experimental or peer reviewed.

Extends [MODEL-01](MOL-ECS-001-MODEL-01.md), [MODEL-08](MOL-ECS-001-MODEL-08.md) and [REVIEW-01](MOL-ECS-001-REVIEW-01.md). Compare continuous u=1 with ideal instantaneous washout at 2 h (u=0 thereafter). This is a hypothetical normalized input, not a drug dose or validated washout protocol. T and G parameters as MODEL-08, gain G recomputed to match T at 24 h under continuous stimulation. After washout at w=2, R(t)=1+(R(w)-1) exp(-k_rec*(t-w)); Y(t)=Y(w) exp(-k_y*(t-w)). Assume no residual receptor engagement, state transition or ligand-independent signal.

| Time h | T continuous R | G continuous R | T pulse R | G pulse R | T continuous Y | G continuous Y | T pulse Y | G pulse Y |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2 | 0.283847 | 0.712334 | 0.283847 | 0.712334 | -0.798236 | -0.478638 | -0.798236 | -0.478638 |
| 4 | 0.176733 | 0.569484 | 0.469461 | 0.786892 | -0.814884 | -0.652747 | -0.484154 | -0.290308 |
| 6 | 0.160712 | 0.498547 | 0.606967 | 0.842126 | -0.755057 | -0.700648 | -0.293655 | -0.176081 |
| 12 | 0.157904 | 0.437140 | 0.840205 | 0.935813 | -0.660015 | -0.671509 | -0.065523 | -0.039289 |
| 24 | 0.157895 | 0.428700 | 0.973586 | 0.989390 | -0.632995 | -0.632995 | -0.003262 | -0.001956 |

## Falsifiable conditional predictions
1. At matched engagement, pure gain changes preserve R trajectory across states; pure trafficking changes do not. Reproducible state-specific R differences beyond a prospectively justified margin contradict pure gain under shared recovery and baseline assumptions.
2. After verified complete washout, receptor deficits 1-R decay exponentially at common recovery rate; signed Y decays at common response decay rate. Different normalized decay slopes across states contradict the shared-rate restriction, not necessarily the broader CB2 hypothesis.
3. In the ideal CNR2-deficient control, receptor-mediated Y is zero; persistent treatment responses indicate off-target activity or model inadequacy, provided genetic and assay controls are adequate.
4. Prespecify treatment-by-genotype-by-state-by-time interaction for receptor-dependent outcomes, compare continuous and pulse arms at matched time since inflammatory stimulus, retain independent biological units and assess viability and actual engagement. Estimate margins from assay reliability and biological relevance before examining outcomes. No sample size or effect magnitude justified from these synthetic values.

The pulse and continuous curves are identical before washout. The recovery equations follow directly from the original ODE with u=0. Calculated in JavaScript; no actual assay, experimental data, or independent numerical verification of pulse extension. A hypothetical Y is not absolute TNF or a specific validated readout. Do not equate washout with immediate loss of engagement in real cells.

Deutsch: Vier bedingte, widerlegbare Modellvorhersagen; Vergleich kontinuierlicher und idealisiert zeitlich begrenzter Stimulation. Keine experimentelle Bestätigung.
