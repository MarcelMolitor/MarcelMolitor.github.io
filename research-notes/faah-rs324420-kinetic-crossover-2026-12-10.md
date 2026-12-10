# FAAH rs324420 — nominal kinetic crossover / kinetischer Schnittpunkt

10 December 2026 | Exploratory calculation from archived aggregate parameters, not a new experiment or a claim of novelty.

Source: [Sipe et al. 2002, Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC123078/); numerical inputs from [archived extraction](faah-rs324420-substrate-kinetics-audit-2026-12-05.json). Purified recombinant truncated rat FAAH. Authors reported no statistically significant catalytic differences. Human cellular abundance evidence: [Chiang et al. 2004](https://pubmed.ncbi.nlm.nih.gov/15254019/).

At equal substrate concentration S (micromolar) in separate single-substrate assays and equal relative abundance, the nominal P129T/WT rate ratios are O(S)=(9.6/10.3)(33.3+S)/(38.7+S) for oleamide and A(S)=(4.3/5.8)(16.9+S)/(12.6+S) for AEA. Solving O(S)=A(S) gives a single positive root 18.466102 µM and a negative, nonphysical root. Both ratios are 0.843997 at the positive root. A common positive abundance multiplier cancels from the equality.

Reproduce in Python 3 (standard library):

```python
from math import sqrt
a,b=9.6/10.3,4.3/5.8
A=a-b
B=a*(33.3+12.6)-b*(16.9+38.7)
C=a*33.3*12.6-b*16.9*38.7
s=(-B+sqrt(B*B-4*A*C))/(2*A)
o=lambda x:a*(33.3+x)/(38.7+x)
f=lambda x:b*(16.9+x)/(12.6+x)
assert abs(o(s)-f(s))<1e-12
assert f(1)>o(1) and f(100)<o(100)
print(s,o(s))
```

The equivalent arithmetic and both assertions were executed in JavaScript; Python listing is a reproducibility translation, not independently executed. The nominal ordering reverses with concentration; this is not evidence that the actual enzymes exhibit a crossover. Unknown joint fit covariance, small sample, lack of equivalence testing, different substrates in separate assays, and species/truncation preclude biological or clinical inference. No confidence interval, mixed-substrate competition model or human tissue prediction is claimed.

Deutsch: Aus den archivierten Mittelwerten ergibt sich ein rechnerischer Schnittpunkt bei 18.47 µM (beide relativen Geschwindigkeiten 84.40%). Das ist eine Modellbeobachtung, kein nachgewiesener biologischer Umschlagpunkt. Nächster Schritt: gemeinsame Unsicherheit der kinetischen Parameter anhand realer Fitdaten prüfen; ohne diese keine belastbare Schnittpunktschätzung.
