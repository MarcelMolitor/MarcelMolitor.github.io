# MOL-ECS-004 — Bootstrap precision audit / Präzisionsprüfung

2026-12-04. Synthetic statistical simulation only. n=200, R=5000, B=399, seed 20261209. Reflected centered chi-square paired differences with latent correlation .7 and transformed correlation .49, boundary null shifts (0,.6). Both contrasts must pass at one-sided alpha .025. Results from executed Python code:

| Method | Rejections | Rate | Wilson 95% Monte Carlo interval |
|---|---:|---:|---:|
| t | 204/5000 | .0408 | .03565994–.04664512 |
| Studentized bootstrap | 118/5000 | .0236 | .01974389–.02818757 |

The bootstrap observed rejection rate is closer to nominal; its interval includes and exceeds .025, so control at .025 is not established. Intervals describe Monte Carlo uncertainty only. One illustrative boundary-null distribution, no alternative power evaluation in this run. No biological data or final method choice.

Deutsch: Die beobachtete Bootstrap-Fehlerrate liegt näher am Sollwert. Das Wilson-Intervall überschreitet jedoch auch 2,5 Prozent. Eine garantierte Fehlerkontrolle ist nicht belegt. Keine biologischen Daten und keine endgültige Methodenwahl. Die Annahmen wurden illustrativ gewählt.

## Executed code
```python
import numpy as np
from scipy.stats import t, binomtest
rng=np.random.default_rng(20261209)
n=200; R=5000; B=399
hits=np.zeros(2,int); crit=t.ppf(.975,n-1)
for i in range(R):
 z=rng.standard_normal((n,2)); z[:,1]=.7*z[:,0]+np.sqrt(.51)*z[:,1]
 x=-(z*z-1)/np.sqrt(2)+[0,.6]
 m=x.mean(0); obs=m*np.sqrt(n)/x.std(0,ddof=1)
 w=rng.multinomial(n,np.full(n,1/n),size=B)
 bm=w@x/n; var=(w@(x*x)-n*bm*bm)/(n-1)
 stat=(bm-m)*np.sqrt(n)/np.sqrt(var)
 p=(1+(stat>=obs).sum(0))/(B+1)
 hits += [np.all(obs>crit),np.all(p<=.025)]
for h in hits:
 print(int(h),h/R,binomtest(int(h),R).proportion_ci(method='wilson'))
```

[Previous sample size extension](mol-ecs-004-joint-bootstrap-size-extension.md)
