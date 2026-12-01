# MOL-ECS-001-MODEL-26 — Joint trafficking and signaling counterexamples
2026-12-01 · AI-assisted conditional mathematical analysis, not peer reviewed.

Combines [MODEL-25](MOL-ECS-001-MODEL-25.md) and [MODEL-16](MOL-ECS-001-MODEL-16.md). Surface stock S=a+(1-a)exp(-mt)+fP(1-exp(-kt)), total T=2.5 in baseline surface units; internal stock T-S. Parameters a=.3433771,m=30/h,P=.4524947,k=.4363188/h from rounded VALID-05 immediate-delivery fit. f in [0,1] hypothetical delivery multiplier. Define endpoint Y'= -hY+pS+q(T-S), Y(0)=0, h=.25/h, p=1, q=0/.5/1 arbitrary effective gains. Internal stock includes reserve and internalized labelled receptors, not necessarily active endosomes; q aggregates unknown active fractions and engagement. Not an absolute biological signal or signed inflammatory response.

H=(1-exp(-ht))/h; E(z)=(exp(-zt)-exp(-ht))/(h-z), equal-rate limit t exp(-ht). J=(a+fP)H+(1-a)E(m)-fP E(k). Y=pJ+q(TH-J). Thus identical S curves permit different Y for differing q; when p=q, Y=pTH is independent of f. For two f values, delta Y=(p-q)delta f*P*(H-E(k)); the sign depends on effective gains, not delivery alone.

| Time h | S f=1 | Y f=1,q=0 | Y f=1,q=.5 | Y f=1,q=1 | Y f=0,q=.5 |
|---:|---:|---:|---:|---:|---:|
| 0 | 1.000000 | 0.000000 | 0.000000 | 0.000000 | 0.000000 |
| 0.5 | 0.432067 | 0.202903 | 0.688967 | 1.175031 | 0.677950 |
| 1 | 0.503374 | 0.399853 | 1.305923 | 2.211992 | 1.266500 |
| 2 | 0.606798 | 0.807756 | 2.371225 | 3.934693 | 2.244257 |
| 3 | 0.673652 | 1.198919 | 3.237627 | 5.276334 | 3.005735 |
| 6 | 0.762860 | 2.113364 | 4.941031 | 7.768698 | 4.420330 |

Computed analytically in JavaScript. The same surface curve with distinct hypothetical intracellular gains yields distinct endpoint trajectories; equal gains hide trafficking differences. Neither is evidence for actual ligand bias. In this example intracellular reserve is treated as potentially contributing through one effective gain, a strong simplification. Direct compartment activity and independently calibrated total surface stock, matched receptor engagement, ligand metabolism controls and pathway-specific readouts are required. No empirical signaling fit, 2-AG prediction, independent numerical reproduction or biological validation.

Deutsch: Identische Oberflächenexpression kann unter unterschiedlichen hypothetischen Signalgewichten verschiedene Zellantworten ergeben. Die Modellrechnung ist kein Nachweis biologischer Signalwegselektivität.
