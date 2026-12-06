# GPR18–TRIB3 adjusted association audit — 2026-12-06

Verified local CSV and analysis script. GSE173337, 27 samples, eight genotype/stimulus cells. Within-cell centering, population SD scaling, 77-gene IFN module excluding NLRC5, least-squares adjustment, approximate t tests with n−8−rank−1 degrees of freedom, BH over ten tests; 270 leave-one-out correlations.

| Adjustment | Corrected r | Log2 r | Corrected q | Log2 q |
|---|---:|---:|---:|---:|
| Groups only | -.652580 | -.650323 | .009532 | .009532 |
| IFN | -.306043 | -.344184 | .316983 | .315866 |
| AARS | -.237169 | -.293950 | .410305 | .316983 |
| NLRC5 | -.337261 | -.174055 | .315866 | .528957 |
| All three | -.362393 | .070788 | .315866 | .787180 |

Fully adjusted leave-one-out ranges: corrected [-.484586,-.246832], log2 [-.270123,.321628]. No adjusted test passes restricted BH threshold. Post-selected targets and controls, same experiment, no causal or mediation interpretation, no independent replication. Source: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE173337.
