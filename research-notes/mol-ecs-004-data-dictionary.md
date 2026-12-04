# MOL-ECS-004 — Data dictionary / Datenwörterbuch

Version 1.0 · 2026-12-04 · Exploratory protocol, not biological validation.

## Required long-format CSV / Erforderliche CSV im Langformat

| Field | Type / Typ | Definition / Definition |
|---|---|---|
| unit_id | text | Authorized pseudonymous biological-unit key; stable across assays and visits / autorisierter pseudonymer Schlüssel, über Assays und Termine stabil |
| time_hours | finite number | Hours relative to one prespecified common time origin / Stunden relativ zu einem vorab festgelegten gemeinsamen Zeitursprung |
| analyte | text | Exactly 2-AG, PGE2 or IL-6 / exakt 2-AG, PGE2 oder IL-6 |
| value | number or blank | Nonnegative finite concentration if quantified; blank for unavailable values / nichtnegative endliche Konzentration bei quantifiziertem Wert, sonst leer |
| unit | text | Explicit harmonized unit for the analyte, identical across selected records / eindeutig harmonisierte Einheit je Analyt |
| status | text | quantified, below_lloq or missing / quantifiziert, unter Quantifizierungsgrenze oder fehlend |

Each selected unit/analyte/time combination must occur once. Do not average technical replicates without a prespecified aggregation rule. Do not silently replace below-LLOQ observations by zero. Retain the original assay limits and censoring rules outside this screening CSV. The example file is deliberately synthetic; its illustrative units and 24-hour window are not a clinical or experimental recommendation.

Jede ausgewählte Kombination aus Einheit, Analyt und Zeitpunkt muss eindeutig sein. Technische Replikate nur nach vorher festgelegter Regel zusammenführen. Werte unterhalb der Quantifizierungsgrenze nicht stillschweigend durch null ersetzen. Originale Assaygrenzen und Zensierungsregeln außerhalb der Prüfdatei dokumentieren. Die Beispieldatei ist rein synthetisch; Einheiten und Zeitfenster sind keine klinische oder experimentelle Empfehlung.

## Before screening / Vor der Prüfung

- Confirm source data access and permitted secondary use; no direct identifiers, names or dates of birth in the shared file.
- Verify analyte identities: 2-AG is not 1-AG; PGE2 is not PGE2-G, dihomo-PGE2 or arachidonic acid; IL-6 protein is not IL6 transcript.
- Record sample matrix, assay methodology, calibration, quantification limit and original units. Do not mix plasma, serum, saliva or tissue as if equivalent.
- Freeze time origin, early/later sampling slots and covariates before examining outcomes. Do not infer missing visit times.
- Retain same biological-unit key across measurements. Multiple rows do not increase the number of independent units.
- Keep a private provenance log of source files, access date, version, transformations and missing-data decisions.

- Datenzugriff und zulässige Sekundärnutzung prüfen; keine direkten Identifikatoren, Namen oder Geburtsdaten in der Austauschdatei.
- Identität der Analyten prüfen: 2-AG ist nicht 1-AG; PGE2 ist nicht PGE2-G, Dihomo-PGE2 oder Arachidonsäure; IL-6-Protein ist nicht IL6-Transkript.
- Probenmatrix, Assaymethodik, Kalibrierung, Quantifizierungsgrenze und ursprüngliche Einheiten dokumentieren. Plasma, Serum, Speichel und Gewebe nicht gleichsetzen.
- Zeitursprung, frühes/späteres Zeitfenster und Kovariaten vor der Ergebnisprüfung festlegen. Fehlende Termine nicht erschließen.
- Gemeinsamen Schlüssel je biologischer Einheit erhalten; Wiederholungsmessungen nicht als zusätzliche Einheiten zählen.
- Private Herkunftsdokumentation mit Dateiversion, Zugriffsdatum, Transformationen und Umgang mit fehlenden Werten führen.

## Synthetic example / Synthetisches Beispiel

Run from the research-notes directory / Aus dem Forschungsnotizen-Verzeichnis ausführen:

```bash
python mol_ecs_004_screen_longitudinal.py mol-ecs-004-synthetic-long.csv --early-hours 0 --late-hours 24 --unit-2ag nmol/L --unit-pge2 nmol/L --unit-il6 pg/mL
```

Expected aggregate result: 2 biological units, 1 complete temporal unit, 1 PGE2 measurement below LLOQ. This verifies a software behavior only; it is not participant data.

Erwartetes aggregiertes Ergebnis: 2 biologische Einheiten, 1 zeitlich vollständige Einheit, 1 PGE2-Wert unter LLOQ. Ausschließlich Softwareprüfung, keine Teilnehmerdaten.

## Decision boundary / Entscheidungsgrenze

A passing technical check does not establish sample adequacy, lack of bias, predictive validity or causality. Covariate availability, censoring, sample size, independent validation and the prespecified endpoint still require review. Do not publish individual-level data or small-cell aggregate outputs without authorization and disclosure review.

Eine bestandene technische Vorprüfung belegt keine ausreichende Stichprobe, Verzerrungsfreiheit, Vorhersagegüte oder Kausalität. Kovariaten, Zensierung, Stichprobengröße, unabhängige Validierung und Zielgröße gesondert prüfen. Keine Einzelwerte oder kleine aggregierte Zellen ohne Freigabe und Offenlegungsprüfung veröffentlichen.
