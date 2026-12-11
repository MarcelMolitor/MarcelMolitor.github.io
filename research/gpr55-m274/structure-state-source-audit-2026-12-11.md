# GPR55 M274 — structure state and confounding audit
2026-12-11. Technical working note; no new coordinate measurements or biological validation.

Primary sources:
- https://www.nature.com/articles/s41467-026-78538-1
- https://www.rcsb.org/structure/9TC7 : inactive, BI-6229
- https://www.rcsb.org/structure/9TC8 : inactive, BI-8310
- https://www.rcsb.org/structure/9TC9 : active G13-bound, N171Q mutant, BI-6229
- https://www.nature.com/articles/s41422-024-01046-8
- https://www.rcsb.org/structure/9IYA : antagonist ONO-9710531-bound receptor, not apo
- 9IY8 : apo G13-bound receptor, as described in the latter original publication
- https://www.nature.com/articles/s41467-025-57204-y : 9GE2 ML184 and 9GE3 LPI, both G13-bound
- https://pmc.ncbi.nlm.nih.gov/articles/PMC11701112/ : 8ZX4 LPI and 8ZX5 AM251, G13-bound

Correction: any earlier classification of 9IYA as apo is incorrect. Audit existing scripts, tables, reports and classification-dependent metrics before relying on them. Do not silently overwrite old results. The 9TC7/9TC9 same-ligand comparison controls ligand identity but not N171Q mutation, construct, glycosylation or G13 coupling. The 2026 original paper describes engineered inactive-state stabilization and mutation-dependent efficacy switching. Consequently M274 contacts cannot be attributed uniquely to activation from this pair. Existing structures are not automatically new holdout data. No claim of independent replication or novelty.

Next analysis: verify prior cohort membership and labels; calculate fixed M274 heavy-atom ligand distance thresholds 4.0/4.5/5.0 angstrom separately from receptor-only M274–F239 and R119–Y288 distances, using explicit chain/residue and atom mappings; record missing coordinates and construct differences. Apo receptor has no ligand contact metric (not zero). Keep G13 coupling and ligand presence separate. Report sensitivity to study-level clustering; distinguish within-study comparisons from independent structures. No new effect estimates were calculated here.
