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

## 2026-12-11 extension 2 — active-enzyme abundance bound (exploratory)

ID: MOL-FAAH-RS324420-ABUNDANCE-20261211 (internal audit). AI-assisted mathematical analysis. Same source, design and illustrative parameter box as above (Sipe 2002, Table 3; DOI 10.1073/pnas.082235799; PMID 12060782).

For a single substrate under Michaelis–Menten assumptions, define q(s)=kcat_T/kcat_W*(s+Km_W)/(s+Km_T) and r=E_T/E_W, the ratio of catalytically competent enzyme concentrations. At equal substrate concentration s>0 the total velocity ratio is r*q(s); s=0 denotes its right-hand limit. The exact supremum of q over every s>=0 and the continuous box is U=(kcat_T,hi/kcat_W,lo)*max(1,Km_W,hi/Km_T,lo). This follows from monotonicity in the four kinetic parameters and monotonicity of (s+a)/(s+b) in s. Therefore r<1/U is sufficient for strictly lower modeled activity everywhere.

| Substrate | U | Critical r=1/U | Sufficient active enzyme loss (strictly above) | Upper velocity ratio at r=0.5 | Upper velocity ratio at r=0.8 |
|---|---:|---:|---:|---:|---:|
| Oleamide | 1.080450 | 0.925540 | 7.44595% | 0.540225 | 0.864360 |
| Anandamide | 1.505052 | 0.664429 | 33.55710% | 0.752526 | 1.204041 |

Thus a hypothetical 50% active-enzyme reduction is sufficient for both modeled substrates across this box; 20% is sufficient for oleamide, not for anandamide. These are scenario inputs, not inferred genotype-specific enzyme quantities. A common enzyme abundance multiplier cancels from the previous relative substrate-effect ratio R; it cannot restore a directionally robust crossover. For mixed enzyme populations, under additive independent kinetics and a variant fraction f, the rate ratio is r*((1-f)+f*q). The bound becomes r*(1-f+f*U). No heterozygote inference without active variant fraction and evidence for additivity.

Reproduction (JavaScript executed, 3,904 comparisons passed):
```js
const p=[[[33.3,4.4],[10.3,.9],[38.7,8.6],[9.6,.6]],[[16.9,2.4],[5.8,1],[12.6,3.8],[4.3,.3]]];
let n=0;
for(const a of p){
 const h=a.map(([m,d])=>m+d/Math.sqrt(3)),l=a.map(([m,d])=>m-d/Math.sqrt(3));
 const U=h[3]/l[1]*Math.max(1,h[0]/l[2]);
 console.log(U,1/U,1-1/U,.5*U,.8*U);
 for(const s of [0,...Array.from({length:121},(_,i)=>10**(-6+i/10))])
 for(let mask=0;mask<16;mask++){
  const [kw,tw,kt,tt]=a.map(([m,d],i)=>m+((mask>>i)&1?1:-1)*d/Math.sqrt(3));
  const q=tt/tw*(s+kw)/(s+kt);
  if(q>U+1e-12||.5*q>=1)throw Error("fail");
  n++;
 }
}
console.log(n); // 3904
```

Human context (not a model calibration): https://pmc.ncbi.nlm.nih.gov/articles/PMC4527995/ reports approximately 20% and 50% lower CURB/PET binding for A/C and A/A relative to C/C in a small human cohort (24 genotyped participants, only one A/A). Tracer binding is not an independently measured active enzyme concentration ratio; affinity effects cannot be ruled out. Do not substitute PET percentages as genotype-specific r or infer physiological substrate concentrations, lipid levels or clinical consequences. Rat truncated enzyme and human PET are distinct experiments. The illustrative box is not a joint confidence region. No novelty claim or human validation.

Deutsch: Im mathematischen Modell ist eine Reduktion der aktiven Enzymkonzentration um mehr als 7,446% (Oleamid) beziehungsweise 33,557% (Anandamid) ausreichend, um trotz der angenommenen Parameterabweichungen eine geringere Abbaurate bei jeder positiven Substratkonzentration sicherzustellen. Das sind keine biologischen Schwellenwerte oder Aussagen zu einzelnen Genotypen. Die PET-Bindung darf nicht direkt mit der aktiven Enzymmenge gleichgesetzt werden. Nächster Schritt: gemeinsame Messung der aktiven Enzymkonzentration und Substratkinetik in demselben humanen Modellsystem.

