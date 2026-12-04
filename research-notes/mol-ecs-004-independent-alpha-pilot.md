# MOL-ECS-004 — Independent alpha pilot / Unabhängige Simulationsprüfung

2026-12-04. Synthetic data only. n=200, B=399, R=200 per cell, seed 20261211. Nine cells, 1800 replicates, 718200 bootstrap draws. Per-contrast alpha .015; both tests must pass. Latent Gaussian correlation .7; transformed correlation .49 for squared-normal distributions. Shifts are standardized margins over the minimum improvement, not biomarker effects. 

| Distribution | Shift | Joint rejections | Rate | Wilson 95% interval |
|---|---|---:|---:|---|
|Normal|0,.6|2/200|.010|.0027–.0357|
|Normal|.2,.4|148/200|.740|.6751–.7959|
|Normal|.3,.3|198/200|.990|.9643–.9973|
|Left skew|0,.6|6/200|.030|.0138–.0639|
|Left skew|.2,.4|103/200|.515|.4461–.5833|
|Left skew|.3,.3|160/200|.800|.7391–.8495|
|Right skew|0,.6|1/200|.005|.0009–.0278|
|Right skew|.2,.4|166/200|.830|.7718–.8757|
|Right skew|.3,.3|200/200|1.000|.9812–1.000|

The fixed .015 threshold does not achieve the target joint power of .80 in all illustrative alternatives. Under left skew, the boundary-null estimate is .030 with substantial Monte Carlo uncertainty. No general error-control claim, sample-size recommendation or biological inference. A planned larger run could not be launched in streaming mode; this completed pilot uses 200 replicates per cell instead. Independent random seed does not mean independent biological replication.

Deutsch: Bei ungleichen Effektabständen und Linksschiefe sinkt die gemeinsame Teststärke auf 51,5 Prozent. Die Fehlerrate ist unpräzise geschätzt; keine endgültige Methodenwahl. Die kleinere Wiederholungszahl wurde aus technischen Gründen gewählt. Keine biologischen Daten. 

## Executed reproduction code
```python
import numpy as np
from scipy.stats import binomtest
rng=np.random.default_rng(20261211); n=200; B=399; R=200
for dist in ['normal','left','right']:
 for shift in [(0,.6),(.2,.4),(.3,.3)]:
  h=0
  for i in range(R):
   z=rng.standard_normal((n,2)); z[:,1]=.7*z[:,0]+np.sqrt(.51)*z[:,1]
   x=(z if dist=='normal' else (z*z-1)/np.sqrt(2)*(-1 if dist=='left' else 1))+shift
   m=x.mean(0); obs=m*np.sqrt(n)/x.std(0,ddof=1)
   b=x[rng.integers(n,size=(B,n))]
   stat=(b.mean(1)-m)*np.sqrt(n)/b.std(1,ddof=1)
   p=(1+(stat>=obs).sum(0))/(B+1)
   h+=int(np.all(p<=.015))
  ci=binomtest(h,R).proportion_ci(method='wilson')
  print(dist,shift,h,h/R,round(ci.low,4),round(ci.high,4))
```

[Previous alpha sensitivity](mol-ecs-004-alpha-sensitivity.md)
