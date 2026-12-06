# CB2 genotype, inflammasome-associated transcripts and Serpina genes — 2026-12-06

Exploratory secondary analysis of GSE173337. Recomputed KO-minus-WT mean expression differences for control, LPS/IFN-gamma, Poly(I:C) and CpG in both supplied matrices (27 samples total). Primary contrast: (KO-WT)_CpG minus (KO-WT)_PolyIC. The recomputed contrasts match the previous genome-wide table. Existing genome-wide BH-adjusted p-values were reused; no new tests were performed. Both matrices represent one experiment.

| Gene | Corrected contrast | Log2 contrast | Corrected q | Log2 q |
|---|---:|---:|---:|---:|
| Il18bp | 1.9196 | 3.0421 | 0.0046 | 0.0420 |
| Nlrp3 | 2.2022 | 2.8553 | 0.0509 | 0.2278 |
| Il18 | 2.1216 | 3.0836 | 0.0113 | 0.1511 |
| Il1b | 2.9904 | 4.0953 | 0.0135 | 0.1551 |
| Casp1 | 1.2166 | 1.7154 | 0.0013 | 0.0597 |
| Gsdmd | 0.9214 | 1.3347 | 0.0592 | 0.1203 |
| Pycard | -0.7110 | -1.1985 | 0.0544 | 0.1100 |

Il18bp alone among the 18 selected genes has q<0.05 in both representations. All 27 normalized counts are nonzero. Its corrected KO-WT differences are +1.2712 (control), +0.1353 (LPS), -0.4395 (PolyIC), +1.4801 (CpG). These are descriptive estimates, not separately tested contrasts.

## Serpina coverage
Six protein-coding Serpina genes were available: Serpina3n, Serpina3g, Serpina3f, Serpina3i, Serpina9, Serpina12. No canonical Serpina1 paralog was present under its annotated symbol. Serpina12 is a different gene, not evidence for Serpina1. None of the six met both q thresholds. Serpina3n was lower in KO across all four conditions in both matrices. No direct replication of the AAT/Serpina1 literature finding is possible from this table.

## Limits
Panel selected after prior analyses; small groups; six WT controls versus three KO controls; no protein, secreted cytokine, inflammasome activation, or independent replication measurements. Do not equate transcript abundance with functional activity. Data source: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE173337. Full code and input provenance archive pending.

Deutsch: Il18bp ist ein explorativer Kandidat. Eine funktionelle Inflammasomaktivierung oder Bestätigung der Serpina1-Hypothese ist nicht nachgewiesen.
