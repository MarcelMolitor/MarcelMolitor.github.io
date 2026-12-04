# GPR55 construct sequence audit — 2026-12-04

Source: successful [workflow 47406659158](https://github.com/MarcelMolitor/marcelmolitor.github.io/actions/runs/47406659158), job 145298926345, commit a9134a60accd909a5e2a69090d2eba10630e0c5f. Values extracted from executed JSON output.

| PDB | Identical/mapped positions | Sequence differences | Unmapped reference | Unmapped construct |
|---|---:|---|---:|---:|
| 9TC7 | 302/303 | S108K | 16 | 438 |
| 9TC8 | 302/303 | S108K | 16 | 438 |
| 9IYA | 285/290 | G44V, F110W, I138A, S227T, C287I | 29 | 122 |
| 9TC9 | 318/319 | N171Q | 0 | 331 |
| 9GE2 | 319/319 | None | 0 | 331 |
| 9GE3 | 319/319 | None | 0 | 331 |
| 8ZX4 | 296/297 | C287V | 22 | 0 |
| 8ZX5 | 318/319 | C287V | 0 | 0 |
| 9IY8 | 317/318 | I112R | 1 | 0 |

All nine coordinate regressions passed. None of the four descriptor positions differs from the canonical residue. The inactive reference group (9TC7, 9TC8, 9IYA) all contains sequence differences; 9TC7 and 9TC8 share S108K. 9IYA contains C287I next to descriptor Y288; comparison entries 8ZX4 and 8ZX5 contain C287V. Thus construct context is a potential confounder, not evidence that these substitutions cause the measured separation. 9GE2 and 9GE3 match all 319 canonical positions, but have additional unmapped polymer positions and are not necessarily unmodified native receptor preparations. Unmapped positions are not proof of absent coordinates, deletions or artificial origin. The declared linear mmCIF alignment was used, not an independently optimized alignment.

No new independent validation; thresholds unchanged. Next analysis: compare local geometry around positions 108, 287 and descriptor residues, and review primary experimental construct descriptions before causal interpretation.

Deutsch: Sequenzabweichungen sind ein möglicher Störfaktor; insbesondere C287I/C287V direkt neben Y288. Keine kausale Aussage.
