# MOL-ECS-004 — Interpretation protocol / Interpretationsprotokoll

2026-12-04 · Exploratory draft / Explorativer Entwurf · Not peer reviewed. No biological data analyzed.

## English
Before inspecting prediction errors, specify the population, time windows, IL-6 units, common covariates, missing-data strategy, independent-unit count, validation design and smallest worthwhile absolute MAE reduction δ > 0. Record the protocol version and dataset provenance. The existing ten-row software minimum is not evidence of statistical adequacy.

Define ΔE = MAE(endocannabinoid model) − MAE(combined model) and ΔP = MAE(prostaglandin model) − MAE(combined model). Use identical held-out units for all models. Also report the covariate-only baseline.

- Both lower uncertainty bounds exceed δ: compatible with worthwhile incremental prediction, subject to valid inference and design.
- Either upper bound is below δ: the joint worthwhile-improvement criterion is not supported in this population.
- Otherwise: inconclusive. Report both differences, intervals and sample counts, without selecting the favorable contrast.

Existing cross-validation bootstrap ranges are descriptive, conditional on fitted predictions; they must not be used as confirmatory confidence intervals. Prefer independent validation with paired participant-level resampling for conditional performance of locked models; address training variability separately. If a simultaneous confidence claim is desired, prespecify multiplicity handling (e.g. Bonferroni-adjusted intervals). Report calibration, missingness and sensitivity to below-LLOQ values as secondary diagnostics. No causal, clinical or metabolic-flux inference follows from prediction alone.

## Deutsch
Vor Einsicht in die Vorhersagefehler Population, Zeitfenster, IL-6-Einheiten, Kovariaten, Umgang mit fehlenden Werten, Zahl unabhängiger Einheiten, Validierung und kleinste relevante absolute MAE-Verbesserung δ > 0 festlegen. Protokollversion und Datenherkunft dokumentieren. Zehn Zeilen sind lediglich eine technische Mindestanforderung.

ΔE = MAE(Endocannabinoidmodell) − MAE(kombiniertes Modell); ΔP = MAE(Prostaglandinmodell) − MAE(kombiniertes Modell). Identische Validierungseinheiten verwenden und das reine Kovariatenmodell zusätzlich berichten.

- Beide unteren Unsicherheitsgrenzen über δ: vereinbar mit relevanter zusätzlicher Vorhersageleistung, sofern Design und Inferenz geeignet sind.
- Mindestens eine obere Grenze unter δ: gemeinsames Verbesserungskriterium in dieser Population nicht gestützt.
- Sonst: Ergebnis offen. Beide Differenzen, Intervalle und Stichprobengrößen berichten.

Vorhandene Bootstrap-Bereiche der Kreuzvalidierung sind deskriptiv und berücksichtigen die Unsicherheit der Modellanpassung nicht vollständig. Für festgeschriebene Modelle unabhängige Validierungsdaten mit gepaartem Resampling auf Personenebene bevorzugen; Trainingsvariabilität gesondert untersuchen. Für simultane Konfidenzaussagen Multiplizitätskorrektur vorab festlegen. Kalibrierung, fehlende Werte und Sensitivität gegenüber Werten unter der Quantifizierungsgrenze ergänzend prüfen. Vorhersageleistung belegt weder Kausalität noch klinischen Nutzen oder Stoffwechselfluss.

## Status
Proposed protocol extension only. Threshold and sample adequacy remain unresolved. No participant-level data acquired. / Vorgeschlagene Protokollerweiterung. Schwellenwert und Stichprobeneignung offen. Keine individuellen Studiendaten erhalten.

[Analysis plan / Analyseplan](mol-ecs-004.html)
