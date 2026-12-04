# Y101 polar contrast: quality evidence gap — 2026-12-04

Archived [local validation](publication-data/gpr55_local_validation.csv) contains four primary marker residues per model (119, 239, 274, 288), not Y101, S277 or N278. The [apo density table](publication-data/gpr55_apo_density.csv) likewise lacks those three residues. Therefore existing local quality data cannot establish the reliability of the polar contrast or explain its exceptions.

| PDB | Global resolution Å | Mean Q-score of four primary marker residues | Minimum Q-score of those four |
|---|---:|---:|---:|
| 9TC7 | 2.57 | 0.6085 | 0.567 |
| 9TC8 | 2.76 | 0.6093 | 0.573 |
| 9TC9 | 2.88 | 0.6288 | 0.612 |
| 9GE2 | 2.51 | 0.6512 | 0.588 |
| 9GE3 | 2.87 | 0.5610 | 0.532 |
| 8ZX4 | 2.85 | 0.6048 | 0.547 |
| 8ZX5 | 3.03 | 0.5048 | 0.435 |
| 9IYA | 3.04 | 0.4570 | 0.357 |
| 9IY8 | 3.01 | 0.4860 | 0.251 |

8ZX5 and 9IY8 have global resolution 3.03 and 3.01 Å, respectively. Their primary-marker Q-scores are relatively low on average, but this is indirect context only, not evidence of errors at Y101/S277/N278. 9IYA also has relatively low primary-marker scores despite clear polar contrast. No causal inference or exclusion based on these summaries is justified.

Next step: retrieve residue-specific validation for positions 101, 277, 278 using confirmed author-chain and residue mapping; reproduce atom-specific distances and assess side-chain orientation. Do not equate global resolution or nearby residue quality with local contact reliability. Existing thresholds unchanged.
