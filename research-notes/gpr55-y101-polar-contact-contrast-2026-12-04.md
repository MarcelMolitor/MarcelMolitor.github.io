# GPR55 Y101 polar-distance contrast — 2026-12-04

Exploratory post-hoc analysis of [archived benchmark](publication-data/gpr55_activation_benchmark.csv). Contrast D = archived Y101–N278 polar distance minus archived Y101–S277 polar distance, in Å. Positive means S277 is closer according to these archived distance definitions; negative means N278 is closer. This does not establish a hydrogen bond or contact switching.

| PDB | Y101–S277 Å | Y101–N278 Å | D Å |
|---|---:|---:|---:|
| 9TC7 | 2.72760 | 5.55432 | 2.82672 |
| 9TC8 | 3.36071 | 5.71961 | 2.35890 |
| 9IYA | 3.42719 | 4.80550 | 1.37831 |
| 9TC9 | 7.03151 | 3.07842 | -3.95309 |
| 9GE2 | 6.69237 | 2.56550 | -4.12687 |
| 9GE3 | 7.12738 | 2.35972 | -4.76766 |
| 8ZX4 | 7.18395 | 2.82579 | -4.35816 |
| 8ZX5 | 6.65931 | 6.11184 | -0.54748 |
| 9IY8 | 4.08185 | 4.29084 | 0.20899 |

Signed separation gap (minimum inactive reference D minus maximum comparison D): 1.169321 Å. Existing groups: first three inactive reference, remaining six comparison. No threshold fitting or external validation. This is a new derived contrast of existing measurements, not new coordinate measurements. Polar atom definitions, donor/acceptor identity, angle, local model quality and construct context require verification before mechanistic interpretation. Frozen primary markers unchanged. Shared experimental provenance and small sample preclude independent statistical inference.

Deutsch: Der relative Abstand zu S277 gegenüber N278 ist ein explorativer geometrischer Kontrast. Eine tatsächliche Umlagerung von Wasserstoffbrücken ist damit nicht bewiesen.

## Literature reconciliation — 2026-12-04

The proposed Y101–S277/N278 interaction switch is already described in [Molecular insights into GPR55 modulation reveal an atypical activation mechanism and glycosylation-dependent efficacy regulation](https://doi.org/10.1038/s41467-026-78538-1), particularly Figure 4a. The authors report loss of the Y101–S277 interaction and formation of a Y101–N278 hydrogen bond during activation in their structural comparison, supported by additional functional experiments. Therefore the proposed molecular mechanism must not be presented as a new MOLITOR discovery. The numerical contrast remains an exploratory secondary analysis of nine existing models, partly derived from that same study. It is not independent confirmation. The novelty of the exact contrast definition has not been established.

The 8ZX5 and 9IY8 comparison entries are useful exceptions to examine: their relative contrasts are much closer to zero than the other four comparison entries, and 9IY8 has a positive contrast. The sign of D alone therefore does not perfectly distinguish the groups. No new threshold is fitted. Future work should inspect atom-specific distances and local model quality in these two structures before proposing a mechanism.

Deutsch: Der molekulare Kontaktwechsel ist bereits publiziert. Unsere Abstandsmetrik ist eine ergänzende deskriptive Auswertung; eine unabhängige Bestätigung oder Neuheit ist nicht nachgewiesen.
