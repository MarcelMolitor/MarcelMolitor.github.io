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

## 2026-12-11 extension — exact pointwise direction envelope (exploratory)

Research ID: MOL-FAAH-RS324420-ENVELOPE-20261211 (internal audit identifier).
Source independently rechecked: Sipe et al., 2002, Table 3, DOI 10.1073/pnas.082235799, PMID 12060782. Purified truncated recombinant rat FAAH, separate substrate assays, reported n=3 per kinetic summary; independent biological replicate unit is not established here. AI-assisted derivation and numerical verification.

Define R(s)=((kcat_T,ole/kcat_W,ole)*(s+Km_W,ole)/(s+Km_T,ole))/((kcat_T,AEA/kcat_W,AEA)*(s+Km_W,AEA)/(s+Km_T,AEA)), evaluated at equal numerical substrate concentration s in separate modeled assays (not competition or in-vivo flux). At zero use the right-hand limit. All parameters are positive in the illustrative box mean ± SD/sqrt(3).

R is increasing in kw,tt,bw,at and decreasing in tw,kt,aw,bt. Thus two opposing corners give exact pointwise minimum and maximum over the entire continuous box, not merely the 256 tested corners. For R-1 the sign equals that of the quadratic A*s²+B*s+C defined above, since the denominator is positive. At the minimizing corner its coefficients are (-0.00124054222208, -17.8535497627, -410.112290707); at the maximizing corner (+0.369873532152, +19.6245941166, +200.544177287). Hence for every finite s >= 0, R_min(s) < 1 < R_max(s). Both directions are compatible with this illustrative box at every concentration. No directionally robust concentration window exists under these assumptions.

| s (µM) | min R | nominal R | max R |
|---:|---:|---:|---:|
| 0 (limit) | 0.400307 | 0.806512 | 1.592142 |
| 10 | 0.547144 | 0.939093 | 1.600735 |
| 18.466102453 | 0.621518 | 1.000000 | 1.600312 |
| 100 | 0.848308 | 1.163781 | 1.586372 |
| 1000 | 0.978573 | 1.245345 | 1.573669 |

Reproducibility check (executed; 31,232 corner comparisons at 122 concentrations passed):
```js
const p=[[33.3,4.4],[10.3,.9],[38.7,8.6],[9.6,.6],[16.9,2.4],[5.8,1],[12.6,3.8],[4.3,.3]];
const signs=[1,-1,-1,1,-1,1,1,-1];
const v=sg=>p.map(([m,sd],i)=>m+sg*signs[i]*sd/Math.sqrt(3));
const R=([kw,tw,kt,tt,aw,bw,at,bt],s)=>tt*bw*(s+kw)*(s+at)/(tw*bt*(s+kt)*(s+aw));
let tests=0;
for(const s of [0,...Array.from({length:121},(_,i)=>10**(-6+i/10))]){
 const lo=R(v(-1),s),hi=R(v(1),s);
 if(!(lo<1&&hi>1))throw Error("sign");
 for(let k=0;k<256;k++){
  const z=p.map(([m,sd],i)=>m+((k>>i)&1?1:-1)*sd/Math.sqrt(3));
  const r=R(z,s);
  if(r<lo-1e-12||r>hi+1e-12)throw Error("bound");
  tests++;
 }
}
console.log(tests); // 31232
```
The analytic monotonicity and coefficient signs establish the continuum result; grid checks are implementation checks, not biological replication. The box is not a joint confidence region and cannot quantify probabilities or biological uncertainty. No human threshold, new empirical discovery, or literature novelty is asserted. Authors reported no significant catalytic differences. Next: joint kinetic fit covariance or independently measured paired kinetic parameters.

Deutsch: Die exakte punktweise Hüllkurve über den illustrativen kontinuierlichen Parameterraum umfasst bei jeder nichtnegativen Substratkonzentration beide Richtungen des relativen Substrateffekts. Der nominelle Schnittpunkt ist damit nicht nur hinsichtlich seiner Lage, sondern auch hinsichtlich der Richtung des Effekts nicht robust. Dies ist ein mathematischer Negativbefund, kein experimenteller Nachweis und keine physiologische Aussage.
