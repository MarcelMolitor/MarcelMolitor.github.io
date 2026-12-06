# Selected pathway concordance audit — 2026-12-06

New local descriptive overrepresentation analysis of MOLITOR_GSE173337_genomewide.csv. Restrict to protein-coding entries with nonmissing symbol and both q-values, exclude all duplicated symbols. Background N=15874; K=241 hits (both q<0.05 and concordant effect signs). This stricter filtering differs from the previous 242 protein-coding rows. Reuse five gene lists from prior local GO scripts (reported MSigDB 2026.2.Mm; not freshly verified against database) plus manually selected ECS panel. Hypergeometric upper-tail comparison; BH across six panels.

| Panel | Matched | Hits | Expected | Fold | p | BH q |
|---|---:|---:|---:|---:|---:|---:|
| GO:0007042 | 17 | 0 | .258095 | 0 | 1 | 1 |
| GO:0033179 | 11 | 0 | .167003 | 0 | 1 | 1 |
| GO:1902774 | 21 | 0 | .318823 | 0 | 1 | 1 |
| GO:0008333 | 63 | 2 | .956470 | 2.091023 | .2480583 | .4961166 |
| GO:0034340 | 78 | 13 | 1.184201 | 10.977870 | 1.515646e-10 | 9.093875e-10 |
| ECS_core_manual | 14 | 1 | .212549 | 4.704801 | .1928673 | .4961166 |

GO:0034340 hits: Adar Ifih1 Ifnar2 Irf7 Isg15 Nlrc5 Oas1a Sp100 Tbk1 Trex1 Trim56 Tyk2 Usp18. GO:0008333 hits: Chmp4b Dtx3l. ECS manual panel: Cnr1 Cnr2 Gpr55 Gpr18 Gpr119 Faah Faah2 Mgll Dagla Daglb Napepld Abhd4 Abhd6 Abhd12 Naaa Trpv1 Ppara Pparg. Gpr18 alone qualifies (q=.006708 and .027035). Missing symbols Faah2 Gpr119 Ppara Trpv1 are not evidence of biological absence.

Selected panels reuse previous research choices; not a comprehensive or confirmatory GO scan. Hypergeometric null assumes exchangeable gene hits and does not preserve intergene dependence. BH correction covers only these six tests, not the broader research program. Two matrices represent one experiment; no independent replication, causal or pathway activation claim. Next: sample-level gene-set testing with a fixed set definition and independent validation. No new gene-level expression inference.