## 2026-12-11 extension 3 — steady-state compensation bound (exploratory)

ID: MOL-FAAH-RS324420-COMPENSATION-20261211 (internal audit). AI-assisted analytic derivation and simulation; no experimental samples or biological replication. Kinetic inputs: Sipe 2002 Table 3 (DOI 10.1073/pnas.082235799; PMID 12060782), purified truncated recombinant rat FAAH. Motivation for aggregate alternative clearance: review https://pmc.ncbi.nlm.nih.gov/articles/PMC5447297/ and https://pmc.ncbi.nlm.nih.gov/articles/PMC6267779/ describe AEA metabolism including oxidative pathways. No tissue-specific flux fractions are estimated from those sources.

Let s0>0 be baseline AEA concentration at steady state, P0 its production, f in (0,1) the FAAH share of baseline clearance, p=P/P0 the changed production ratio, r the active variant enzyme abundance ratio, and a>0 an aggregate alternative first-order clearance coefficient ratio. Let x=s/s0 and q0=kcat_T/kcat_W*(s0+Km_W)/(s0+Km_T). The normalized new clearance is
H(x)=f*r*q0*x*(Km_T+s0)/(Km_T+s0*x)+(1-f)*a*x.
The steady state H(x)=p is unique for p>0 since H is strictly increasing from zero to infinity. This models one homogeneous compartment with fixed production, no feedback, separate clearance pathways, no competing substrates or receptor dynamics.

Exact direction criterion: x>1 iff p>H(1)=(1-f)*a+f*r*q0. With the previous illustrative global q bounds L=0.647101812673 and U=1.505051600827, p>(1-f)*a+f*r*U guarantees increase, while p<(1-f)*a+f*r*L guarantees decrease. Between these sufficient bounds the direction is not certified by the global bounds; tighter concentration-specific bounds may resolve it. For unchanged production, a<(1-f*r*U)/(1-f) guarantees an increase. Equality is not claimed to guarantee strict increase.

Examples at r=0.5, p=1; all fractions are hypothetical:
| baseline FAAH fraction f | alternative clearance ratio upper threshold a | tolerated increase in alternative clearance |
|---:|---:|---:|
| 0.25 | 1.082491 | <8.249% |
| 0.50 | 1.247474 | <24.747% |
| 0.75 | 1.742423 | <74.242% |
| 0.90 | 3.227268 | <222.727% |

At f=0.5, r=0.8, a=1, the sufficient production interval boundaries are 0.758841 and 1.102021; p=1 is not certified. These are mathematical scenarios, not genotype-specific predictions. They distinguish a shift in catalytic activity from a shift in steady-state concentration and show why unchanged production/clearance cannot be taken for granted.

Executed numerical check: 5,760 scenario/corner combinations with bisection; zero violations of sufficient direction criteria or residual tolerance 1e-10.
```js
const U=1.5050516008268893,L=.6471018126729782;
const A=[[16.9,2.4],[5.8,1],[12.6,3.8],[4.3,.3]];
let count=0;
for(const f of [.25,.5,.75,.9])for(const r of [.5,.8])
for(const a of [.5,1,1.5])for(const p of [.7,1,1.3])
for(const s of [.01,1,10,100,1000])for(let m=0;m<16;m++){
 let [kw,tw,kt,tt]=A.map(([v,d],i)=>v+((m>>i)&1?1:-1)*d/Math.sqrt(3));
 let q=tt/tw*(s+kw)/(s+kt);
 let H=x=>f*r*q*x*(kt+s)/(kt+s*x)+(1-f)*a*x;
 let lo=0,hi=1;
 while(H(hi)<p)hi*=2;
 for(let i=0;i<60;i++){let mid=(lo+hi)/2;if(H(mid)<p)lo=mid;else hi=mid}
 let x=(lo+hi)/2;
 if(p>(1-f)*a+f*r*U&&!(x>1))throw Error("upper");
 if(p<(1-f)*a+f*r*L&&!(x<1))throw Error("lower");
 if(Math.abs(H(x)-p)>1e-10)throw Error("residual");
 count++;
}
console.log(count); // 5760
```

