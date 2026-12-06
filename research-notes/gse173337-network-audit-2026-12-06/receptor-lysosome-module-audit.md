# Comparative receptor lysosomal module audit — 2026-12-06

Recomputed from original GSE173337 matrices and sample manifest, 27 samples. Unique protein-coding symbols. Center within eight genotype/stimulus cells, scale by population SD, average standardized module genes and correlate with centered receptor expression. Approximate two-sided t tests with 18 df, BH across 18 tests.

Manually selected panels: literature_targets Atp6v1c1 Ctsd Cd68 Rilpl2; acidification Atp6v1a Atp6v1b2 Atp6v1c1 Atp6v1d Atp6v1e1 Atp6v1f Atp6v1g1 Atp6v1h Atp6v0a1 Atp6v0c Atp6v0d1; lysosomal_markers Lamp1 Lamp2 Ctsb Ctsd Ctsl Gba Hexa Hexb Npc1 Npc2. Atp6v0e1 excluded because not matched by unique symbol filter, not evidence of biological absence.

| Anchor | Panel | Corrected r | Log2 r | Corrected q | Log2 q |
|---|---|---:|---:|---:|---:|
| Gpr18 | targets | -.100716 | -.252519 | .864859 | .636235 |
| Gpr18 | acidification | -.370389 | -.316292 | .636235 | .636235 |
| Gpr18 | markers | .173535 | -.174836 | .759866 | .759866 |
| Gpr55 | targets | .060927 | -.013992 | .935336 | .957242 |
| Gpr55 | acidification | .278834 | .349849 | .636235 | .636235 |
| Gpr55 | markers | -.213871 | -.496049 | .730495 | .470127 |
| Cnr2 | targets | -.012813 | .050848 | .957242 | .935336 |
| Cnr2 | acidification | -.252922 | -.122304 | .636235 | .841124 |
| Cnr2 | markers | .133099 | .277758 | .841124 | .636235 |

No test passes BH q<.05. Opposite acidification correlation directions do not establish significant between-receptor differences. Exploratory selected overlapping panels, same experiment, approximate residual inference. Cnr2 transcript correlation is not a knockout effect test. No functional lysosomal measurements, causal regulation or independent replication. GSE319753 supplement remains unavailable and was not analyzed. Source: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE173337.
