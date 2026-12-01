# EXT-01 — Additional GPR55 structure coordinate audit
2026-12-01 · AI-assisted secondary analysis · Not peer reviewed.

Biopython MMCIF2Dict and NumPy were used on two supplied mmCIF files. Mapping from _struct_ref_seq to Q9Y2T6: 8ZX5 chain R offset 0; 9IYA chain A offset +6 (label_seq_id). Model 1, positive occupancy, heavy atoms only, single ligand instance (label chain E), no alternate conformers among selected atoms. Minimum Euclidean distances; D = Arg253 minus Glu98.

| PDB | Ligand code | Glu98 Å | Arg253 Å | D Å | Closest pairs |
|---|---|---:|---:|---:|---|
| 8ZX5 | A1D9D | 3.974630 | 7.028196 | 3.053566 | O/CL22; CB/C13 |
| 9IYA | A1L3E | 2.668399 | 6.949605 | 4.281206 | CB/C20; NH1/C10 |

8ZX5 Arg253 has only 5 of 11 expected heavy atoms: CG, CD, NE, CZ, NH1, NH2 absent. Its observed distance is an upper bound on the minimum for a hypothetical complete side chain at fixed observed coordinates. Exclude from complete-residue interpretation. 9IYA has all 9 Glu98 and 11 Arg253 heavy atoms; both structures have complete Glu98. Ligand heavy atoms: 30 and 34 respectively. The 9IYA positive sign is a new descriptive observation, not a validated pharmacological classification. No independent pharmacology labels or independent study-level replication established. The completeness gate is applied after inspection; report this transparently.

SHA-256:
- 8ZX5: 7ae85993d3b5edba5e2fd2a00497ed9ca43e71c3bf0ba15c3523608427f8960d
- 9IYA: d51dab48ea6ece286ac13ce905b17f775d7f7ee52c6bcba2120299ce1c381e69

Sources: https://www.rcsb.org/structure/8ZX5 and https://www.rcsb.org/structure/9IYA (coordinate identifiers).

Deutsch: 9IYA zeigt einen positiven Differenzindex von 4,281 Å bei vollständigen untersuchten Resten. 8ZX5 ist wegen sechs fehlender Arg253-Seitenkettenatome nur eingeschränkt auswertbar. Keine unabhängige pharmakologische Validierung.
