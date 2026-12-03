# ECS microglia model suitability: independent GSE221013 time-profile analysis

2026-12-03 · Exploratory secondary analysis, not independent replication of the earlier R848/LPS contrast and not a novelty claim.

## Dataset and scope
[Original publication](https://doi.org/10.1038/s41467-023-42096-7), [GSE221013](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE221013). Downloaded original per-sample count files and GEO SOFT family metadata. Human iPSC-derived microglia-like cells comprise one named line, with four replicate-labelled samples at each time point. Mouse primary cells have three replicate-labelled samples per time. Untreated 0h is the available reference; treatment and time cannot be disentangled from the design. No donor pairing assumed. [Plan](gse221013-time-profile-plan.md) was committed before target expression inspection.

## Observations
Group median counts per million (all count rows as denominator):

| Model | Gene | 0h | LPS 4h | LPS 24h |
|---|---|---:|---:|---:|
| Human iMGL | GPR55 | 0 | 0 | 0 |
| Human iMGL | CNR2 | 0.788 | 0.368 | 0.312 |
| Human iMGL | PTGS2 | 5.242 | 80.080 | 15.252 |
| Mouse primary | Gpr55 | 0 | 0.042 | 1.549 |
| Mouse primary | Cnr2 | 45.707 | 0 | 4.120 |
| Mouse primary | Ptgs2 | 3.625 | 385.784 | 2055.897 |

GPR55 had a matched gene row but zero reported counts in **all 12 human iMGL samples**. This contrasts descriptively with positive estimated counts in 334/398 samples of the independent human enriched microglia dataset GSE249315. The datasets differ in cell source, culture, pipeline and experimental design; do not infer a universal primary-versus-iPSC effect, biological absence or lack of protein. This particular iMGL model may be unsuitable for testing the GPR55 component without orthogonal expression and receptor-function confirmation.

PTGS2 profiles differed descriptively from CNR2 profiles; neither RNA correlation nor transcriptional abundance establishes PGE2 secretion. The original study already investigated model/species-specific metabolic responses, so these targeted observations are not presented as a new discovery. A targeted literature search did not establish whether the exact GPR55 count comparison has already been published.

## Reproduction
[Code](gse221013_time_profile.py) · [Full aggregate JSON, including seven target genes and input checksums](gse221013-time-profile-results.json). Download:
- raw.tar: https://ftp.ncbi.nlm.nih.gov/geo/series/GSE221nnn/GSE221013/suppl/GSE221013_RAW.tar
- family.soft.gz: https://ftp.ncbi.nlm.nih.gov/geo/series/GSE221nnn/GSE221013/soft/GSE221013_family.soft.gz

Run `python3 gse221013_time_profile.py /path/to/files > time-profile.json` using Python 3 standard library. No raw human data copied to GitHub.

## Decision
Screen independent human iPSC-microglia protocols for GPR55 detection before selecting a model for follow-up. Do not treat zero read counts as confirmed absence. Do not use mouse versus human differences as a pure species effect, given differing cell preparations. No inference testing or causal claims.
