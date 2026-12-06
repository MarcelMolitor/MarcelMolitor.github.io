# Mitochondrial respiration and redox transcript screen — 2026-12-06

Exploratory GSE173337 secondary analysis. Seventeen selected symbols were queried against the existing unique protein-coding genome-wide table; 16 matched. Atp5f1a did not match the specified symbol filter (not evidence of biological absence). Recomputed 32 expression contrasts from the two original matrices, using 12 CpG/Poly(I:C) samples and the contrast (KO−WT)_CpG minus (KO−WT)_PolyIC. All effects matched the existing genome-wide table by numpy.allclose. Previously calculated genome-wide BH q-values were reused; no new significance tests.

| Gene | Corrected effect | Log2 effect | Corrected q | Log2 q |
|---|---:|---:|---:|---:|
| Keap1 | 1.28085 | 1.80093 | .06077 | .08027 |
| Txn2 | -.01659 | .05472 | .93959 | .91441 |
| Hmox1 | .02289 | -.09302 | .96058 | .93143 |
| Sod2 | 1.49902 | 1.99665 | .00669 | .10903 |
| Nfe2l2 | .71888 | 1.12494 | .18515 | .17662 |
| Sdha | .11018 | -.05514 | .77862 | .96416 |
| Sod1 | .07085 | .09333 | .52869 | .87595 |
| Prdx5 | .90208 | .99838 | .00695 | .21123 |
| Prdx3 | -.37131 | -.61590 | .29367 | .45446 |
| Ndufs1 | -.43890 | -.66449 | .15988 | .25581 |
| Cat | .01132 | -.05934 | .98375 | .96416 |
| Uqcrc2 | .19884 | -.03009 | .64730 | .98007 |
| Cox4i1 | .01343 | -.21848 | .96630 | .77936 |
| Gpx1 | -.96273 | -1.38544 | .08934 | .11175 |
| Txnrd2 | -.40955 | -.49187 | .48623 | .71606 |
| Gpx4 | .06091 | .20911 | .89789 | .87832 |

No gene passes q<.05 in both representations. Sod2 and Prdx5 pass only in the corrected matrix. Selected panel overlaps earlier redox screening and is not an independent experiment or curated pathway test. Transcript differences do not establish oxidative stress, NRF2 activation, respiration or causality. No independent replication. Source: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE173337.

Deutsch: 32 Kontraste aus Originalmatrizen erneut berechnet und abgeglichen. SOD2 und PRDX5 sind aufbereitungsabhängige Kandidaten; kein Gen besteht beide FDR-Schwellen.