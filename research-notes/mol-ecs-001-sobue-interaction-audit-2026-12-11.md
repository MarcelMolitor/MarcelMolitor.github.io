# MOL-ECS-001 — explicit activation × treatment tests

2026-12-11 · Exploratory secondary statistics audit / Sekundärprüfung · Marcel Molitor / MOLITOR Research · AI-assisted · Not peer reviewed.

Sobue et al. 2024 [10.1038/s41419-024-07249-6](https://doi.org/10.1038/s41419-024-07249-6), Supplementary Table S2, Fig 2B,C,E,F. [Supplement PDF](https://static-content.springer.com/esm/art:10.1038%2Fs41419-024-07249-6/MediaObjects/41419_2024_7249_MOESM3_ESM.pdf). Primary microglia vehicle/JWH133 crossed with PBS/IFNγ (6h qPCR); distinct conditioned-medium experiment PBS/LPS (24h microglia treatment, then 24h astrocyte experiment). Not matched exposure durations; different cells, stimuli and endpoints. Agonist intervention, no genotype specificity control in these panels. 

Recalculate exact upper-tail F p from reported F(1,20), partial eta squared = F/(F+20); exploratory BH correction across selected four interaction tests (not across all paper endpoints). 

| Endpoint | Interaction F | p recomputed | q | partial eta² |
|---|---:|---:|---:|---:|
| Tnf | 3.072 | .09497 | .09497 | .133 |
| Cxcl10 | 4.150 | .05509 | .08071 | .172 |
| Psmb8 | 12.14 | .002339 | .009355 | .378 |
| H2d | 3.957 | .06053 | .08071 | .165 |

All p recalculate to reported rounding. Important negative check: the reported within-IFNγ agonist comparisons for TNF and CXCL10 are nominally significant (p=.0390 and .0457), but the interaction tests are not. Psmb8 interaction is significant within this four-test exploratory family; it reflects astrocyte response to conditioned medium, not direct microglial CB2 signaling or time interaction. Effect size unsigned and sample-level data were not retrieved. No new biological replication.

DE: Ein expliziter Aktivierung-mal-Behandlungseffekt für Psmb8 bleibt in dieser begrenzten Familie nach Korrektur bestehen. Zwei direkte Mikroglia-Endpunkte zeigen keine signifikante Interaktion trotz signifikanter Paarvergleiche. EN: This is stronger evidence for endpoint-specific context dependence of an agonist intervention, with receptor specificity not established. No causal triple interaction or discovery claim. 
[Python](mol-ecs-001-sobue-interaction-audit.py) · [JSON](mol-ecs-001-sobue-interaction-results.json).
