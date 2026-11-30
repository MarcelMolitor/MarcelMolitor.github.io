# BIO-010 — Structure metadata audit

2026-11-30. RCSB metadata review; no coordinate measurements.

| PDB | Receptor | label chain | author chain | Metadata |
|---|---|---|---|---|
| 5U09 | CB1 | A | A | CB1/GlgA fusion, one reported mutation |
| 6KPG | CB1 | D | R | Three reported mutations |
| 5ZTY | CB2 | pending | pending | Antagonist-bound |
| 6KPF | CB2 | D | R | Zero reported mutations |

Sources: https://www.rcsb.org/structure/5U09 ; https://rcsb.org/structure/6KPG ; https://www.rcsb.org/structure/5ZTY ; https://www.rcsb.org/structure/6KPF .

Reported mutation counts are metadata, not independently verified residue-level assignments. Chain identifiers alone are insufficient to exclude fusion segments. Use residue-level UniProt mapping and observed heavy-atom coverage, preserving label/auth numbering and insertion codes.

Coordinate retrieval attempted for 5ZTY via https://files.rcsb.org/download/5ZTY.cif ; failed with DNS resolution error in execution environment. No file obtained, no checksum or coordinate distances calculated. Next: acquire original mmCIF files in a network-enabled environment or via user upload; verify mappings before analysis.
