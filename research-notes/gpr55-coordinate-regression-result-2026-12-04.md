# GPR55 coordinate regression — 2026-12-04

Executed GitHub Actions run [47404043113](https://github.com/MarcelMolitor/marcelmolitor.github.io/actions/runs/47404043113), job 145289738634, commit 9ebdc33fede4fd71b758cddcf5053d5ac09e7c4a. Results transcribed from the JSON printed in the successful job log.

All nine development structures and all 18 C-alpha distances matched the archived reference values within 1e-6 Å. Maximum absolute numerical error: 1.7763568394002505e-15 Å (floating-point rounding scale, not physical measurement accuracy).

| PDB | Author chain | Label chain | M274–F239 (Å) | R119–Y288 (Å) | Chain selection |
|---|---|---|---:|---:|---|
| 9TC7 | A | D | 10.20983 | 14.90098 | archived chain |
| 9TC8 | A | A | 10.22160 | 14.73943 | archived chain |
| 9IYA | A | A | 10.27163 | 14.62234 | unique accession mapping, provisional |
| 9TC9 | R | E | 9.07994 | 13.01641 | archived chain |
| 9GE2 | R | E | 8.80566 | 12.21328 | archived chain |
| 9GE3 | R | E | 9.03857 | 12.45947 | archived chain |
| 8ZX4 | R | D | 8.75268 | 12.35579 | archived chain |
| 8ZX5 | R | D | 9.09047 | 13.38136 | unique accession mapping, provisional |
| 9IY8 | R | C | 9.02836 | 12.25861 | unique accession mapping, provisional |

## Limitations
Same nine development structures, not independent test data. Three chains (9IYA, 8ZX5, 9IY8) selected by unique accession mapping remain provisional. All source sequence mappings require review. No new biological findings or independent validation claimed. The initial workflow failed because dictionary keys rather than numeric values were compared; the correction did not change thresholds or reference values.

Full machine-readable report: [JSON](gpr55-coordinate-regression-result-2026-12-04.json), transcribed from job log, including input hashes.
