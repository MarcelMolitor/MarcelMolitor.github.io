# MOL-ECS-004 — Joint bootstrap completion / Ergänzende Bootstrap-Simulation

2026-12-04. Synthetic statistical experiment only.

The missing alternative cell from the previous pilot was executed in a new run with seed 20261207. n=150, R=2000, B=399, latent normal correlation .7 (transformed error correlation .49), standardized shifts (.3,.3), reflected centered chi-square distribution, alpha .025 per contrast, both contrasts must pass. Multinomial bootstrap weights replace explicit indexed resampling; the resampling law is equivalent, but the random stream is different.

| Method | Rejections | Joint power estimate | Monte Carlo SE |
|---|---:|---:|---:|
| t test |1685/2000|0.8425|0.00815|
| Studentized bootstrap |1443/2000|0.7215|0.01002|

The bootstrap falls short of the .80 joint-power target in this illustrative scenario. No empirical distribution or threshold has been estimated. The result is a separate seeded run, not continuation of the interrupted random stream. No final sample size or method choice follows; test larger n and boundary-null calibration.

Deutsch: Das fehlende Szenario wurde mit neuem Zufallsseed und multinomialen Bootstrap-Gewichten berechnet. Die beobachtete gemeinsame Teststärke beträgt 84,25 bzw. 72,15 Prozent. Keine biologischen Daten; keine endgültige Methodenwahl. Weitere Stichprobengrößen und Fehlerraten prüfen.

## Executed code
```python
import numpy as np
from scipy.stats import t
rng=np.random.default_rng(20261207); n=150; R=2000; B=399
hits=np.zeros(2,int)
for i in range(R):
    z=rng.multivariate_normal([0,0],[[1,.7],[.7,1]],size=n)
    x=-(z*z-1)/np.sqrt(2)+.3
    m=x.mean(0); obs=m*np.sqrt(n)/x.std(0,ddof=1)
    w=rng.multinomial(n,np.full(n,1/n),size=B)
    bm=w@x/n
    var=(w@(x*x)-n*bm*bm)/(n-1)
    stat=(bm-m)*np.sqrt(n)/np.sqrt(var)
    p=(1+(stat>=obs).sum(0))/(B+1)
    hits += [np.all(obs>t.ppf(.975,n-1)),np.all(p<=.025)]
print(hits,hits/R)
```

[Previous pilot](mol-ecs-004-joint-bootstrap-pilot.md)
