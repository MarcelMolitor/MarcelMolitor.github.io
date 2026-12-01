# MOL-ECS-001-MODEL-39 — Early parallel opposing cAMP branches: anchor consistency test
2026-12-01 · AI-assisted mathematical hypothesis; not fitted or peer reviewed.

Based on [VALID-08](MOL-ECS-001-VALID-08.md), not a new inspection of primary measurements. The documented anchors are PTX stimulatory peak near 10 min, NF449 inhibitory peak near 20 min, untreated net minimum near 30 min at 60.3% reference, recovery near 60 min. Test a deliberately restrictive ideal-additive observation model, not an assertion of inhibitor specificity.

Define g(t,tau)=(t/tau)exp(1-t/tau), t>=0, I=a*g(t,20), G=b*g(t,10). Untreated C=100*(1+G-I); ideal PTX C_P=100*(1+G); ideal NF449 C_N=100*(1-I). Shared reference and no perturbation-induced changes in remaining branch are assumptions. Choose a,b by requiring C(30)=60.3 and C'(30)=0. Since g'=g*(1/t-1/tau) for t>0, b/a=g(30,20)*(1/20-1/30)/(g(30,10)*(1/10-1/30)). Result a=0.58181542, b=0.32593947. These are constructed amplitudes, not measured effects or estimates. For t>0, derivative sign changes exactly once after 20 min: the ratio of opposing derivative magnitudes increases monotonically for t>20, so 30 min is the minimum after 20 min. Earlier response may be stimulatory.

| Time min | Ideal PTX % | Ideal NF449 % | Net % |
|---:|---:|---:|---:|
| 0 | 100.00000 | 100.00000 | 100.00000 |
| 5 | 126.86917 | 69.20742 | 96.07659 |
| 10 | 132.59395 | 52.03743 | 84.63137 |
| 15 | 129.65384 | 43.97007 | 73.62391 |
| 20 | 123.98129 | 41.81846 | 65.79974 |
| 25 | 118.18173 | 43.36021 | 61.54194 |
| 30 | 113.23333 | 47.06667 | 60.30000 |
| 40 | 106.49103 | 57.19241 | 63.68344 |
| 50 | 102.98489 | 67.54486 | 70.52975 |
| 60 | 101.31770 | 76.37795 | 77.69565 |
| 90 | 100.09841 | 92.09381 | 92.19222 |

Computed in JavaScript. The 60-minute net prediction is 77.69565%, not 100%. Hence matching the peak times and net minimum does not automatically reproduce the reported recovery. This discrepancy is a conditional model failure, not a statistical rejection: original paired curves, errors and exact normalization are unavailable. The predicted early net stimulation and perturbation amplitudes also require verification. Candidate next extensions include faster post-peak inhibitory adaptation, explicit interaction or perturbation-specific observation maps, but cannot distinguish these using four anchors alone. No empirical fit, direct branch activity estimates, or biological validation.
