# GPR55 archived-table threshold check — 2026-12-04

This audit recalculates the fixed threshold classifications using the repository's existing publication-data/gpr55_activation_benchmark.csv, not raw coordinates or density maps. The first three entries (9TC7, 9TC8, 9IYA) are the reference inactive group used in the existing report; the other six form the comparison group. Thresholds were selected after exploratory analysis of these same structures, so the results are descriptive in-sample checks, not independent validation.

| PDB | M274–F239 Cα (Å) | R119–Y288 Cα (Å) | Equal-weight mean (Å) |
|---|---:|---:|---:|
| 9TC7 | 10.2098 | 14.9010 | 12.5554 |
| 9TC8 | 10.2216 | 14.7394 | 12.4805 |
| 9IYA | 10.2716 | 14.6223 | 12.4470 |
| 9TC9 | 9.0799 | 13.0164 | 11.0482 |
| 9GE2 | 8.8057 | 12.2133 | 10.5095 |
| 9GE3 | 9.0386 | 12.4595 | 10.7490 |
| 8ZX4 | 8.7527 | 12.3558 | 10.5542 |
| 8ZX5 | 9.0905 | 13.3814 | 11.2359 |
| 9IY8 | 9.0284 | 12.2586 | 10.6435 |

| Rule (above threshold = first group) | Threshold (Å) | Minimum first group | Maximum comparison group | Gap (Å) | Matching classifications |
|---|---:|---:|---:|---:|---:|
| M274–F239 | 9.65 | 10.2098 | 9.0905 | 1.1194 | 9/9 |
| R119–Y288 | 14 | 14.6223 | 13.3814 | 1.2410 | 9/9 |
| Mean | 11.84 | 12.4470 | 11.2359 | 1.2111 | 9/9 |

Limitations: no new structures, no coordinate recalculation, no independent replication, no inference of biological or clinical validity. The decimal places reflect calculation output rather than physical measurement precision. Test frozen rules unchanged on future independent structures.

Deutsch: Tabellenbasierte Nachrechnung der bereits festgelegten Grenzwerte. Keine neue Strukturmessung oder unabhängige Validierung.
