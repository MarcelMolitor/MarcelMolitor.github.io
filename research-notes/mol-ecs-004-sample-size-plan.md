# MOL-ECS-004 — Sample size planning / Stichprobenplanung

2026-12-04 · Exploratory planning, not empirical results / Explorative Planung, keine empirischen Ergebnisse.

## Design / Versuchsplanung
For locked models evaluated on independent participants, define paired absolute-error differences D_E and D_P (single panel minus combined panel). The target is improvement beyond prespecified δ. For each contrast let d = (expected mean D − δ)/SD(D). Under independent units and a normal approximation, n = ceil(((z_0.975 + z_0.90)/d)^2). One-sided per-contrast alpha 0.025 is a conservative Bonferroni choice; marginal power 90% gives joint power at least 80% by the union bound, without assuming correlation. Both contrasts must pass; use the larger required n. This approximation is not a guarantee under skew, small samples, clustering or estimated training models.

Für eingefrorene Modelle und unabhängige Validierungspersonen werden gepaarte absolute Fehlerdifferenzen betrachtet. d ist der erwartete Abstand zur Mindestverbesserung δ, geteilt durch die Standardabweichung der Differenzen. Einseitiges Alpha 0,025 pro Vergleich und marginale Teststärke 90% ergeben konservativ mindestens 80% gemeinsame Teststärke unter den Modellannahmen. Die größere erforderliche Stichprobe beider Vergleiche zählt.

| Assumed standardized margin d / angenommener standardisierter Abstand | Complete independent validation units / vollständige unabhängige Einheiten | Recruitment at 80% completeness / Rekrutierung bei 80% Vollständigkeit |
|---:|---:|---:|
| 0.10 | 1051 | 1314 |
| 0.20 | 263 | 329 |
| 0.30 | 117 | 147 |
| 0.50 | 43 | 54 |

The 80% completeness assumption and all d values are illustrative, not estimated from ACTIBATE or MESSI-Sepsis. Recruitment inflation assumes simple loss of complete cases; it cannot remedy selection bias. Training data are additional. Estimate nuisance variance from separate pilot data, lock δ based on scientific utility, and simulate joint power using plausible paired-error distributions before finalizing. Repeated samples do not increase the count of independent participants. Cross-validation predictions from overlapping training folds do not satisfy the locked independent-model design.

Die Vollständigkeitsquote und Effektannahmen sind frei gewählte Szenarien, keine Studienbefunde. Trainingsdaten werden zusätzlich benötigt. Pilotdaten zur Varianzschätzung, wissenschaftlich begründetes δ und Simulation gemeinsamer Teststärke sind vor endgültiger Festlegung erforderlich. Wiederholte Messungen zählen nicht als unabhängige Personen.

## Reproduction / Nachrechnung
```python
from math import ceil
from statistics import NormalDist
z = NormalDist().inv_cdf(.975) + NormalDist().inv_cdf(.90)
for d in (.1, .2, .3, .5):
    n = ceil((z/d)**2)
    print(d, n, ceil(n/.8))
````

[Interpretation protocol](mol-ecs-004-interpretation-protocol.md) · [Analysis plan](mol-ecs-004.html)
