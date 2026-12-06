# GPR18–interferon module contributor and removal sensitivity audit

2026-12-06. Recomputed from both original GSE173337 matrices and local sample manifest (27 samples), using previously used 78-gene GO:0034340 membership file. Center within eight genotype/stimulus cells; standardize centered genes and Gpr18 by population SD. Rank genes by mean of their two Pearson correlations with Gpr18. Each correlation is proportional to that gene's contribution to covariance with the standardized receptor in the unweighted module. Remove top-ranked genes in both matrices and recompute module correlations.

| Gene | Corrected r | Log2 r |
|---|---:|---:|
| Nlrc5 | .806854 | .851831 |
| Ifitm1 | .760093 | .704659 |
| Oas2 | .718855 | .678632 |
| Ikbke | .491215 | .641833 |
| Irf3 | .563949 | .567002 |
| Tyk2 | .553620 | .557148 |
| Tbk1 | .505825 | .581524 |
| Adar | .495518 | .591357 |
| Trex1 | .617350 | .468847 |
| Stat2 | .493195 | .566593 |

| Top genes removed | Remaining | Corrected r | Log2 r |
|---:|---:|---:|---:|
| 0 | 78 | .643776 | .657446 |
| 1 | 77 | .616459 | .624536 |
| 5 | 73 | .488786 | .491795 |
| 10 | 68 | .356311 | .305733 |
| 20 | 58 | -.040825 | -.080307 |
| 40 | 38 | -.482503 | -.527514 |

156 individual correlations and 12 module correlations calculated. No new inferential tests. Removal is deliberately outcome-selected and expected to attenuate or reverse correlation; it does not identify causal drivers, demonstrate specificity, or independently validate association. Same experiment, post-selection, uncertain biological independence, potential strain confounding, and previously used membership not freshly verified. Source: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE173337.

Deutsch: NLRC5, IFITM1 und OAS2 zeigen die höchsten mittleren Einzelgenkorrelationen. Nach Entfernung der fünf stärksten Partner bleibt eine moderate positive Modulkorelation; nach Entfernung von 20 verschwindet sie. Ergebnisabhängiger Ausschluss, kein Kausalnachweis.
