# MOL-ECS-001-MODEL-28 — Conditional robust sampling design
2026-12-01 · AI-assisted synthetic optimal-design calculation; not peer reviewed.

Extends [MODEL-27](MOL-ECS-001-MODEL-27.md). For each endpoint Y=pJ+q(TH-J), assume known trafficking, T=2.5, known endpoint decay h, independent homoscedastic additive measurement error within each endpoint, both delivery conditions f=0 and f=1 measured at each chosen time. The two-column design matrix contains rows (J,TH-J). Information determinant proportional to det(X'X); relative D-efficiency for two coefficients is sqrt(det/design maximum). Endpoint gains need not be known for this linear design. Compare h=.5,1,2,4 per hour as hypothetical decay scenarios, including MODEL-27's nominal values. Enumerate all four distinct times from .05,.1,.25,.5,1,2,3,4,6 h (126 schedules), maximize worst relative efficiency over the four decay scenarios; also require at least one early point <=.25 h in a separate constrained search. Normalize each scenario by its unrestricted maximum, not by a common raw determinant. No baseline observation contributes information under fixed Y(0)=0. All calculations performed in JavaScript.

| Design | Times h | Relative efficiency h=.5 | h=1 | h=2 | h=4 | Worst |
|---|---|---:|---:|---:|---:|---:|
| Unrestricted maximin | 2, 3, 4, 6 | 1.00000 | 1.00000 | 1.00000 | 1.00000 | 1.00000 |
| Early-constrained maximin | 0.25, 3, 4, 6 | 0.89145 | 0.85188 | 0.83659 | 0.87046 | 0.83659 |
| Mixed reference | 0.1, 0.5, 2, 6 | 0.55114 | 0.54377 | 0.58080 | 0.64678 | 0.54377 |
| Mid reference | 0.5, 1, 2, 3 | 0.30594 | 0.41357 | 0.53258 | 0.62846 | 0.30594 |
| Late reference | 2, 3, 4, 6 | 1.00000 | 1.00000 | 1.00000 | 1.00000 | 1.00000 |

This criterion estimates effective compartment coefficients, not discrimination of measured cAMP versus ERK biology. The unconstrained design may favor late points because additive constant variance and known kinetics make large accumulated signals informative. Early points remain necessary for testing onset and the assumed kinetics; the early-constrained result quantifies that tradeoff. Unknown decay, uncertain trafficking, correlated errors, differing assay timescales, biological variability and practical cost are omitted. No universal optimal laboratory schedule, sample size or biological validation. Next prioritize actual pathway time-series acquisition and executable reproduction.