Deutsch: Eine niedrigere FAAH-Aktivität allein garantiert keine höhere stationäre Anandamidkonzentration, wenn Produktion oder alternative Abbauwege verändert sind. Das Modell liefert eine hinreichende mathematische Bedingung, unter der der Konzentrationsanstieg trotz illustrativer kinetischer Unsicherheit bestehen bleibt. Die Beispielwerte sind keine experimentell gemessenen Fluxanteile oder physiologischen Schwellen. Nächster Schritt: gepaarte Messungen von AEA-Produktion, Hydrolyse und oxidativem Abbau im gleichen biologischen System; erst danach quantitative Rezeptormodelle kalibrieren. Keine Aussage zu CB1-Aktivierung oder klinischer Wirkung ohne zusätzliche Daten.

## 2026-12-11 extension 4 — flux-concentration decoupling (exploratory)

ID MOL-FAAH-RS324420-FLUX-20261211. AI-assisted model derivation and executed numerical tests. Same kinetic source as above (Sipe 2002 Table 3, DOI 10.1073/pnas.082235799, PMID 12060782); no new biological samples. Literature prior art: Weber et al. 2004, PMID 14729864, DOI 10.1194/jlr.M300475-JLR200, reported higher tissue AEA and prostamides after exogenous AEA in FAAH-null mice (n=3 per group, 30 min). The general shunting concept is therefore not novel. Human family-based lipidomics (https://pmc.ncbi.nlm.nih.gov/articles/PMC8101358/) reports rs324420 associations with four NAE species, but these are plasma abundance measurements, not paired clearance fluxes or direct prostamide measurements.

Let p=1 in the previous one-compartment model, f in (0,1), 0<=r<1/U, U=1.505051600827, L=0.647101812673, x the normalized AEA concentration, j=a*x the aggregate alternative clearance flux ratio. If x<=1, hydrolysis is no larger than its rate at baseline concentration, so mass balance gives j >= (1-f*r*U)/(1-f)>1. Hence unchanged or lower AEA concentration can coexist with a higher alternative clearance flux. For a>(1-f*r*L)/(1-f), x<1 is guaranteed regardless of the kinetic parameters in the illustrative box, and j is correspondingly increased. At x=1, the exact compensating a=(1-f*r*q0)/(1-f) also meets the same lower bound.

Example at r=.5: for f=.5, a>1.676449 guarantees decreased AEA and alternative clearance flux at least 1.247474-fold; this is a sufficient condition, not an estimate or fitted parameter. For f=.25/.75/.9 the a thresholds are 1.225483/3.029347/7.088042 and the corresponding conservative flux lower bounds 1.082491/1.742423/3.227268. With more than one alternative pathway these are aggregate fluxes only; no individual COX-2 product concentration or flux can be inferred unless pathway fractions and product clearance are additionally constrained.

Executed test (7,680 equilibrium scenarios, 3,269 with x<=1; 1,280 exact clamp scenarios; zero assertion failures):
```js
const L=.6471018126729782,U=1.5050516008268893,A=[[16.9,2.4],[5.8,1],[12.6,3.8],[4.3,.3]];
let n=0,nDown=0,nClamp=0;
for(let f of [.25,.5,.75,.9])for(let r of [.2,.4,.5,.66])
for(let s of [.01,1,10,100,1000])for(let m=0;m<16;m++){
 let [kw,tw,kt,tt]=A.map(([v,d],i)=>v+((m>>i)&1?1:-1)*d/Math.sqrt(3));
 let q=tt/tw*(s+kw)/(s+kt);
 let aClamp=(1-f*r*q)/(1-f),bound=(1-f*r*U)/(1-f);
 if(aClamp<bound-1e-12||aClamp<=1)throw Error("clamp");
 nClamp++;
 for(let a of [.5,1,1.5,2,4,8]){
  let H=x=>f*r*q*x*(kt+s)/(kt+s*x)+(1-f)*a*x;
  let lo=0,hi=1;
  while(H(hi)<1)hi*=2;
  for(let i=0;i<60;i++){let mid=(lo+hi)/2;if(H(mid)<1)lo=mid;else hi=mid}
  let x=(lo+hi)/2,J=a*x;
  if(x<=1){if(J<bound-1e-10||J<=1)throw Error("flux");nDown++}
  if(a>(1-f*r*L)/(1-f)&&x>=1)throw Error("direction");
  n++;
 }
}
console.log({n,nDown,nClamp});
```
A falsifiable candidate is a genotype-by-oxidative-clearance interaction in a human matched-cell system: measure AEA abundance and isotope-traced hydrolysis and oxidation fluxes under matched AEA synthesis, active FAAH protein, and defined COX-2 perturbation. Measure multiple products and account for their clearance; do not equate concentrations to flux. No empirical rs324420 interaction, universal novelty, or clinical conclusion established.

Deutsch: Bei unveränderter Produktion und hinreichend reduziertem aktivem FAAH kann eine unveränderte oder sogar geringere AEA-Konzentration mit erhöhtem alternativem Abbaufluss einhergehen. Die mathematischen Schranken sind überprüft, der allgemeine Shunting-Mechanismus ist bereits aus der Literatur bekannt. Die spezielle Genotyp-Interaktion bleibt eine Hypothese; keine Aussage über individuelle COX-2-Produkte, solange andere Abbauwege nicht getrennt gemessen wurden.

## 2026-12-11 extension 5 — matched-baseline recovery dynamics (exploratory)

ID MOL-FAAH-RS324420-RECOVERY-20261211. AI-assisted analytic derivation and numerical checks; no new experimental samples. Source: Sipe 2002 Table 3 (DOI 10.1073/pnas.082235799; PMID 12060782). Calcium-related motivation: Cadas et al. 1996, DOI 10.1523/JNEUROSCI.16-12-03934.1996, report calcium-sensitive NAPE precursor synthesis in cultured rat cortical neurons; this does not calibrate an AEA pulse or human genotype response.

Use the preceding normalized clearance model, fixed s0>0, f in (0,1), identical baseline production P0, and choose alternative clearance a=(1-f*r*q0)/(1-f)>0 to match baseline AEA concentration. Let time unit be s0/P0. Wild-type local relaxation slope dW=f*Kw/(Kw+s0)+1-f. Variant slope dT=f*r*q0*Kt/(Kt+s0)+(1-f)*a. For a small imposed AEA production perturbation, after production returns to baseline, local relaxation follows exp(-d*t) to first order. A calcium input is a hypothetical stimulus for production, not a measured calcium waveform or modeled feedback.

At matched baseline, dT-dW=f*s0*[1/(Kw+s0)-r*(tt/tw)*(Kw+s0)/(Kt+s0)^2]. Thus dT>dW iff r<(tw/tt)*((Kt+s0)/(Kw+s0))^2. The exact minimum of this threshold at fixed s0 over the illustrative kinetic parameter box is B(s0)=(tw_lo/tt_hi)*((Kt_lo+s0)/(Kw_hi+s0))^2. The global infimum is 0.3781160650; r below this guarantees faster local relaxation for every positive s0, under matched-baseline compensation. For r=0.5, the sufficient threshold is s0>4.514609184 micromolar (illustrative, not physiological). For r=.4/.6 the corresponding values are .715967077/9.544450543. Positivity of a follows from r<1/U for the tested r values. At the same steady-state concentration and production, lower active FAAH can therefore coexist with faster recovery if compensated by linear alternative clearance. For parameters outside the sufficient bound, slower recovery is also possible. Neither an actual genotype effect nor calcium response is inferred.

Executed checks: 2,688 combinations, 1,792 within guaranteed faster regime, 224 slower counterexamples overall. Zero failures of matched equilibrium, positive a, finite difference slope agreement or guaranteed direction.
```js
const A=[[16.9,2.4],[5.8,1],[12.6,3.8],[4.3,.3]];
let n=0,g=0,rev=0;
for(let f of [.25,.5,.75,.9])for(let r of [.2,.378,.4,.5,.6,.66])
for(let s of [.01,.1,1,5,10,100,1000])for(let m=0;m<16;m++){
 let [kw,tw,kt,tt]=A.map(([v,d],i)=>v+((m>>i)&1?1:-1)*d/Math.sqrt(3));
 let q=tt/tw*(s+kw)/(s+kt),a=(1-f*r*q)/(1-f);
 let dw=f*kw/(kw+s)+1-f,dt=f*r*q*kt/(kt+s)+(1-f)*a;
 let B=(5.8-1/Math.sqrt(3))/(4.3+.3/Math.sqrt(3))*((s+12.6-3.8/Math.sqrt(3))/(s+16.9+2.4/Math.sqrt(3)))**2;
 let H=x=>f*r*q*x*(kt+s)/(kt+s*x)+(1-f)*a*x;
 let d=(H(1+1e-5)-H(1-1e-5))/2e-5;
 if(Math.abs(d-dt)>1e-8||Math.abs(H(1)-1)>1e-12||a<=0)throw Error("numeric");
 if(r<B){if(dt<=dw)throw Error("bound");g++}
 if(dt<dw)rev++;
 n++;
}
console.log({n,g,rev});
```
Limitations: local linearization only; saturable FAAH and linear aggregate alternative clearance, no spatial structure, feedback, receptor kinetics or measured calcium coupling. These bounds are not confidence intervals or physiological thresholds. Literature search on calcium-dependent NAPE synthesis and AEA clearance does not establish novelty of this specific mathematical condition. Falsification: paired matched-baseline human cell experiments with quantified synthesis, active FAAH, alternative flux and small transient AEA recovery; compare relaxation rates, independent replicates, and alternative nonlinear clearance models.

Deutsch: Bei gleicher stationärer AEA-Konzentration und gleicher Produktion kann eine kompensierte Reduktion von aktivem FAAH mit schnellerer lokaler Erholung nach einem kleinen AEA-Impuls einhergehen. Die analytische Bedingung wurde rechnerisch geprüft; außerhalb des hinreichenden Bereichs sind Gegenbeispiele möglich. Die Verbindung zu Calciumpulsen ist eine prüfbare Hypothese, keine biologische Entdeckung oder Genotypvorhersage.

## 2026-12-11 extension 6 — saturable alternative clearance (exploratory)

ID MOL-FAAH-RS324420-SATURATION-20261211. AI-assisted analytic extension, not new experimental evidence. Source kinetics: Sipe 2002 Table 3, DOI 10.1073/pnas.082235799. Prior art: Benson et al. 2014, DOI 10.1038/psp.2013.72, modeled an additional AEA clearance process to explain human plasma AEA after FAAH inhibition; Table 1 lists literature Km values including CYP2D6 1–3, 12-LOX 6, COX-2 23.7, NAAA 40 µM. These are heterogeneous literature values, not matched human cell calibration. CYP2D6 primary evidence: https://pmc.ncbi.nlm.nih.gov/articles/PMC2704579/ reports product-specific apparent Km 1.3–2.8 µM. Prior literature establishes the general importance of alternative clearance; novelty of our particular matched-baseline criterion is unestablished.

Replace linear alternative clearance with Michaelis–Menten shape G_K(x)=x*(K+s0)/(K+s0*x), with identical alternative Km Ka in both modeled conditions and changed capacity a=(1-f*q)/(1-f); here q=r*kcatT/kcatW*(s0+Kw)/(s0+Kt) includes active enzyme abundance r. Hold production and baseline concentration fixed. Define e_i=Ki/(Ki+s0). At x=1, dW=f*eW+(1-f)*eA and dT=f*q*eT+(1-f)*a*eA. Thus
dT-dW=f*[q*eT+(1-q)*eA-eW].
For 0<=q<1, faster relaxation iff eA>(eW-q*eT)/(1-q). This criterion recovers extension 5 as Ka tends to infinity. If the alternative pathway saturates strongly enough that Ka<=Kt<Kw, both eT and eA are below eW and relaxation is strictly slower despite matched baseline. This holds throughout the continuous illustrative parameter box for any 0<Ka<=6 µM, since Kt ranges 10.406–14.794 and Kw 15.514–18.286 µM, and for r<1/U where U=1.505051600827. The conclusion is conditional on unchanged Km, positive f, equal production and matched compartment concentration. It is not a pathway-specific or human genotype prediction.

At r=0.5 and the following alternative Km scenarios, count corners (out of 16) with faster recovery:
| baseline s0 (µM) | Ka=1 | Ka=6 | Ka=23.7 | Ka=40 | Ka=1e8 (near linear) |
|---:|---:|---:|---:|---:|---:|
| 0.1 | 0 | 0 | 7 | 10 | 13 |
| 1 | 0 | 0 | 7 | 10 | 13 |
| 5 | 0 | 0 | 9 | 12 | 16 |
| 10 | 0 | 0 | 10 | 14 | 16 |
| 100 | 0 | 0 | 14 | 16 | 16 |

Corner counts are not probabilities or continuous-box certificates; the analytic slow-recovery result above is a continuum certificate. A reversal of timing between low- and high-Km alternative clearance is therefore a testable model prediction, but the literature values cannot identify the effective alternate Km in a given system. The 2014 clinical inhibitor response is not an rs324420 matched-baseline pulse experiment.

Executed validation: 4,800 scenario/corner combinations, zero failures of positive capacity, equilibrium, finite-difference slope agreement (1e-8), and slower-recovery criterion for Ka<=6.
```js
const A=[[16.9,2.4],[5.8,1],[12.6,3.8],[4.3,.3]];
let n=0;
for(let f of [.25,.5,.75,.9])for(let r of [.2,.5,.66])
for(let s of [.1,1,5,10,100])for(let k of [1,6,23.7,40,1e8])for(let m=0;m<16;m++){
 let [kw,tw,kt,tt]=A.map(([v,d],i)=>v+((m>>i)&1?1:-1)*d/Math.sqrt(3));
 let q=r*tt/tw*(s+kw)/(s+kt),a=(1-f*q)/(1-f);
 let eA=k/(k+s),eW=kw/(kw+s),eT=kt/(kt+s),D=f*(q*eT+(1-q)*eA-eW);
 let H=(x,K)=>x*(K+s)/(K+s*x);
 let W=x=>f*H(x,kw)+(1-f)*H(x,k),T=x=>f*q*H(x,kt)+(1-f)*a*H(x,k);
 let h=1e-5,d=(T(1+h)-T(1-h)-W(1+h)+W(1-h))/(2*h);
 if(Math.abs(d-D)>1e-8||Math.abs(T(1)-1)>1e-12||a<=0||(k<=6&&!(D<0)))throw Error("failure");
 n++;
}
console.log(n); // 4800
```
Deutsch: Bei gleicher Ausgangskonzentration und gleicher Produktion hängt die Richtung der Erholungsdynamik von der Sättigung des alternativen Abbaus ab. Für einen hinreichend niedrigeren Km des alternativen Weges ist die Erholung im illustrativen Modell zwingend langsamer; für einen höheren Km kann sie schneller sein. Die früher abgeleitete schnellere Erholung ist also keine allgemeine Folge reduzierter FAAH-Menge. Keine biologische Validierung, keine bestätigte Neuheit und keine physiologische Schwelle. Nächster Schritt: gepaarte Zeitreihen und getrennte Fluxmessungen mit geeigneten Kontrollen in einem gemeinsamen experimentellen System.

## 2026-12-11 extension 7 — curvature identifiability and experimental eligibility (exploratory)

ID MOL-FAAH-RS324420-IDENTIFIABILITY-20261211. AI-assisted analytic derivation and numerical verification, no new experimental samples. Source kinetics as above. Literature screening: https://pmc.ncbi.nlm.nih.gov/articles/PMC9663203/ reports 4–48 h bicuculline-induced homeostatic adaptation in cultured rat cortical neurons, FAAH protein decreased from 12 h and AEA increased at 24 h onward; this is chronic changing synthesis/clearance, not a matched-baseline local pulse experiment. https://pmc.ncbi.nlm.nih.gov/articles/PMC423268/ reports exogenous tracer uptake in WT and FAAH-null murine neurons, not endogenous AEA clearance. Benson 2014 (DOI 10.1038/psp.2013.72) models systemic pharmacological inhibitor responses, not matched rs324420 pulse recovery. No eligible paired human genotype pulse dataset identified in this limited search; this is not evidence of absence. Search queries: anandamide FAAH degradation time course isotope LC MS cells anandamide pulse washout COX2; FAAH rs324420 anandamide time course stress genotype plasma anandamide repeated measurements; anandamide FAAH COX2 clearance kinetic model relaxation pulse matched baseline.

In extension 6 notation, define eW=Kw/(Kw+s0), eT=Kt/(Kt+s0), eA=Ka/(Ka+s0), q=effective mutant-to-WT hydrolysis ratio at baseline including active enzyme abundance. The measured dimensionless slopes are dW=f*eW+(1-f)*eA and dT=f*q*eT+(1-f*q)*eA. If s0, normalized production P0 and Kw,Kt are known, but f,q,Ka are unknown, these two slopes alone are insufficient: for any eligible f, eA=(dW-f*eW)/(1-f), q=(dT-eA)/(f*(eT-eA)), Ka=s0*eA/(1-eA). Filter 0<eA<1, 0<=q<1 and a>0. Example synthetic dW=.70, dT=.72, s0=10, Kw=16.9, Kt=12.6:
| f | q | Ka (µM) | a |
|---:|---:|---:|---:|
| .30 | .206835 | 27.140039 | 1.339928 |
| .50 | .483111 | 33.811075 | 1.516889 |
| .70 | .679555 | 65.420561 | 1.747705 |
All three give exactly the same baseline and local slopes in both conditions. They need not give the same finite-amplitude trajectory.

For a single shared saturable alternative pathway, the WT clearance curvature at baseline resolves the ambiguity in the nondegenerate noiseless case. For G_K(x)=x*(K+s0)/(K+s0*x), G'_K(1)=e and G''_K(1)=-2e(1-e). Set c=-H_W''(1)/2 and m2=dW-c. Then m2=f*eW²+(1-f)*eA². Algebra yields eA=(m2-eW*dW)/(dW-eW); f=(eA-dW)/(eA-eW); q=(dT-eA)/(f*(eT-eA)). This is a structural identifiability result only, assuming known normalization, both FAAH Km values, shared single alternative Km, fixed production and accurate slopes/curvature of clearance. In a recovery ODE x'=1-H(x), clearance derivatives can be estimated from the vector field rather than equating them to time derivatives of x. Degeneracy at eA=eW or eA=eT prevents this inversion; near-degeneracy amplifies noise. Multiple alternative pathways are not individually identified by single moments.

Executed grid check: 700 synthetic configurations; 500 nondegenerate reconstructions passed, maximum absolute reconstruction error 9.485e-11; 200 degenerate configurations deliberately excluded, not successful identifications.
```js
let n=0,deg=0,maxerr=0;
for(let s of [.1,1,10,100])for(let f of [.1,.3,.5,.7,.9])
for(let q of [.1,.3,.5,.7,.9])for(let ka of [1,6,12.6,16.9,23.7,40,100]){
 let ew=16.9/(16.9+s),et=12.6/(12.6+s),ea=ka/(ka+s);
 let dw=f*ew+(1-f)*ea,dt=f*q*et+(1-f*q)*ea;
 let c=f*ew*(1-ew)+(1-f)*ea*(1-ea),m2=dw-c;
 if(Math.abs(dw-ew)<1e-10||Math.abs(et-ea)<1e-10){deg++;continue}
 let ee=(m2-ew*dw)/(dw-ew),ff=(ee-dw)/(ee-ew),qq=(dt-ee)/(ff*(et-ee));
 let err=Math.max(Math.abs(ee-ea),Math.abs(ff-f),Math.abs(qq-q));
 maxerr=Math.max(maxerr,err);if(err>1e-7)throw Error("bad");n++;
}
console.log({n,deg,maxerr});
```
Deutsch: Identische Ausgangskonzentrationen und lokale Erholungsraten können verschiedene FAAH- und alternative Abbaukonfigurationen verbergen. Im idealisierten Zweipfadmodell kann zusätzliche Information über die Krümmung der Wildtyp-Abbaufunktion die Parameter rechnerisch identifizierbar machen, sofern die genannten Voraussetzungen erfüllt sind. Kein direkter Nachweis eines Genotypeffekts. Die gesichteten Zeitreihen sind nicht als direkte Validierung geeignet; eine spezifische Neuheitsprüfung bleibt offen. Nächster Schritt: realistische Messfehler, praktische Identifizierbarkeit und externe Dateneignung prüfen.

## 2026-12-11 extension 8 — practical identifiability noise audit (exploratory)

ID MOL-FAAH-RS324420-NOISE-20261211. AI-assisted synthetic sensitivity analysis, not empirical measurement. Source model extension 7; nominal Sipe 2002 AEA Km values 16.9 and 12.6 µM. Rakers et al. 2012 (DOI 10.1016/j.ab.2011.11.003, PMID 22146559) describe stable-isotope LC–MS/MS FAAH activity measurement; this motivates independent flux measurements but does not supply the baseline flux fraction f or model calibration.

Fix s0=10, f=.5, q=.5, nominal Km values; synthetic Ka values 6,12.6,16,23.7,40,100 µM. Apply independent zero-mean multiplicative Gaussian errors to dW,dT,c, with relative SD .1%, .5%, 1%, 2%; 5,000 draws per condition, deterministic PRNG. These noise levels are illustrative, not estimates of actual assay precision. Compare the unconstrained algebraic curvature inversion with an optimistic comparator given exact f independently. On identical noisy draws the latter uses eA=(dW-f*eW)/(1-f), q=(dT-eA)/(f*(eT-eA)). Valid means 0<eA<1, 0<f<1, 0<=q<1; accurate means valid plus maximum of absolute f and q error and relative Ka error <=.1. Invalid estimates count as failures, not discarded from denominator.

At 1% synthetic error, accurate reconstructions / 5000:
| Ka (µM) | curvature only | exact f known |
|---:|---:|---:|
|6|2829|3518|
|12.6|13|109|
|16|4|1041|
|23.7|375|2235|
|40|1192|2825|
|100|1002|2001|

Ka=12.6 is exactly structurally degenerate (eA=eT); noisy apparent estimates within tolerance do not establish identifiability. Ka=16 is near the eA=eW singularity; the curvature formula amplifies error in dW-eW. Exact f removes that singularity but does not resolve eA=eT. At Ka=23.7, exact f improves valid reconstruction from 3142 to 4972 / 5000 and accurate from 375 to 2235 / 5000. The comparator assumes error-free f, an optimistic idealization; actual isotope-based inference must account for substrate compartment, turnover, specificity and uncertainty. No measured assay precision or genotype-specific claim.

Executed code, 120,000 shared noisy draws (two inversions each):
```js
let seed=20261211;
const u=()=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return(seed+.5)/4294967296};
const z=()=>Math.sqrt(-2*Math.log(u()))*Math.cos(2*Math.PI*u());
const s=10,f=.5,q=.5,ew=16.9/26.9,et=12.6/22.6;
let rows=[];
for(let ka of [6,12.6,16,23.7,40,100])
for(let noise of [.001,.005,.01,.02]){
 let ea=ka/(ka+s),dw=f*ew+(1-f)*ea,dt=f*q*et+(1-f*q)*ea;
 let c=f*ew*(1-ew)+(1-f)*ea*(1-ea);
 let counts=[{valid:0,accurate:0},{valid:0,accurate:0}];
 for(let i=0;i<5000;i++){
  let w=dw*(1+noise*z()),t=dt*(1+noise*z()),cc=c*(1+noise*z());
  let ee=(w-cc-ew*w)/(w-ew),ff=(ee-w)/(ee-ew),qq=(t-ee)/(ff*(et-ee));
  let e2=(w-f*ew)/(1-f),q2=(t-e2)/(f*(et-e2));
  [[ee,ff,qq],[e2,f,q2]].forEach(([e,F,Q],j)=>{
   if(e>0&&e<1&&F>0&&F<1&&Q>=0&&Q<1){
    counts[j].valid++;
    if(Math.max(Math.abs(F-f),Math.abs(Q-q),Math.abs(s*e/(1-e)/ka-1))<=.1)counts[j].accurate++;
   }
  });
 }
 rows.push({ka,noise,counts});
}
console.log(rows);
```

Deutsch: Die formal eindeutige Rekonstruktion ist bei verrauschten synthetischen Daten teilweise sehr instabil. Eine unabhängige, in diesem Vergleich idealisiert fehlerfreie Bestimmung des FAAH-Abbauanteils verbessert die Ergebnisse erheblich, beseitigt aber nicht jede strukturelle Mehrdeutigkeit. Keine empirischen Fehlerraten oder nachgewiesene weltweite Neuheit. Priorität: gemeinsame Flux- und Konzentrationszeitreihen statt weiterer rein synthetischer Modelloptimierung; Unsicherheit von f explizit in experimentellen Fits berücksichtigen.
