# MOL-ECS-001-MODEL-42 — Timing-anchor sensitivity of competing attenuation curves
2026-12-01 · AI-assisted synthetic sensitivity analysis, not peer reviewed.

Based on [MODEL-41](MOL-ECS-001-MODEL-41.md). Vary stimulatory peak s=8,10,12 min, inhibitory peak i=18,20,22 min, net minimum m=28,30,32 min, recovery r=55,60,65 min and net inhibitory depth h=.369,.397,.425. These are illustrative ranges, not empirical confidence intervals. For each combination use g(t,k)=(t/k)exp(1-t/k), ratio b/a=g(m,i)*(1/i-1/m)/(g(m,s)*(1/s-1/m)), a=h/(g(m,i)-(b/a)*g(m,s)), b=a*(b/a). Set q=b*g(r,s)/(a*g(r,i)), x=max(0,t-m)/(r-m). Four D functions as MODEL-41; net C=100*(1+b*g(t,s)-a*g(t,i)*D). Require a,b>0 and 0<q<1. 243 valid combinations, 0 excluded. Equal grid weighting, not a probability distribution. Anchor values imposed, not predicted. No actual noise sampled.

| Time min | Min spread pp | Mean spread pp | Max spread pp | Fraction spread >=10 pp | Mean smallest pairwise gap pp |
|---:|---:|---:|---:|---:|---:|
| 35 | 2.8001 | 15.5361 | 35.8569 | 68.72% | 2.9203 |
| 37.5 | 5.9892 | 20.8046 | 34.9020 | 93.00% | 4.8975 |
| 40 | 9.9983 | 22.3096 | 33.9009 | 99.59% | 5.7395 |
| 42.5 | 13.0014 | 20.8490 | 31.6154 | 100.00% | 5.3019 |
| 45 | 9.3747 | 17.5141 | 27.0026 | 99.18% | 4.2969 |
| 47.5 | 4.8977 | 13.3564 | 22.2713 | 76.54% | 3.1582 |
| 50 | 2.0493 | 9.2426 | 17.7056 | 45.68% | 2.1178 |
| 55 | 0.0000 | 3.1158 | 9.7090 | 0.00% | 0.6858 |
| 60 | 0.0000 | 0.9993 | 3.6890 | 0.00% | 0.2229 |

Per-scenario maximum spread scanned 28–65 min in .1-min increments; maximizing times ranged 34.8–46 min; 96.30% within 35–45 min. Spread is max minus min across curves at common anchors; smallest pairwise gap is minimum absolute difference among six pairs. Large spread need not distinguish all four models, and nuisance refitting can reduce separation further. No guarantee of global optimal design; no measured uncertainty, new experimental data or biological validation. JavaScript calculations executed. Next assess cross-scenario overlap and refitting, and prioritize original paired time-series data.
