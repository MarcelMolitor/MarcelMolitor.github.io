# GSE90046 external validation design sensitivity — 2026-12-06

GEO series metadata confirms WT suffixes 33,35,44 and C/EBPbeta KO suffixes 32,34,39,43; A=LPS+IFNg, C=vehicle, L=LPS. Biological pairing of identical suffixes remains unverified. Source https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE90046. Reanalysis of existing 21-sample log2(CPM+1) table. Residualize all three genes against categorical design by least squares. Pearson r, conditional two-sided t tests with df=n−rank(X)−1, BH across two prespecified targets separately per model.

| Model | Target | r | df | p | q |
|---|---|---:|---:|---:|---:|
| genotype x stimulus | Nlrc5 | .521752 | 14 | .038181 | .076362 |
| genotype x stimulus | Aars1 | -.335116 | 14 | .204509 | .204509 |
| block + stimulus | Nlrc5 | .629855 | 11 | .021047 | .042093 |
| block + stimulus | Aars1 | -.386040 | 11 | .192625 | .192625 |
| block + genotype x stimulus | Nlrc5 | .608163 | 9 | .047123 | .094247 |
| block + genotype x stimulus | Aars1 | -.464125 | 9 | .150414 | .150414 |

Both prespecified directions agree across models. Neither passes the planned genotype-by-stimulus model BH threshold; NLRC5 passes only in the alternative additive block model. Model-specific q values do not correct across models. Residual independence and biological block identity unresolved; no confirmatory replication claim, no CB2-specific inference. Report all models rather than select the favorable result.