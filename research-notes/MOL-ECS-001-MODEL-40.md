# MOL-ECS-001-MODEL-40 — Adaptive attenuation of the early inhibitory branch
2026-12-01 · AI-assisted conditional mathematical construction, not fitted or peer reviewed.

Based on [MODEL-39](MOL-ECS-001-MODEL-39.md) and its documented anchors. No new extraction of original data. Preserve g(t,tau)=(t/tau)exp(1-t/tau), I=a*g(t,20), G=b*g(t,10), a=0.58181541730485, b=0.32593947458616. Introduce D(t)=exp(-k*max(0,t-30)^2), I_adapt=I*D, C=100*(1+G-I_adapt). D is a phenomenological attenuation factor, not measured receptor desensitization. D=1 and D'=0 at 30 min, so earlier curves and stationary net minimum at 30 min are preserved. Set k=ln(I(60)/G(60))/900=0.0032069937345777 min^-2 by imposing C(60)=100. The adaptation start at 30 min and quadratic exponent are deliberately chosen assumptions, not estimated. Ideal PTX observation remains 100*(1+G); ideal NF449 is 100*(1-I_adapt) only if intervention leaves inhibitory branch kinetics unchanged.

| Time min | MODEL-39 net % | MODEL-40 net % | Ideal NF449 % | D |
|---:|---:|---:|---:|---:|
| 0 | 100.000000 | 100.000000 | 100.000000 | 1.000000 |
| 5 | 96.076586 | 96.076586 | 69.207419 | 1.000000 |
| 10 | 84.631375 | 84.631375 | 52.037427 | 1.000000 |
| 15 | 73.623909 | 73.623909 | 43.970066 | 1.000000 |
| 20 | 65.799745 | 65.799745 | 41.818458 | 1.000000 |
| 25 | 61.541944 | 61.541944 | 43.360212 | 1.000000 |
| 30 | 60.300000 | 60.300000 | 47.066667 | 1.000000 |
| 35 | 61.268884 | 64.974387 | 55.610227 | 0.922955 |
| 40 | 63.683442 | 75.428073 | 68.937045 | 0.725641 |
| 45 | 66.923229 | 86.201755 | 81.772621 | 0.485987 |
| 50 | 70.529753 | 93.986363 | 91.001469 | 0.277261 |
| 55 | 74.187774 | 98.245064 | 96.253590 | 0.134745 |
| 60 | 77.695651 | 100.000000 | 98.682302 | 0.055783 |
| 65 | 80.935886 | 100.473768 | 99.607941 | 0.019672 |
| 75 | 86.419692 | 100.346430 | 99.978908 | 0.001512 |
| 90 | 92.192220 | 100.098330 | 99.999923 | 0.000010 |
| 120 | 97.654388 | 100.006532 | 100.000000 | 0.000000 |

Computed in JavaScript. At 60 min D=0.055783; exact net recovery is constructed, not independently predicted. Over 60–180 min at .1 min spacing, peak net overshoot 100.50028% at 67.1 min, a conditional prediction outside the calibration anchors. Attenuation increases C relative to MODEL-39 for t>30 and cannot produce a lower minimum than MODEL-39. The earlier net inhibition predicted by MODEL-39 remains a possible inconsistency with the reported onset; not resolved by post-30-min adaptation. Neither ideal intervention curve has been fitted to data. Many alternative attenuation functions can match D(60); one endpoint does not identify time course or mechanism. Need numerical net/PTX/NF449 curves, donor pairing, normalization, direct pathway activity and perturbation controls. No biological validation or new experiment.
