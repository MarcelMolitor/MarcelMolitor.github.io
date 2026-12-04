# MOL-ECS-009 — Dataset screening 01
2026-12-04 · AI-assisted targeted literature screening · exploratory, not peer reviewed.

## Question / Fragestellung

Can repeated peripheral endocannabinoid measurements improve out-of-sample prediction of a prespecified later stress outcome compared with baseline measurements alone? This does not ask whether a single biomarker diagnoses stress or a psychiatric disorder.

Verbessern wiederholte periphere Endocannabinoidmessungen die Vorhersage einer vorher definierten späteren Stresszielgröße gegenüber Basismessungen allein? Kein diagnostischer Test.

## Candidate studies / Studienkandidaten

| Source / Quelle | Reported design / Berichtetes Design | Screening decision / Prüfentscheidung |
|---|---|---|
| Dlugos et al. (2012), [PMID 22763622](https://pubmed.ncbi.nlm.nih.gov/22763622/), [DOI](https://doi.org/10.1038/npp.2012.100) | 71 adults, psychosocial stress and control sessions, repeated serum lipids, cortisol and subjective/cardiovascular measures. / 71 Erwachsene, Stress- und Kontrolltermine, wiederholte Serum- und Stressmessungen. | Priority lead: within-participant control permits a longitudinal comparison; exact time-aligned individual data and permitted access not verified. / Vorrangiger Kandidat; Einzelwerte und erlaubter Zugang nicht bestätigt. |
| Ney et al. (2021), [PMID 33460783](https://pubmed.ncbi.nlm.nih.gov/33460783/), [DOI](https://doi.org/10.1016/j.biopsycho.2021.108022) | 77 people (45 women, 32 men), saliva at baseline, immediately, +30 and +45 minutes; plasma in men. / 77 Personen, vier Speichelzeitpunkte; Plasma bei Männern. | Priority lead: explicitly distinguish saliva and plasma. Verify availability of paired later cortisol or subjective endpoint before model selection. / Vorrangiger Kandidat; Matrix getrennt analysieren, spätere Zielgröße und Datenzugang klären. |
| Hargreaves et al. (2026 issue; online 2025), [PMID 41078280](https://pubmed.ncbi.nlm.nih.gov/41078280/), [DOI](https://doi.org/10.1177/25785125251387514) | 59 participants; baseline, immediately after stress and 25 min later; saliva/plasma lipids plus hormones and stress ratings. / 59 Personen; drei Messzeitpunkte, Speichel/Plasma und Hormone. | Priority lead: three timepoints may permit early-to-later prediction if the raw measurements and outcome timing are available. Cohort overlap with related work has not been checked. / Vorrangiger Kandidat, zeitliche Eignung und Kohortenüberschneidung unbestätigt. |
| CAN-STRESS, [Zenodo 14842061](https://doi.org/10.5281/zenodo.14842061) | Public physiological sensor dataset; EDA, heart rate and related signals. / Öffentlicher physiologischer Sensordatensatz. | Excluded from the primary lipid model: the reviewed description does not document measured AEA and 2-AG. Do not infer concentrations from wearable signals. / Für das primäre Lipidmodell ausgeschlossen; keine dokumentierten AEA-/2-AG-Messungen. |

The numbers above are reported study sample sizes, not a pooled independent sample or a verified complete-case sample. No individual-level dataset was obtained.

## Counterevidence / Gegenevidenz

Gowatch et al. (2024), [PMID 38683635](https://pubmed.ncbi.nlm.nih.gov/38683635/), [DOI](https://doi.org/10.1089/can.2023.0246), report no statistically significant pooled change in peripheral AEA (p = 0.37) or 2-AG (p = 0.38) in controls after acute psychosocial stress, with heterogeneity across studies. This cautions against assuming a universal signed response. The pooled pre/post tests do not evaluate incremental prediction from repeated individual trajectories.

Die Metaanalyse berichtet keine statistisch signifikante gepoolte Veränderung von AEA bzw. 2-AG nach akutem psychosozialem Stress bei Kontrollpersonen. Ein universeller Anstieg ist somit nicht belegt. Die gepoolten Vorher-Nachher-Vergleiche beantworten nicht die Frage nach zusätzlicher individueller Vorhersagegüte. Nullbefunde sind keine Äquivalenznachweise.

## Planned analysis / Geplante Auswertung

- Define one later stress outcome and fixed predictor cutoff before accessing model performance; no post-outcome measurements among predictors.
- Compare baseline covariates plus baseline AEA/2-AG versus the same covariates and baseline plus early trajectory features; use identical held-out participants and identical outcomes.
- Keep all sessions from each participant in the same split; handle timing, matrix, assay, missingness and cohort overlap explicitly. Do not pool saliva/serum/plasma.
- Prespecify smallest relevant prediction gain and uncertainty reporting. A precise lack of improvement challenges the hypothesis.
- No diagnosis, clinical recommendation, intervention plan or scientific validation.

Status: no confirmed eligible individual-level dataset or access permission. Proposed analysis only. The frozen 13-reference export remains unchanged.
