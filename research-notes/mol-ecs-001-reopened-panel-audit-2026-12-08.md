# MOL-ECS-001 — Reopened research: consolidated panel audit

2026-12-08 | Exploratory secondary analysis, not peer-reviewed.

## Scope and reproducibility

GSE173337, https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE173337. Seven existing panel CSV files (TRIF_MyD88, TBK1_Interferon, JAK_STAT_USP18, ISGylierung, PARP_DTX3L, STAT1_STAT6, Mikroglia_Zustandsmarker) were joined by versioned Ensembl gene ID to the existing CpG_Poly_Kontrasttests table (14,668 rows). The stored batch_effect, norm_effect, batch_q and norm_q values were compared; maximum absolute discrepancy 4.45e-16. This verifies consistency of derived tables, not the original statistical model or sample metadata. Robust here means q<0.05 in both processing variants and concordant contrast sign.

| Panel | Rows | Robust |
|---|---:|---:|
| TRIF/MyD88 | 8 | 2 |
| TBK1/interferon | 24 | 11 |
| JAK-STAT/USP18 | 21 | 6 |
| ISGylation | 15 | 8 |
| PARP/DTX3L | 20 | 6 |
| STAT1/STAT6 | 23 | 6 |
| Microglial state markers | 21 | 1 |
| Deduplicated union | 100 | 22 |

132 panel rows, 100 distinct versioned IDs, 22 robust IDs (21 positive, one negative). The 397 robust contrasts in the complete matrix include these candidates. No new independent significance test or biological replication was performed. Panel selection is exploratory and overlapping.

## Candidate results

Gene, normalized log2-transformed contrast, normalized q, batch q (rounded):

```csv
gene,contrast,norm_q,batch_q
Irf7,3.406404,0.000036,0.012056
Trim25,1.674997,0.000150,0.000938
Ifit1,4.094338,0.000739,0.000388
Ube2l6,3.395415,0.001623,0.000257
Parp14,2.354768,0.002793,0.000938
Ifit3,4.300064,0.003160,0.001937
Parp10,1.622894,0.004793,0.001289
Mx1,4.268720,0.005149,0.001214
Ifih1,2.697617,0.013671,0.005962
Parp12,2.519718,0.014404,0.022938
Oas1a,2.512938,0.016271,0.018452
Tyk2,0.839235,0.016411,0.009540
Usp18,3.439510,0.019603,0.016762
Tbk1,1.276673,0.020673,0.006009
Isg15,4.297089,0.022496,0.002857
Parp11,1.734130,0.023501,0.007200
Ifnar2,0.960479,0.026369,0.009901
Cx3cr1,-3.829940,0.027462,0.001611
Tnf,3.423194,0.027787,0.003002
Dtx3l,2.161265,0.029491,0.002784
Socs3,1.960741,0.038044,0.000826
Parp9,2.067236,0.049556,0.014724
```

## Interpretation / Einordnung

The transcriptional snapshot cannot establish temporal feedback, protein phosphorylation, ISGylation, ADP-ribosylation or receptor causality. Both matrices originate from the same experiment. The reopened phase prioritizes a direct controlled intervention-by-time contrast and independent replication rather than additional overlapping panels. The previously documented phase closure is historical; evidence remains partially supported.

Deutsch: Sieben Genpanels wurden mit der vollständigen Kontrastmatrix abgeglichen. Von 132 Einträgen verbleiben 100 eindeutige Geneinträge, davon 22 mit übereinstimmender Effektrichtung und FDR unter 5 % in beiden Verarbeitungsvarianten. CX3CR1 ist der einzige negative Kontrast unter diesen 22. Keine unabhängige Replikation, kein Nachweis der Interventionsdauer. Die Forschungsphase wurde auf Wunsch wieder aufgenommen.
