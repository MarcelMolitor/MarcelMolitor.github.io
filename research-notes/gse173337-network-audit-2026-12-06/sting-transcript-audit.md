# cGAS–STING-associated transcript panel — 2026-12-06

Exploratory GSE173337 secondary analysis. Recomputed (KO−WT)_CpG minus (KO−WT)_PolyIC mean contrasts in batch-corrected and log2(normalized count+1) matrices (27 total samples across four stimuli). All panel contrasts matched the existing genome-wide table using numpy.allclose. Previously calculated genome-wide BH q-values were reused; no new significance tests. Mouse cGAS is annotated Mb21d1 and STING Tmem173 in these files.

| Symbol | Corrected contrast | Log2 contrast | Corrected q | Log2 q | Zero counts |
|---|---:|---:|---:|---:|---:|
| Irf3 | -0.1214 | -0.1710 | 0.6185 | 0.8463 | 0 |
| Tbk1 | 0.8421 | 1.2767 | 0.0097 | 0.0333 | 0 |
| Tmem173 | 0.0846 | 0.1141 | 0.7899 | 0.9553 | 0 |
| Irf7 | 2.4747 | 3.4064 | 0.0193 | 0.0001 | 0 |
| Mb21d1 | 1.1562 | 1.7065 | 0.0273 | 0.0978 | 0 |
| Ikbke | 0.5524 | 1.0946 | 0.1053 | 0.3485 | 0 |
| Ifnb1 | 0.0269 | 0.3162 | 0.9881 | 0.9654 | 12 |
| Trex1 | 1.9074 | 2.4270 | 0.0020 | 0.0262 | 0 |
| Il18bp | 1.9196 | 3.0421 | 0.0046 | 0.0420 | 0 |
| Ifi204 | 1.4077 | 2.0589 | 0.0079 | 0.0274 | 0 |

Five of ten selected transcripts have q<0.05 in both representations of the same experiment. Tbk1, Trex1, Ifi204, Irf7 and Il18bp are candidates for follow-up. Neither Tmem173 nor Irf3 meets this threshold. CpG and Poly(I:C) contrasts cannot identify cGAS–STING activation; TBK1 is shared by other innate immune pathways. No phosphorylation, cGAMP, protein or functional measurements. Post-selected panel, no independent replication, no pathway-level inference. The two representations are not independent. Source: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE173337.

Deutsch: Fünf ausgewählte Transkripte erfüllen in beiden Aufbereitungen desselben Experiments die bestehende FDR-Schwelle. Eine Aktivierung von cGAS–STING ist nicht belegt. Vollständiges Reproduzierbarkeitsarchiv steht aus.
