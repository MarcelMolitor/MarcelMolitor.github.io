# GPR55 S108K construct confounding — 2026-12-04

Primary literature: [Molecular insights into GPR55 modulation reveal an atypical activation mechanism and glycosylation-dependent efficacy regulation](https://doi.org/10.1038/s41467-026-78538-1). The authors describe S108(3.39)K and bRIL insertion in ICL3 as an engineered inactive-state stabilization strategy. This is previously published knowledge, not a MOLITOR discovery. PDB entries [9TC7](https://doi.org/10.2210/pdb9TC7/pdb) and [9TC8](https://doi.org/10.2210/pdb9TC8/pdb) share that publication and construct context.

Post-hoc sensitivity calculation from gpr55-construct-sequence-audit-2026-12-04.json: remove 9TC7 and 9TC8, retain 9IYA as sole inactive reference and all six comparison models.

| Descriptor | 9IYA (Å) | Maximum comparison (Å) | Gap (Å) |
|---|---:|---:|---:|
| M274_F239 | 10.271630 | 9.090468 | 1.181162 |
| R119_Y288 | 14.622335 | 13.381364 | 1.240972 |
| mean | 12.446983 | 11.235916 | 1.211067 |

Separation persists without S108K-bearing models, but the only remaining inactive reference has five mapped sequence differences, including C287I. Simultaneously excluding S108K and C287 substitutions removes all inactive reference models. No causal effect, native-receptor discrimination or independent validation can be inferred. No threshold changes. The analysis is exploratory and uses the existing development dataset. Future matched wild-type/engineered constructs under comparable ligand and coupling conditions are needed.

Deutsch: S108K ist eine bereits publizierte stabilisierende Mutation. Unsere eigene Auswertung zeigt eine verbleibende geometrische Trennung nach Ausschluss der beiden S108K-Modelle, allerdings mit nur einer inaktiven Referenzstruktur.