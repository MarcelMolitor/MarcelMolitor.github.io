# MOL-ECS-004 — Weakest-margin planning / Planung nach schwächstem Effektabstand

2026-12-04. Computed theoretical sample sizes, no biological data. For locked models and independent normally distributed paired loss differences, define d=(E[D]-delta)/SD(D). Require each one-sided t test at alpha .015 to have marginal power >=.90; the union bound gives joint power >=.80 regardless of dependence. Take the larger required n across contrasts. The threshold is illustrative, not a validated bootstrap calibration.

| d | complete validation units |
|---:|---:|
|.10|1194|
|.15|532|
|.20|301|
|.25|193|
|.30|135|
|.40|77|

The weaker standardized margin governs this conservative design. These are normal-theory t-test calculations, not bootstrap sample sizes and not evidence of actual biomarker effects. Training samples additional. Skewness, censoring, recruitment feasibility, minimum worthwhile improvement and real paired-loss variance remain unresolved.

Deutsch: Der kleinere standardisierte Abstand zur Mindestverbesserung bestimmt bei dieser konservativen Planung die Stichprobe. Die Zahlen wurden mit der nichtzentralen t-Verteilung berechnet. Sie gelten nicht unmittelbar für das Bootstrap-Verfahren oder schiefe Fehlerverteilungen. Keine biologischen Daten ausgewertet; keine endgültige Rekrutierungsempfehlung.

## Executed Python / Ausgeführter Code
```python
from scipy.stats import nct,t
from math import sqrt
for d in [.1,.15,.2,.25,.3,.4]:
 n=3
 while nct.sf(t.ppf(.985,n-1),n-1,d*sqrt(n))<.9:n+=1
 print(d,n)
```

[Previous pilot](mol-ecs-004-independent-alpha-pilot.md)
