# MOL-ECS-004 — Alpha sensitivity / Signifikanzgrenzen

2026-12-04. Synthetic pilot, not biological evidence. n=200, R=1000 per shift, B=399, seed 20261210. Reflected centered chi-square paired differences, latent correlation .7, transformed correlation .49. Both contrasts must pass. Same bootstrap p-values reused across thresholds.

| Per-contrast alpha | Boundary null (0,.6) | Wilson 95% interval | Alternative (.3,.3) | Wilson 95% interval |
|---|---|---|---|---|
|.015|25/1000|.01699–.03665|810/1000|.78452–.83311|
|.020|30/1000|.02109–.04250|855/1000|.83182–.87547|
|.025|34/1000|.02443–.04714|876/1000|.85412–.89500|

The .015 threshold meets both desired point estimates (joint false positive rate <=.025 and power >=.80), but neither requirement is established by its Monte Carlo intervals. Selection on this pilot must be followed by independently seeded evaluation across distributions and unequal margins. No final method selected. The 399 bootstrap draws imply discrete p-values. No empirical effect estimated.

Deutsch: Die strengere Grenze von 1,5 Prozent erreicht beide Zielwerte als Punktschätzung, aber nicht mit ausreichender statistischer Sicherheit. Unabhängige weitere Simulationen erforderlich. Keine biologischen Daten, keine endgültige Methodenwahl. Die Verteilungen und Effektabstände sind illustrative Annahmen.

## Executed Python
```python
import numpy as np
from scipy.stats import binomtest
rng=np.random.default_rng(20261210); n=200; B=399; R=1000
for shift in [(0,.6),(.3,.3)]:
 h=np.zeros(3,int)
 for i in range(R):
  z=rng.standard_normal((n,2)); z[:,1]=.7*z[:,0]+np.sqrt(.51)*z[:,1]
  x=-(z*z-1)/np.sqrt(2)+shift
  m=x.mean(0); obs=m*np.sqrt(n)/x.std(0,ddof=1)
  b=x[rng.integers(n,size=(B,n))]; stat=(b.mean(1)-m)*np.sqrt(n)/b.std(1,ddof=1)
  p=(1+(stat>=obs).sum(0))/(B+1)
  h += [np.all(p<=a) for a in [.015,.02,.025]]
 print(shift,h.tolist(),[binomtest(int(k),R).proportion_ci(method='wilson') for k in h])
```

[Previous precision audit](mol-ecs-004-bootstrap-precision.md)
