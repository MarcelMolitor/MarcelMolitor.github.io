# GPR18–NLRC5 and MHC-I panel audit

2026-12-06. New computation using both original GSE173337 matrices and local sample manifest, 27 samples, eight genotype/stimulus cells. Manually specified exploratory panel: Nlrc5, B2m, H2-K1, H2-D1, Tap1, Tap2, Tapbp, Psmb8, Psmb9, Psmb10, Erap1. All 11 symbols matched unique protein-coding entries. Center expression within cells, standardize residuals, correlate Gpr18 with individual genes and unweighted mean module with/without Nlrc5. Approximate two-sided t tests, 18 df, BH across 26 tests; 702 leave-one-out recalculations.

| Target | Corrected r | Log2 r | Corrected q | Log2 q |
|---|---:|---:|---:|---:|
| Nlrc5 | .806854 | .851831 | .000224 | .000049 |
| B2m | .485511 | .223118 | .259999 | .532727 |
| H2-K1 | .262849 | .117039 | .509146 | .704417 |
| H2-D1 | .287067 | .168961 | .509146 | .619318 |
| Tap1 | -.282770 | -.408903 | .509146 | .381851 |
| Tap2 | .150867 | .027678 | .622402 | .907786 |
| Tapbp | -.150450 | -.092364 | .622402 | .756747 |
| Psmb8 | -.216025 | -.349722 | .532727 | .485313 |
| Psmb9 | .197397 | .252192 | .553073 | .509146 |
| Psmb10 | .416052 | .266770 | .381851 | .509146 |
| Erap1 | .328233 | .257566 | .509146 | .509146 |
| MHC-I module | .379198 | .212322 | .429739 | .532727 |
| Module without Nlrc5 | .247020 | .076296 | .509146 | .779162 |

Nlrc5 leave-one-out ranges .713555–.864351 and .792095–.891192. Only Nlrc5 passes both q thresholds; neither module does. The anchor and Nlrc5 were selected after earlier screening of the same experiment. BH covers this restricted family, not the research program. No independent replication, genotype interaction test, direct regulation or functional antigen presentation measurement. The manually selected panel is not a curated pathway enrichment test. Biological independence and strain confounding remain limitations.

Source: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE173337

Deutsch: Starke gruppenbereinigte GPR18–NLRC5-Korrelation, aber keine statistisch auffällige Korrelation des gesamten MHC-I-Panels. Explorative Sensitivitätsanalyse, kein Funktionsnachweis.
