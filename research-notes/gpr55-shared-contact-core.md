# GPR55: shared ligand-proximity positions across four structures

30 November 2026 · Marcel Molitor · Exploratory secondary analysis, not peer-reviewed.

## Results

260 shared sequence-identical positions; 25 positions within 4 Å in at least one entry; six within 4 Å in all four. Minimum atom distances (Å), rounded to six decimals:

| Residue | Position | 9TC8 | 9GE2 | 9GE3 | 8ZX4 |
|---|---:|---:|---:|---:|---:|
| PHE | 102 | 3.423702 | 3.299654 | 3.580817 | 3.148554 |
| TYR | 106 | 3.355036 | 3.566765 | 3.628071 | 3.513018 |
| ILE | 156 | 3.432215 | 3.649872 | 3.84135 | 3.487429 |
| TRP | 177 | 3.290267 | 3.4199 | 2.962504 | 3.193552 |
| LEU | 185 | 3.659784 | 3.575183 | 3.715603 | 3.571587 |
| PHE | 246 | 3.966325 | 3.622338 | 3.550546 | 3.625785 |

| Threshold (Å) | Shared positions |
|---:|---:|
| 3.0 | 0 |
| 3.5 | 1 |
| 4.0 | 6 |
| 4.5 | 7 |
| 5.0 | 8 |

Trp177 alone meets the 3.5 Å threshold in all four entries. Hypothesis: these positions may contribute to a recurring ligand-binding environment. Proximity does not establish energetic importance or receptor function.

## Method

Read archived 9tc8-contact-matrix.csv and gpr55_distances.csv; rename canonical_position to uniprot_position for 9TC8, concatenate, pivot by (uniprot_position,residue) and pdb using min_distance_A, discard incomplete rows, count rows whose maximum distance across entries is <= threshold. Count union using minimum <= 4. No raw-coordinate recalculation; inputs not bundled in this note. Different ligands, preparations and coordinate uncertainties limit interpretation. These structures are not independent biological replicates.

Deutsch: Sechs gemeinsame Nahkontaktpositionen bei 4 Å; nur Trp177 bei 3,5 Å. Explorative Sekundärauswertung ohne funktionelle Validierung. Die räumliche Nähe beweist keine energetische Bedeutung.

Structure references: [9TC8](https://www.rcsb.org/structure/9TC8), [9GE2](https://www.rcsb.org/structure/9GE2), [9GE3](https://www.rcsb.org/structure/9GE3), [8ZX4](https://www.rcsb.org/structure/8ZX4).
