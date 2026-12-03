# GSE133432 — independent follow-up to the GPR55 environment screen
2026-12-03. Exploratory descriptive secondary analysis, not a confirmed biological effect.

[Original GEO resource](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE133432), Hasselmann et al., Neuron (2019). Raw bulk count matrix, 32 samples. All matrix columns matched GEO SOFT sample titles after adding the MBJ prefix to six columns. Primary comparison specified in [plan](gse133432-environment-plan.md): same AICS-0036 source line, iMGL DPBS controls (3), xMG intraperitoneal DPBS controls (3).

| Group | GPR55 positive | Median GPR55 CPM | CNR2 positive | Median CNR2 CPM | Both positive in bulk |
|---|---:|---:|---:|---:|---:|
| iMGL DPBS | 2/3 | 0.047 | 3/3 | 3.470 | 2/3 |
| xMG DPBS | 3/3 | 0.367 | 3/3 | 0.706 | 3/3 |

The GPR55 detection pattern has the same direction as the prior [GSE139192 screen](gse139192-environment-report.md): more positive samples in the transplanted group than in vitro. It does not establish a reproducible causal effect or general biological conclusion; groups are small and low counts sensitive to technical differences. CNR2 median CPM does not increase in parallel. Both RNA signals in bulk do not establish same-cell coexpression or receptor interaction. The original studies already investigated environment-dependent transcriptional maturation.

Other model and LPS groups are reported separately in the aggregate JSON; different LPS exposure designs are not directly compared. No inference tests, receptor protein, PGE2 or pathway activity measurements. Scientific novelty of exact target patterns not established.

## Reproduction
[Python code](gse133432_environment_screen.py), [aggregate JSON including all seven target genes, metadata-defined groups and checksums](gse133432-environment-results.json). Input files:
- https://ftp.ncbi.nlm.nih.gov/geo/series/GSE133nnn/GSE133432/suppl/GSE133432_Hasselmann_2019_BulkSeqCounts.tsv.gz → counts.gz
- https://ftp.ncbi.nlm.nih.gov/geo/series/GSE133nnn/GSE133432/soft/GSE133432_family.soft.gz → family.gz

Run `python3 gse133432_environment_screen.py /path/to/files`. Standard library only. No individual human expression records published. Next: define a cross-study model suitability analysis with matched assays and orthogonal receptor expression measurements before making biological claims.
