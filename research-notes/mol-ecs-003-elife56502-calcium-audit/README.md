# MOL-ECS-003 — real calcium source-data feasibility check
Marcel Molitor · 2026-12-11 · AI-assisted exploratory secondary analysis, not peer-reviewed.
Source: Umpierre et al., eLife 56502 (2020), DOI 10.7554/eLife.56502.
Version 2 API: https://api.elifesciences.org/articles/56502
Figure 5E source workbook: https://cdn.elifesciences.org/articles/56502/elife-56502-fig5-data1-v2.xlsx
SHA256 997c85965d3cb224354ce1a1e94c94d49cd315feec8f7b9bf93b161e06fdfff4

DE: Originaldaten der longitudinalen Mikroglia-Calciumaktivität nach Kainat-induziertem Status epilepticus bei Mäusen. 9 Bildbereichslabels über 7 Tage, 5 Mäuse laut Abbildungslegende; Zuordnung Bildbereich -> Tier fehlt in der Arbeitsmappe. Keine unabhängigen Tier-Replikate aus Regionen ableiten. Vier Reihen (aktive Soma-/Prozessanteile und Signalflächen). Median Soma-Signalfläche Baseline 3,6465, Tag 1 41,8849, Tag 3 70,5254, Tag 14 5,6521. Prozess-Signalfläche Baseline 6,4603, Tag 1 77,7802, Tag 3 57,0314, Tag 14 14,0187. Alle 9 Gebietslabels mit höherer Soma- und Prozess-Signalfläche an Tag 1. Unterschiedliche deskriptive Spitzenzeitpunkte der gruppierten Mediane; keine formale Kompartiment-Interaktion oder Tier-Inferenz. Prozent aktiv und Fläche sind bereits abgeleitete Kennwerte; keine originalen Zeitreihen und keine verbundenen Zytokin-/Rezeptorinterventionsdaten. Keine biologische Neuheit: Originalpublikation berichtete longitudinale Calcium-Modulation. Nicht als Nachweis der MOL-ECS-003-Hypothese behandeln.

EN: Published longitudinal microglial calcium source data following kainate status epilepticus in mice. Nine area labels, seven days, five mice in figure legend; area-to-mouse mapping unavailable in workbook. No animal-level inference. Median soma signal area 3.6465 baseline, 41.8849 day 1, 70.5254 day 3, 5.6521 day 14; process signal area 6.4603, 77.7802, 57.0314, 14.0187, respectively. All nine labels higher at day 1 for both compartments. Descriptive peak timing differs; no compartment interaction test. Derived metrics, not full calcium traces or linked cytokine/receptor perturbations. Original paper already reported longitudinal modulation; no novelty or hypothesis confirmation claimed.

Reproduce: python audit.py fig5.xlsx output_directory (openpyxl). Executed successfully, 28 metric/compartment/day rows. No original workbook redistributed.
Next: source data containing time-resolved traces with biological replicate mapping and linked inflammatory endpoints; do not interpret summaries as sampled waveform.
