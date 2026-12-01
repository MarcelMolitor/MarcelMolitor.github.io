# MOL-ECS-001-MODEL-23 — Labelled cohort and surface reserve observation model
2026-12-01 · AI-assisted synthetic construction, not fitted or peer reviewed.

Motivated by [VALID-02](MOL-ECS-001-VALID-02.md), which records approximate published text anchors and distinguishes initially surface-labelled cohort from net surface abundance. Define L_s,L_i labelled surface/internal and U_s,U_i unlabelled surface/internal. For each cohort X=L,U: X_s'=-a_X X_s+b_X X_i; X_i'=a_X X_s-b_X X_i. Nonnegative rates conserve each cohort total T_X; constant-rate solution X_s(t)=T_X*b_X/(a_X+b_X)+(X_s(0)-T_X*b_X/(a_X+b_X))*exp(-(a_X+b_X)t). Piecewise constant rates use the endpoint as next initial condition. Observation A=L_s/L_s(0); B=(L_s+U_s)/(L_s(0)+U_s(0)). Assumes complete initial surface label, no label loss, equal detection efficiency and no synthesis/degradation.

## Constructive example
Initial L_s=1,L_i=0,U_s=0,U_i=1.5 (60% internal total, normalized to baseline surface abundance). Vehicle: a=.18,b=.10/h for both cohorts. Agonist: L rates a=3.5,b=1.5/h; U reserve held intracellular until 1 h (both rates zero), then a=.4,b=.7/h. Rates hand-chosen, not fitted. Cohort-specific rates stand in for distinct trafficking pools, not an effect of labeling itself. The hard delay and zero pre-delay reserve delivery are idealizations; vehicle initial distribution not exactly stationary.

| Time h | Agonist A | Agonist U_s | Agonist B | Vehicle A | Vehicle B |
|---:|---:|---:|---:|---:|---:|
| 0 | 1.000000 | 0.000000 | 1.000000 | 1.000000 | 1.000000 |
| 0.5 | 0.357459 | 0.000000 | 0.357459 | 0.916016 | 0.986003 |
| 1 | 0.304717 | 0.000000 | 0.304717 | 0.843004 | 0.973834 |
| 2 | 0.300032 | 0.636805 | 0.936837 | 0.724349 | 0.954058 |
| 4 | 0.300000 | 0.919339 | 1.219339 | 0.566894 | 0.927816 |
| 6 | 0.300000 | 0.950644 | 1.250644 | 0.476955 | 0.912826 |

Computed by exact piecewise solution in JavaScript. At .5 h agonist labelled fraction is 0.3575 (published approximate anchor .30); at 6 h vehicle labelled fraction 0.4770 (anchor .55). These are not exact matches and are not an optimized fit. Agonist net surface initially decreases then exceeds vehicle at 6 h while labelled fraction stays low. This demonstrates mathematical compatibility with qualitative observations, not proof of a particular mechanism. Alternative models with different reserve size, basal recycling, synthesis, degradation or continuous delay could yield similar curves. No replicate values or SEM used. No fitted kinetic rates, confidence intervals, experimental confirmation or central state-duration test. Next compare against actual numerical paired assay data and test mass conservation, nonnegativity and observation-map identifiability.

Deutsch: Vier Zustandsvariablen trennen ursprünglich markierte Rezeptoren von einer unmarkierten Reserve. Die synthetische Konstruktion zeigt, dass markierte Oberflächenrezeptoren niedrig bleiben können, obwohl sich die gesamte Oberflächenexpression erholt.
