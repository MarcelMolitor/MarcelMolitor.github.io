# MOL-ECS-001-MODEL-27 — Pathway-specific conditional predictions
2026-12-01 · AI-assisted mathematical hypothesis; not fitted or peer reviewed.

Extends [MODEL-26](MOL-ECS-001-MODEL-26.md). Literature motivation as documented in [VALID-01](MOL-ECS-001-VALID-01.md): Nogueras-Ortiz et al. (2017), PMID 28954865, reports internalization-dependent ERK1/2 signaling in the tested recombinant human CB2 system. [VALID-06](MOL-ECS-001-VALID-06.md) records a cAMP concentration-response assay, not a compartment-resolved time series. Neither source establishes the numerical pathway weights below.

Define C as a hypothetical magnitude of cAMP inhibition (not cAMP concentration), E as a hypothetical ERK activation response. For each endpoint j, Y_j'=-h_j Y_j+p_j S+q_j(T-S), Y_j(0)=0. Use MODEL-26 surface stock S and T=2.5, parameters a=.3433771,m=30,P=.4524947,k=.4363188. Compare f=0 and f=1 delivery multipliers; these are counterfactual conditions, not named ligand predictions. Choose C weights (h,p,q)=(2,1,.1), E weights=(1,.1,1), deliberately contrasting surface-dominant and internal-stock-dominant responses. All arbitrary, endpoint-specific units. Internal stock includes inactive reserve and is not equivalent to active endosomes.

For each endpoint, H=(1-exp(-h*t))/h and M(z)=(exp(-zt)-exp(-ht))/(h-z), equal-rate limit t exp(-ht). J=(a+fP)H+(1-a)M(m)-fP M(k). Y=pJ+q(TH-J). Difference between f=1 and f=0 equals (p-q)P[H-M(k)], positive for C and negative for E at t>0 under these chosen weights. Absolute cross-endpoint magnitudes cannot be compared.

| Time h | C f=0 | C f=1 | E f=0 | E f=1 |
|---:|---:|---:|---:|---:|
| 0 | 0.000000 | 0.000000 | 0.000000 | 0.000000 |
| 0.1 | 0.066897 | 0.067717 | 0.191073 | 0.190226 |
| 0.25 | 0.122772 | 0.127330 | 0.468780 | 0.463847 |
| 0.5 | 0.184455 | 0.199586 | 0.849716 | 0.832142 |
| 1 | 0.244547 | 0.287508 | 1.377455 | 1.321259 |
| 2 | 0.274787 | 0.370626 | 1.891688 | 1.743666 |
| 3 | 0.278879 | 0.412297 | 2.080865 | 1.853067 |
| 6 | 0.279518 | 0.464141 | 2.185479 | 1.830161 |

Computed in JavaScript. Conditional predictions: if delivery changes alone, with shared engagement, total pool, rates and weights, the two endpoints can shift in opposite directions. Equal effective surface/internal weights imply no delivery-dependent endpoint change. If independently measured changes contradict these signs, the corresponding fixed-weight hypothesis is weakened, not CB2 biology generally. Test within each endpoint using matched time series, receptor-negative and vehicle controls, calibrated compartment engagement, pathway-specific perturbation controls and independent biological units. Do not equate transport perturbation with selective pathway inhibition or infer ligand bias from these curves. Relative efficacy, kinetics, receptor reserve, assay amplification and off-target effects could change interpretation. No empirical signaling fit, validated pathway weights, independent numerical reproduction or biological validation.

Deutsch: Getrennte hypothetische cAMP-Hemmungs- und ERK-Aktivierungsantworten können bei veränderter Rezeptornachlieferung gegenläufig reagieren. Keine gemessene Signalwegselektivität.
