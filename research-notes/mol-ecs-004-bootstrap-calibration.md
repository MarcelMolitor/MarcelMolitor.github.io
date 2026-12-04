# MOL-ECS-004 — Bootstrap calibration / Bootstrap-Kalibrierung

2026-12-04. Executed synthetic statistical experiment; no biological data. 

150 independent units, 3000 replicates per cell, 399 bootstrap draws per replicate, seed 20261206. One-sided marginal tests, nominal alpha .025. Standard normal or centered exponential (right skew) or its reflection (left skew), shifted by 0 (boundary null) or .3 (alternative). Studentized centered nonparametric bootstrap, plus-one p-value. 

| Distribution | Shift | t-test rejections / 3000 | Bootstrap rejections / 3000 |
|---|---:|---:|---:|
| Normal | 0 | 66 | 65 |
| Normal | .3 | 2872 | 2868 |
| Right | 0 | 36 | 68 |
| Right | .3 | 2956 | 2969 |
| Left | 0 | 135 | 82 |
| Left | .3 | 2775 | 2627 |

The bootstrap brings observed null rejection rates closer to nominal in the skewed scenarios, at the cost of lower observed power under left skew. Monte Carlo standard error near nominal is approximately .00285 (0.285 percentage points); 399 bootstrap draws introduce additional discreteness. This does not establish exact calibration, superiority across distributions, or joint two-contrast power. No final method selected. 

Deutsch: Das studentisierte Bootstrap-Verfahren nähert die beobachtete Fehlerrate in den beiden schiefen Szenarien dem Sollwert an. Bei Linksschiefe sinkt zugleich die beobachtete marginale Teststärke von 92,50 auf 87,57 Prozent. Die Stichprobenzahl, Verteilungen und Effektabstände sind illustrative Annahmen. Gemeinsame Fehlerrate und Teststärke bleiben offen; keine biologische Validierung.

## Executed Python
```python
import numpy as np
from scipy.stats import t
rng=np.random.default_rng(20261206)
R,B,n=3000,399,150
for dist in ['normal','right','left']:
 for shift in [0,.3]:
  hits=np.zeros(2,int)
  for i in range(R):
   x=rng.normal(size=n) if dist=='normal' else (rng.exponential(size=n)-1)*(1 if dist=='right' else -1)
   x+=shift
   m=x.mean(); s=x.std(ddof=1); obs=m*np.sqrt(n)/s
   b=x[rng.integers(n,size=(B,n))]
   stat=(b.mean(1)-m)*np.sqrt(n)/b.std(1,ddof=1)
   p=(1+np.sum(stat>=obs))/(B+1)
   hits += [obs>t.ppf(.975,n-1),p<=.025]
  print(dist,shift,*hits)
```

[Previous type-I error experiment](mol-ecs-004-type1-error.md) · [Analysis plan](mol-ecs-004.html)
