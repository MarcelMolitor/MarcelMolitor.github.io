# GPR55 differential proximity index: discovery-set calculation

30 November 2026 · Marcel Molitor · AI-assisted exploratory analysis.

Directly recalculated from archived CSV matrices (not raw coordinates).

| PDB | Ligand code in matrix | Glu98 (Å) | Arg253 (Å) | D (Å) |
|---|---|---:|---:|---:|
| 9TC8 | not recorded in matrix | 3.208540 | 7.417207 | 4.208667 |
| 9GE2 | A1IKH | 3.311556 | 7.560182 | 4.248626 |
| 9GE3 | A1IKT | 6.728919 | 2.775306 | -3.953613 |
| 8ZX4 | A1D9E | 6.844877 | 2.561633 | -4.283244 |

Method: read archived 9tc8-contact-matrix.csv and gpr55_distances.csv using pandas; rename canonical_position to uniprot_position for 9TC8; select positions 98 and 253 (GLU and ARG), pivot by PDB and ligand label, subtract position 98 distance from position 253 distance. Round displayed values to six decimals. Ligand labels are transcribed, not independently chemically verified.

Two positive and two negative values. These are discovery structures used to motivate the metric, not independent validation. No evidence of classifier accuracy, pharmacological selectivity, or novelty. Raw-coordinate recalculation and ligand-class verification remain pending. Input matrices are not bundled in this release.

Deutsch: Direkt aus archivierten CSV-Distanzmatrizen berechnet. Zwei positive und zwei negative Werte. Keine unabhängige Validierung und keine Aussage zur pharmakologischen Selektivität.
