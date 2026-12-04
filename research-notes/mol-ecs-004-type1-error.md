# MOL-ECS-004 — Type-I error stress test / Fehler erster Art

2026-12-04. Executed synthetic simulation; no biological data. Single-contrast boundary null, mean error difference minus minimum improvement = 0. Unit variance, independent validation units, one-sided t test, nominal alpha .025. 100,000 replicates per cell, 900,000 total. Seed 20261205 is an arbitrary RNG identifier, not the execution date.

| n | Normal | Right skew | Left skew |
|---:|---:|---:|---:|
|119|.02445|.01322|.04369|
|150|.02586|.01478|.04263|
|300|.02622|.01607|.03471|

Monte Carlo standard errors are sqrt(p*(1-p)/100000), at most .00065. The reflected centered exponential distribution inflates marginal type-I error under these scenarios. The right-skewed case is conservative. These are illustrative distributions, not fitted biological error distributions. Joint error for the two-contrast intersection-union decision was not simulated; marginal miscalibration alone does not quantify joint error. Next assess a boundary null with the second contrast well above threshold, and compare studentized bootstrap calibration. No recruitment recommendation or biological conclusion.

Deutsch: Unter linksschiefen synthetischen Fehlerdifferenzen überschreitet der einseitige t-Test die nominale Fehlerrate von 2,5 Prozent. Die gemeinsame Fehlerrate beider Vergleiche wurde nicht simuliert. Keine biologischen Daten ausgewertet. Die Verteilungen wurden als illustrative Stresstests gewählt.

## Executed reproduction code
```python
import numpy as np
from scipy.stats import t
rng=np.random.default_rng(20261205)
for n in (119,150,300):
 for dist in ('normal','right','left'):
  hits=0; R=100000
  for _ in range(100):
   x=rng.normal(size=(1000,n)) if dist=='normal' else (rng.exponential(size=(1000,n))-1)*(1 if dist=='right' else -1)
   hits+=np.sum(x.mean(1)*np.sqrt(n)/x.std(1,ddof=1)>t.ppf(.975,n-1))
  print(n,dist,hits,hits/R,flush=True)
```

[Previous robustness plan](mol-ecs-004-power-robustness.md) · [Analysis plan](mol-ecs-004.html)
