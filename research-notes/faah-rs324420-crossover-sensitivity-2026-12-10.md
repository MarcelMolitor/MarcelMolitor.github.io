# FAAH P129T kinetic crossover: corner sensitivity audit

2026-12-10 | Exploratory mathematical audit, not empirical inference.

Input: [archived kinetic parameters](faah-rs324420-substrate-kinetics-audit-2026-12-05.json), Sipe et al. 2002 [Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC123078/). Each of eight marginal means is perturbed by ± reported SD/sqrt(3), assuming n=3 for illustration. Enumerate all 256 corners; these are neither random samples nor a confidence region. Unknown joint fit covariance, dependence and effective sample size prevent probability interpretation.

Results: 72 corners have no positive root, 184 have one, none have two. 160 have a positive root <=100 micromolar. Positive roots range 0.318996093 to 910.300318923 micromolar. Nominal crossover 18.466102453 micromolar is not robust. Corner analysis does not bound all interior values. Authors report no significant catalytic differences. Truncated rat FAAH, separate assays, no human inference.

Reproduction (JavaScript, executed equivalent):

```js
const p=[[33.3,4.4],[10.3,0.9],[38.7,8.6],[9.6,0.6],[16.9,2.4],[5.8,1],[12.6,3.8],[4.3,0.3]];
const counts={},roots=[];
for(let mask=0;mask<256;mask++){
 const [kw,tw,kt,tt,aw,bw,at,bt]=p.map(([m,sd],i)=>m+((mask>>i)&1?1:-1)*sd/Math.sqrt(3));
 const a=tt/tw,b=bt/bw,A=a-b,B=a*(kw+at)-b*(aw+kt),C=a*kw*at-b*aw*kt,D=B*B-4*A*C;
 const rr=D<0?[]:[(-B+Math.sqrt(D))/(2*A),(-B-Math.sqrt(D))/(2*A)].filter(x=>x>0&&Number.isFinite(x));
 counts[rr.length]=(counts[rr.length]||0)+1;roots.push(...rr);
}
console.log(counts,Math.min(...roots),Math.max(...roots),roots.filter(x=>x<=100).length);
```

Deutsch: Der nominelle Schnittpunkt ist empfindlich gegenüber illustrativen Parameterabweichungen. Die Szenarioanteile sind keine Wahrscheinlichkeiten. Nächster Schritt: tatsächliche gemeinsame Fitunsicherheit oder neue unabhängige kinetische Messdaten beschaffen; bis dahin keine physiologische Schwelle behaupten.
