# QC-01 — Eight-structure GPR55 documentation audit
2026-12-01 · AI-assisted retrospective documentation review; not peer reviewed.

This audit consolidates existing reports, not a new coordinate calculation. The first six raw files are not currently available for a uniform atom-level recheck. Do not equate reported numerical reproduction with complete side chains.

| PDB | CCD | D (Å) | Glu98/Arg253 completeness | Disposition |
|---|---|---:|---|---|
| 9TC7 | A1JU1 | 5.785237 | Not documented | Pending completeness audit |
| 9TC8 | A1JU4 | 4.208667 | Not documented | Pending completeness audit |
| 9TC9 | A1JU1 | 5.117471 | Not documented | Pending completeness audit |
| 9GE2 | A1IKH | 4.248625 | Not documented | Pending completeness audit |
| 9GE3 | A1IKT | -3.953613 | Not documented | Pending completeness audit |
| 8ZX4 | A1D9E | -4.283244 | Not documented | Pending completeness audit |
| 8ZX5 | A1D9D | 3.053566 | 9/9; 5/11 | Incomplete, exclude from complete-residue subset |
| 9IYA | A1L3E | 4.281206 | 9/9; 11/11 | Reported complete for target residues |

## Rules for next uniform audit
Check canonical mapping to Q9Y2T6, residue identity, exact expected heavy atom names, positive occupancy, model 1, alternate locations, ligand instance ambiguity, ligand completeness against CCD, coordinate checksums and structure provenance. For Glu expect N CA C O CB CG CD OE1 OE2; for Arg expect N CA C O CB CG CD NE CZ NH1 NH2. Terminal OXT is not required for internal residues. Record failures and unknowns separately; do not impute coordinates. Keep incomplete entries visible but separate from complete-residue comparisons. Group repeated ligand codes and document study-level dependencies. These rules are retrospective for the eight known structures and prospective only for future unseen data.

## Interpretation
Six indices positive and two negative in the reported dataset, including one incomplete entry. Only one entry currently has explicit documented completeness for both target residues; six are unknown, one incomplete. No classifier performance, experimental uncertainty, or biological validation can be inferred. ML184 is a documented counterexample to a binary agonist/antagonist interpretation in the earlier report.

## Sources
- [Raw-coordinate audit](gpr55-raw-coordinate-audit.md)
- [Full row audit](gpr55-full-row-audit.md)
- [EXT-01](gpr55-external-coordinate-results.md)

Deutsch: Dokumentationsaudit, keine neue Koordinatenberechnung. Sechs Strukturen ohne explizit dokumentierte Vollständigkeitsprüfung, eine unvollständig, eine mit dokumentiert vollständigen Zielresten. Einheitliche Rohdatenprüfung bleibt offen.
