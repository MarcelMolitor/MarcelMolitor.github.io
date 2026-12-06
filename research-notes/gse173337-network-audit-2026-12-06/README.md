# MOLITOR Research — CB2 genotype-associated GPR55/GPR65 transcriptional networks

**Status:** exploratory secondary-analysis record, 2026-12-06. Not peer reviewed. Independent replication pending.

## Data and methods
Source: [GEO GSE173337](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE173337). Two representations of the same experiment: batch-corrected expression and log2(normalized count + 1). Balanced analysis uses 24 samples, three per genotype/stimulus cell. Expression is centered within each cell before calculating Pearson correlations by genotype. Delta = r(WT) − r(KO). Partial correlations additionally residualize both anchor and target against the other receptor within genotype. The two representations are equally weighted, not independent replications.

## Key results
| Target | Partial GPR55 delta | Rank / 15,623 | Partial GPR65 delta |
|---|---:|---:|---:|
| Atp6v0e2 | -1.486838 | 3 | 0.068723 |
| Ctsd | -1.135065 | 176 | 0.201141 |
| Ctsz | -1.125927 | 184 | 0.530550 |
| Rab7 | -1.100446 | 220 | -0.679990 |
| Ctsc | -0.814013 | 954 | 0.271218 |
| Npc2 | -0.554914 | 2451 | 0.402399 |

Atp6v0e2 partial correlations: corrected WT -0.739834, KO +0.705873; log2 WT -0.798606, KO +0.729361. This is a descriptive candidate, not an independently validated association.

Earlier global permutation analysis (15,743 targets, 4,999 within-cell permutations of the anchor) found 57.6193% negative differences versus null median 50.0667%; empirical p=0.0022, MinP-adjusted p=0.0108 across eight exploratory metrics. The null is absence of within-cell anchor association, **not** equality of genotype-specific correlations. The previously selected individual genes did not pass the genome-wide maximum-statistic comparison. The partial analysis above has no new significance tests.

## Interpretation and limitations
The candidate pattern motivates follow-up of vesicle transport and V-ATPase genes, but does not demonstrate receptor regulation, lysosomal acidification, causal CB2 effects on coexpression, or molecular interaction. Low Gpr55 counts, small groups, transformation dependence, post-selection and reuse of the same experiment limit inference. The prior cathepsin matched-module comparison and selected lysosomal GO tests did not establish pathway specificity.

## Reproducibility status
This initial record transcribes selected values checked against the local output tables MOLITOR_GPR55_GPR65_partial.csv and MOLITOR_GPR55_global_statistics.csv. Full matrices, mapping, code, permutation outputs and environment manifest are not yet archived here. No claim of an independently reproduced result is made.

## Next steps
1. Archive scripts, input provenance, gene mapping and output checksums.
2. Test the complete V-ATPase family without selecting targets by their observed ranks.
3. Evaluate a null model for equal genotype-specific correlations and seek independent replication.
4. Only then prepare a versioned archival release.

## Kurzfassung (Deutsch)
Explorative Sekundäranalyse: Atp6v0e2 erreicht nach statistischer Kontrolle von Gpr65 Rang 3 von 15.623 Zielgenen im Gpr55-Netzwerk. Die Rangposition ist kein Signifikanznachweis. Ein globales Permutationssignal wurde unter einer Nullhypothese fehlender gruppeninterner Koexpression beobachtet; direkte Genotypabhängigkeit und lysosomale Spezifität sind nicht nachgewiesen. Unabhängige Validierung und vollständige Archivierung stehen aus.
