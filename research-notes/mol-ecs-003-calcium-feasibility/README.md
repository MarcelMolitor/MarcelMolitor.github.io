# MOL-ECS-003 — calcium dynamics analysis feasibility
Marcel Molitor · 2026-12-11 · AI-assisted methodological work, not peer-reviewed; synthetic tests only.

DE: Hypothese: Calcium-Signaldynamik kann Entzündungsantworten beeinflussen. Die Literatur zeigt bereits einen Zusammenhang (Zhang et al. 2021, TRPV1-KO und ATP-induzierter Calcium-Anstieg/NLRP3; DOI 10.1038/s41419-021-04450-9); keine Neuheit allgemeiner Calcium-Entzündungs-Kopplung. Eine weitere Studie (DOI 10.1038/s41378-024-00733-1) zeigt zeitliche Calciumantworten von BV2-Zellen auf Entzündungsstimuli, Zusatzvideo/Diagramme gefunden, kein verifiziertes maschinenlesbares Zeitreihenpaket mit verbundenen biologischen Entzündungsendpunkten. Die Dryad-Datei DOI 10.5061/dryad.st860bt ist ein NanoString-Expressionsdatensatz, kein Calcium-Imaging. Abbildungsspuren oder Transkriptzahlen nicht als originale Calcium-Daten umdeuten.

Methodentest: Zwei synthetische Verläufe gleicher Spitze (1 ΔF/F0), positiver Fläche (2 Zeiteinheiten) und Zeit über Schwelle (3), aber 1 bzw. 2 Ereignisse. Damit illustriert die ausgeführte Methode, dass Spitze und AUC allein Pulsstruktur nicht unterscheiden. Integration mit linearer Interpolation bei ungleichmäßiger Abtastung, F0 Median der Baseline, Schwelle strikt überschritten; Schwellen/Glättung vor realer Analyse festlegen. Kein validierter Detektor bei Rauschen, Bleaching oder fehlenden Frames. Fünf Assertions plus zwei fehlerhafte Eingabefälle bestanden.

EN: Calcium–inflammation association is already described (Zhang et al. 2021, DOI 10.1038/s41419-021-04450-9). Microfluidic BV2 experiments (DOI 10.1038/s41378-024-00733-1) report dynamic calcium responses; supplementary video/figures were found, no verified machine-readable paired calcium/inflammatory outcome time series. Dryad 10.5061/dryad.st860bt is NanoString expression, not imaging. Two synthetic traces have equal peak, positive AUC and duration above threshold but one versus two events. This is a software/identifiability example, not a discovery or empirical model fit. Five assertions and two malformed-input cases passed.

Next: find raw calibrated time traces and independently replicated endpoint measurements; freeze feature definitions and compare models using held-out biological replicate unit, not individual frames or cells as independent donors. Include amplitude, AUC, event frequency, duration, baseline and noise controls; test whether dynamics add explanatory value beyond amplitude/AUC. No causal or therapeutic inference, DOI, or external deposit.
Reproduce: python calcium_metrics.py (Python standard library).
Sources:
- https://pubmed.ncbi.nlm.nih.gov/34907173/
- https://pmc.ncbi.nlm.nih.gov/articles/PMC11294448/
- https://doi.org/10.5061/dryad.st860bt
