# MOL-ECS-001-MODEL-24 — Conservation and observation identifiability
2026-12-01 · AI-assisted mathematical analysis; not experimental or peer reviewed.

Source model: [MODEL-23](MOL-ECS-001-MODEL-23.md). For each labelled/unlabelled cohort X, d(X_s+X_i)/dt=0. With nonnegative rates and initial states, the positive orthant is invariant: at X_s=0 its derivative is b X_i>=0; at X_i=0 its derivative is a X_s>=0. For a+b>0, X_s(t) is a convex combination of initial X_s and T b/(a+b), both in [0,T]. When a=b=0 the state is constant; this explicitly handles MODEL-23's pre-delay zero rates. Piecewise propagation preserves these properties. Thus no new receptors are generated even if net surface exceeds its baseline.

## Numerical checks
JavaScript exact solution over T=1/1.5/2.5, initial surface fraction=0/.3/1, a=0/.18/3.5, b=0/.1/1.5 and t=0/.5/1/6/24: 405 single-cohort cases; minimum compartment value -2.220446049250313e-16; maximum absolute conservation residual 0.000000e+0. Internal state computed as T-X_s, so conservation check is by construction and is not independent ODE verification.

## Observation map
With complete initial surface label and common baseline normalization L_s(0)=1,U_s(0)=0, A=L_s and B=L_s+U_s. Then L_s=A and U_s=B-A. Necessary conditions A>=0, A<=1, B>=A, B<=A+T_U. These conditions apply to noiseless jointly calibrated model observations, not necessarily independently normalized assays or noisy observations. L_i=1-A; U_i=T_U-(B-A) requires known reserve total T_U. Without it, four states are not uniquely recovered.

## Structural ambiguity
After known delay d and U_s(d)=0, U_s(t)=P*(1-exp(-lambda*(t-d))), with lambda=a_U+b_U and P=T_U*b_U/lambda. Ideal nonconstant complete time series can determine lambda and P but not all three a_U,b_U,T_U. For any T_U>=P, b_U=lambda*P/T_U and a_U=lambda-b_U yield identical surface observations. Numerical example from MODEL-23: lambda=1.1/h, P=1.5*.7/1.1, d=1 h.

| Reserve total | a_U (/h) | b_U (/h) | U_s at 2 h | U_s at 6 h |
|---:|---:|---:|---:|---:|
| 1.25 | 0.26000000 | 0.84000000 | 0.63680487 | 0.95064445 |
| 1.5 | 0.40000000 | 0.70000000 | 0.63680487 | 0.95064445 |
| 2 | 0.57500000 | 0.52500000 | 0.63680487 | 0.95064445 |

Thus even perfect paired surface time series cannot determine reserve size and both rates separately in this model without additional information. Independent total receptor quantification or compartment-specific calibrated measurements could resolve the ambiguity under the assumed conserved-pool model. Label loss, synthesis/degradation, distinct detection scales and heterogeneous pools can invalidate the observation map. No experimental fit or biological validation; next build executable tests including independent ODE propagation and delayed rate transitions.

Deutsch: Massenerhaltung und Nichtnegativität analytisch gezeigt. Die Reservegröße und ihre Transportparameter bleiben ohne unabhängige Messung strukturell mehrdeutig.
