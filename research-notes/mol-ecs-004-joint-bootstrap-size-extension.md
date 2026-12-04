# MOL-ECS-004 — Sample size extension / Erweiterte Stichprobensimulation

2026-12-04. Synthetic statistical simulation only; no biological data. Seed 20261208, R=1000 per cell, B=399 bootstrap draws, 6000 total replicates and 2394000 bootstrap samples. Reflected centered chi-square paired differences with latent normal correlation .7 (transformed correlation .49), standardized shifts (0,.6) for boundary null and (.3,.3) for alternative. One-sided alpha .025 per contrast, both must pass.

| n | shift | t rejections /1000 | bootstrap rejections /1000 |
|---:|---|---:|---:|
|180|(0,.6)|51|27|
|180|(.3,.3)|905|825|
|200|(0,.6)|53|28|
|200|(.3,.3)|915|834|
|250|(0,.6)|46|33|
|250|(.3,.3)|976|942|

All three alternative cells exceed .80 observed bootstrap joint power. Null rates remain uncertain and observed rates exceed .025. Monte Carlo SE is about .005 near nominal and .012 near .83. Nonmonotonic estimates may reflect Monte Carlo variation. No final recruitment number or method choice; increase replicates, bootstrap draws, and distribution coverage before calibration claims. Training data additional. No empirical effect estimated.

Deutsch: Alle drei Alternativszenarien überschreiten beobachtet 80 Prozent gemeinsame Bootstrap-Teststärke. Die Fehlerraten bleiben unsicher und liegen beobachtet über 2,5 Prozent. Keine endgültige Stichprobenempfehlung oder Methodenwahl. Keine biologischen Daten. Annahmen wurden zur Illustration gewählt.

## Executed reproduction code
```python
import numpy as np
from scipy.stats import t
rng=np.random.default_rng(20261208)
for n in [180,200,250]:
 for shift in [(0,.6),(.3,.3)]:
  hits=np.zeros(2,int); R=1000; B=399
  for i in range(R):
   z=rng.multivariate_normal([0,0],[[1,.7],[.7,1]],size=n)
   x=-(z*z-1)/np.sqrt(2)+shift
   m=x.mean(0); obs=m*np.sqrt(n)/x.std(0,ddof=1)
   w=rng.multinomial(n,np.full(n,1/n),size=B)
   bm=w@x/n; var=(w@(x*x)-n*bm*bm)/(n-1)
   stat=(bm-m)*np.sqrt(n)/np.sqrt(var)
   p=(1+(stat>=obs).sum(0))/(B+1)
   hits += [np.all(obs>t.ppf(.975,n-1)),np.all(p<=.025)]
  print(n,shift,hits.tolist(),flush=True)
```

[Previous pilot completion](mol-ecs-004-joint-bootstrap-completion.md)
