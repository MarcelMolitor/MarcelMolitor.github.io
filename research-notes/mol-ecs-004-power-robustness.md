# MOL-ECS-004 — Power robustness / Robustheit der Teststärke

2026-12-04. Synthetic statistical analysis, not biological evidence.

Exact marginal one-sided noncentral-t power under normal independent paired differences, alpha .025, target .90 (joint power at least .80 by union bound): standardized margins .1, .2, .3, .5 require 1053, 265, 119, 44 complete independent units respectively.

Executed local simulation: independent contrasts, margin .3 above threshold, unit variance, 20,000 replicates per cell, nine cells, 180,000 total. Both one-sided t tests must pass. Shifted centered exponential and its reflection provide illustrative skewness stress tests, not fitted loss distributions.

|n|Normal|Right skew|Left skew|
|---:|---:|---:|---:|
|119|.81050|.89890|.74235|
|130|.85295|.92785|.78825|
|150|.91030|.96280|.85085|

Monte Carlo standard error at most .00354 per cell. These estimates are specific to the tested distributions and independent contrasts. Type-I error under skewness has not been evaluated; higher apparent power may reflect miscalibration. No general recruitment recommendation follows. Training uncertainty, actual error distributions and minimum worthwhile improvement remain unresolved.

Deutsch: Die exakte marginale Teststärke ergibt unter Normalverteilung leicht höhere Stichprobengrößen. Die simulierten schiefen Verteilungen zeigen eine deutliche Abhängigkeit der gemeinsamen Teststärke von der Fehlerverteilung. Bei 150 unabhängigen Einheiten erreichen alle drei getesteten Szenarien 80 Prozent; dies ist keine allgemeine Stichprobenempfehlung. Fehler erster Art unter Schiefe müssen separat geprüft werden. Keine biologischen Daten ausgewertet.

## Reproduction
```python
from scipy.stats import nct,t
import numpy as np
for d in [.1,.2,.3,.5]:
    n=3
    while nct.sf(t.ppf(.975,n-1),n-1,d*np.sqrt(n))<.9:
        n+=1
    print(d,n,nct.sf(t.ppf(.975,n-1),n-1,d*np.sqrt(n)))
rng=np.random.default_rng(20261204)
for n in [119,130,150]:
    for dist in ['normal','right','left']:
        hits=0
        for _ in range(20):
            x=rng.normal(size=(1000,n,2)) if dist=='normal' else (rng.exponential(size=(1000,n,2))-1)*(1 if dist=='right' else -1)
            x+=.3
            hits+=np.sum(np.all(x.mean(1)*np.sqrt(n)/x.std(1,ddof=1)>t.ppf(.975,n-1),axis=1))
        print(n,dist,hits/20000)
```

[Sample size plan](mol-ecs-004-sample-size-plan.md)
