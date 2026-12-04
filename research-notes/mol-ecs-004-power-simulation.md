# MOL-ECS-004 — Joint power simulation / Gemeinsame Teststärke

2026-12-04. Synthetic statistical simulation only; no biological observations. / Ausschließlich statistische Simulation, keine biologischen Messwerte.

100,000 replicates per cell, 16 cells, seed 20261204. Independent validation units, locked models, bivariate normal paired error differences centered at the prespecified threshold plus standardized margin d, unit variances, equal margins. Both one-sided t tests must exceed the 97.5th percentile with n−1 degrees of freedom. Exact normal sample mean and Wishart covariance sampling via Bartlett decomposition. Correlations refer to paired loss differences, not lipid concentrations.

|d|n|rho −0.5|rho 0|rho 0.5|rho 0.9|
|---:|---:|---:|---:|---:|---:|
|0.1|1051|0.79987|0.81006|0.83141|0.86616|
|0.2|263|0.79694|0.80721|0.82862|0.86480|
|0.3|117|0.79147|0.80292|0.82435|0.86145|
|0.5|43|0.78706|0.79809|0.82002|0.85873|

Monte Carlo standard errors range approximately 0.00108–0.00129. The normal-approximation sample sizes may fall slightly short of 80% joint power under finite-sample t testing. No final recruitment number is justified; evaluate exact marginal noncentral-t power, pilot variance, unequal margins and nonnormal distributions next.

Die Normalapproximation kann 80% gemeinsame Teststärke knapp unterschreiten. Korrelationen beziehen sich auf Fehlerdifferenzen, nicht Lipidkonzentrationen. Keine biologischen Daten, keine endgültige Rekrutierungsempfehlung. Als nächstes exakte marginale Teststärke, ungleiche Effektabstände und nichtnormale Verteilungen prüfen.

## Reproduction
```python
import numpy as np
from scipy.stats import t
for d,n in [(0.1,1051),(0.2,263),(0.3,117),(0.5,43)]:
    for rho in (-.5,0,.5,.9):
        rng=np.random.default_rng(20261204)
        R=100000
        means=rng.multivariate_normal([d,d],[[1,rho],[rho,1]],size=R)/np.sqrt(n)+np.array([d,d])*(1-1/np.sqrt(n))
        a=np.sqrt(rng.chisquare(n-1,R)); b=rng.normal(size=R); c=np.sqrt(rng.chisquare(n-2,R))
        sd1=a/np.sqrt(n-1)
        sd2=np.sqrt((rho*a+np.sqrt(1-rho*rho)*b)**2+(1-rho*rho)*c*c)/np.sqrt(n-1)
        crit=t.ppf(.975,n-1)
        p=((means[:,0]*np.sqrt(n)/sd1>crit)&(means[:,1]*np.sqrt(n)/sd2>crit)).mean()
        print(d,n,rho,p,np.sqrt(p*(1-p)/R))
```

[Sample size plan](mol-ecs-004-sample-size-plan.md)
