# GSE139192 — ECS receptor RNA detection in different microglia environments
2026-12-03. Exploratory secondary analysis, not a novelty or receptor-function claim.

Source: [GEO GSE139192](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE139192), [original study](https://pmc.ncbi.nlm.nih.gov/articles/PMC6911218/). The bulk matrix contains 30 sample columns from a single named human iPSC line: six precursor samples and six each for in-vivo transplanted or in-vitro differentiated microglia at 10 and 60 days. Count column labels matched the sample titles in GEO SOFT after deterministic renaming. No replicate pairing assumed. [Plan](gse139192-environment-screen-plan.md) committed before target inspection.

| Group | GPR55 positive counts | Median GPR55 CPM | CNR2 positive counts | Both positive in same bulk sample |
|---|---:|---:|---:|---:|
| Precursors | 2/6 | 0 | 6/6 | 2/6 |
| In vitro 10d | 0/6 | 0 | 6/6 | 0/6 |
| In vivo 10d | 1/6 | 0 | 6/6 | 1/6 |
| In vitro 60d | 3/6 | 0.015 | 6/6 | 3/6 |
| In vivo 60d | 6/6 | 0.675 | 5/6 | 5/6 |

CPM denominator is the sum of all count rows. Both genes may be detected in the same bulk sample without being expressed in the same cell. The original study already demonstrates environment-dependent microglial transcriptomic maturation; the exact ECS-target pattern has not undergone a systematic novelty review. Single iPSC line, small groups, host environment, transplantation selection, cell preparation and library differences prevent causal attribution or generalization. Zero counts do not establish biological absence. No PGE2, receptor protein or activity measured.

## Reproduce
[Code](gse139192_environment_screen.py), [aggregate results](gse139192-environment-results.json). Input files from https://ftp.ncbi.nlm.nih.gov/geo/series/GSE139nnn/GSE139192/:
- suppl/GSE139192_All_samples_all_counts.txt.gz → counts.gz
- soft/GSE139192_family.soft.gz → family.gz

Verify checksums in JSON; run `python3 gse139192_environment_screen.py /path/to/files`. Python standard library only. Previous [model screening](gse178846-model-screen-report.md).

Decision: prioritize matched model-selection studies, including orthogonal receptor-expression measurements. The 60d pattern is a targeted candidate observation, not a validated new biological effect.
