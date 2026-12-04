# GPR55 polar contact local validation — 2026-12-04

Source: [workflow 47409866941](https://github.com/MarcelMolitor/marcelmolitor.github.io/actions/runs/47409866941), job 145310174759. All 27 residue records matched. Values extracted from executed log; input hashes preserved in [JSON](gpr55-y101-validation-result-2026-12-04.json).

| PDB | Y101 Q | S277 Q | N278 Q | N278 residue inclusion |
|---|---:|---:|---:|---:|
| 9TC7 | 0.586 | 0.592 | 0.643 | 1.0000 |
| 9TC8 | 0.593 | 0.594 | 0.596 | 0.7500 |
| 9IYA | 0.392 | 0.49 | 0.34 | 0.5000 |
| 9TC9 | 0.582 | 0.609 | 0.63 | 1.0000 |
| 9GE2 | 0.651 | 0.649 | 0.634 | 0.8750 |
| 9GE3 | 0.535 | 0.53 | 0.533 | 0.8750 |
| 8ZX4 | 0.623 | 0.616 | 0.561 | 0.7500 |
| 8ZX5 | 0.464 | 0.527 | 0.235 | 0.5000 |
| 9IY8 | 0.46 | 0.337 | 0.19 | 0.5000 |

8ZX5 and 9IY8 have the two lowest N278 Q-scores of the nine entries (0.235 and 0.190), both with residue inclusion 0.50. The 9IY8 validation record additionally flags N278 as flippable-sidechain=1. These findings support caution when interpreting the unusual Y101–N278 distances, but do not establish that the distances are artifacts, nor explain their cause. 9IYA also has low N278 support (Q=0.340, inclusion=0.50). No universal quality cutoff, exclusion, new threshold or causal claim is proposed. Q-score is a residue-level map-model fit measure, not a probability or atom-specific validation. Next: verify atom identities and geometry and inspect local density. Same development models; no independent biological validation.
