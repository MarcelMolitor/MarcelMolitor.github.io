# MOL-ECS-004 — Data access and feasibility plan / Datenzugangs- und Machbarkeitsplan

Version 1.0 · 2026-12-04 · Draft only / Nur Entwurf. No access requested or granted.

Objective: assess whether paired early 2-AG and PGE2 abundance measurements improve prediction of later IL-6 protein concentration over single-panel models. This is an exploratory secondary-analysis proposal, not a clinical application or established biomarker.

Ziel: prüfen, ob gepaarte frühe 2-AG- und PGE2-Konzentrationen die Vorhersage späterer IL-6-Proteinwerte gegenüber Einzelmarkern verbessern. Explorative Sekundäranalyse, keine klinische Anwendung oder validierter Biomarker.

## Stage 1 — Request aggregate feasibility information only
## Stufe 1 — Zunächst aggregierte Machbarkeit klären

Ask the data custodians whether the required analytes were measured on the same biological units and at compatible visits. Request a count of complete matched units, without identifiers or individual values, subject to disclosure restrictions. Confirm the data access procedure, permitted use, analysis environment, attribution and publication requirements. Do not assume that article availability permits access to participant-level data.

Bei den Datenverantwortlichen zunächst erfragen, ob die Analyten an denselben biologischen Einheiten und passenden Terminen erhoben wurden. Anzahl vollständig gepaarter Einheiten ohne Identifikatoren oder Einzelwerte erfragen, sofern die Offenlegung zulässig ist. Zugangsverfahren, zulässige Nutzung, Analyseumgebung, Zitation und Publikationsbedingungen klären. Aus einem frei zugänglichen Artikel folgt keine Freigabe der Teilnehmerdaten.

| Candidate / Kandidat | Minimal feasibility questions / Minimale Machbarkeitsfragen |
|---|---|
| ACTIBATE / NCT02365129 | Can the baseline 2-AG and PGE2 lipid measurements be joined to baseline and week-24 IL-6 protein per participant? Are baseline visits identical or compatible, and is trial-arm coding available? / Lassen sich die frühen Lipidwerte mit IL-6 zu Beginn und Woche 24 pro Person verbinden? Stimmen Basistermine überein und sind Studienarme dokumentiert? |
| MESSI-Sepsis multi-omics | Are targeted baseline 2-AG and PGE2 concentrations linked to later IL-6 protein through authorized participant and visit keys? Which follow-up slots contain all required measures, in the same planned population? / Sind gezielte frühe 2-AG/PGE2-Werte mit späterem IL-6-Protein über autorisierte Personen- und Terminschlüssel verknüpft? Welche Folgetermine enthalten die erforderlichen Messungen in derselben geplanten Population? |

Sources: ACTIBATE lipid report [PMID 36374769](https://pubmed.ncbi.nlm.nih.gov/36374769/), companion IL-6 report [PMID 40219791](https://pubmed.ncbi.nlm.nih.gov/40219791/); MESSI [PMID 37948331](https://pubmed.ncbi.nlm.nih.gov/37948331/).

## Stage 2 — Only after written authorization
## Stufe 2 — Erst nach schriftlicher Freigabe

| Variable / Variable | ACTIBATE | MESSI-Sepsis |
|---|---|---|
| Authorized pseudonymous join key / Pseudonymer Verknüpfungsschlüssel | Required / erforderlich | Required / erforderlich |
| Early 2-AG and PGE2 concentrations incl. units and censoring / frühe Konzentrationen mit Einheiten und Zensierung | Baseline | Prespecified baseline slot / vorab definierter Basistermin |
| Baseline IL-6 protein and later IL-6 protein / IL-6-Protein früh und später | Baseline, week 24 | Baseline and prespecified follow-up / Basis und vorab definierter Folgetermin |
| Relative visit times, sample matrix, assay and quantification limit / relative Termine, Matrix, Assay, Quantifizierungsgrenze | Required | Required |
| Prespecified common covariates / vorab definierte gemeinsame Kovariaten | Trial arm; other covariates as agreed / Studienarm, weitere nach Absprache | Cohort and baseline severity; other covariates as agreed / Kohorte und Ausgangsschweregrad, weitere nach Absprache |
| Missingness and exclusions / Fehlwerte und Ausschlüsse | Documented | Documented |

Do not collect direct identifiers or request individual data until access and secondary-use permissions are confirmed. If a secure analysis environment or formal application is required, respect its conditions. No participant-level data belong in the public GitHub repository. All public outputs require an appropriate disclosure review.

Keine direkten Identifikatoren erheben und keine Individualdaten anfordern, bevor Zugang und zulässige Sekundärnutzung geklärt sind. Vorgaben einer geschützten Analyseumgebung oder eines formalen Antrags einhalten. Keine Teilnehmerdaten im öffentlichen GitHub-Repository speichern. Öffentlich zugängliche Ergebnisse auf Offenlegungsrisiken prüfen.

## Decision record / Entscheidungsprotokoll

1. Verify access and source provenance.
2. Check assay identities, units, timing, overlap and missingness using the [data dictionary](mol-ecs-004-data-dictionary.md) and the screening tool.
3. Evaluate adequate sample size and potential selection bias, including losses between visits. The software minimum is not a statistical sample-size justification.
4. Freeze eligible cohort, endpoint, covariates, validation design and improvement threshold before examining model performance.
5. Report an inconclusive or negative result when warranted. Keep mechanistic and predictive conclusions distinct.

1. Zugang und Herkunft prüfen.
2. Analyten, Einheiten, Zeitpunkte, Überlappung und Fehlwerte anhand des [Datenwörterbuchs](mol-ecs-004-data-dictionary.md) und Prüfprogramms kontrollieren.
3. Stichprobeneignung und Selektionsverzerrung einschließlich Ausfällen zwischen Terminen bewerten. Das technische Minimum ist keine Fallzahlbegründung.
4. Kohorte, Endpunkt, Kovariaten, Validierungsverfahren und Mindestverbesserung vor der Modellbewertung festlegen.
5. Unklare oder negative Ergebnisse offen berichten; mechanistische und prädiktive Aussagen trennen.

Status: both candidates pending access; none confirmed eligible. No external contact, individual-data acquisition or model fitting occurred.
