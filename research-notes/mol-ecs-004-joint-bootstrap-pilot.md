# MOL-ECS-004 — Joint bootstrap pilot / Gemeinsame Bootstrap-Pilotstudie

2026-12-04. Synthetic data only. Three completed cells, 2000 replicates each, n=150, B=399, seed 20261204. Fourth cell interrupted by execution timeout; no result reported. One-sided t and centered studentized paired bootstrap tests at alpha .025 each; both contrasts must pass. X=−(Z²−1)/sqrt(2)+shift, where Z is bivariate standard normal with latent correlation rho. Correlation of transformed errors is rho². Boundary null shift (0,.6); alternative (.3,.3).

|rho|shift|t rejections / 2000|bootstrap rejections / 2000|
|---|---|---:|---:|
|0|(0,.6)|98|38|
|0|(.3,.3)|1679|1373|
|.7|(0,.6)|112|58|

These are pilot estimates, not definitive calibration. Monte Carlo SE near .025 is .00349. Joint power at rho=.7 is unknown. The bootstrap reduces observed false-positive rates but lowers observed joint power in the independent alternative. No final method selected. The error distribution is illustrative, not empirically fitted.

Deutsch: Drei vollständig berechnete Szenarien; das vierte wurde durch ein Zeitlimit unterbrochen. Die Fehlerrate des Bootstrap-Verfahrens liegt näher am Sollwert, allerdings sinkt die gemeinsame Teststärke im unabhängigen Alternativszenario. Keine biologischen Daten ausgewertet.

## Reproduction code
```python
import numpy as np
from scipy.stats import t
rng=np.random.default_rng(20261204); n=150; R=2000; B=399
for rho in [0,.7]:
 for shift in [(0,.6),(.3,.3)]:
  hits=np.zeros(2,int)
  for i in range(R):
   z=rng.multivariate_normal([0,0],[[1,rho],[rho,1]],size=n)
   x=-(z*z-1)/np.sqrt(2)+shift
   m=x.mean(0); obs=m*np.sqrt(n)/x.std(0,ddof=1)
   b=x[rng.integers(n,size=(B,n))]; stat=(b.mean(1)-m)*np.sqrt(n)/b.std(1,ddof=1)
   p=(1+(stat>=obs).sum(0))/(B+1)
   hits += [np.all(obs>t.ppf(.975,n-1)),np.all(p<=.025)]
  print(rho,shift,hits.tolist(),flush=True)
```

[Previous calibration report](mol-ecs-004-bootstrap-calibration.md)
