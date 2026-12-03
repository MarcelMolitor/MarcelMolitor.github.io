# Independent GSE226705 microglia maturation screen
2026-12-03 · MOLITOR Research · descriptive secondary analysis.

[Prospective dataset-specific plan](gse226705-validation-plan.md) (commit c373e9064afd67811828c39dec4efa5a7e708352, before target inspection). Source: [GSE226705](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE226705), [PMID 37582369](https://pubmed.ncbi.nlm.nih.gov/37582369/). All 25 author-labelled matrix columns and one RefSeq row per target verified. Compare six in-vitro samples with three eight-week xenograft samples. Other groups exploratory.

| Group | n | GPR55 median TPM | CNR2 median TPM |
|---|---:|---:|---:|
| iMG | 6 | 0.0165 | 8.329 |
| oMG | 6 | 0.1245 | 2.7015 |
| xMG 7 days | 3 | 0.039 | 0.209 |
| xMG 12 days | 4 | 0 | 0.354 |
| xMG 3 weeks | 3 | 0 | 0.089 |
| xMG 8 weeks | 3 | 0.033 | 0 |

Primary contrast: +0.0165 TPM for GPR55; 12/18 cross-condition pairs positive, 1 tied, 5 negative. Raw count sensitivity: medians 0.5 versus 1; 11/18 pairs positive, 2 tied. All three eight-week GPR55 values are nonzero but only one to five raw counts. CNR2 declines from median 8.329 TPM to zero, with zero reported counts in all three eight-week samples. These numbers do not prove absence of expression. GPR55 is not monotonically increased across the separate time groups, and intermediate time groups have sparse or zero counts. The prespecified direction is descriptively supported, but much weaker than prior separation; no claim of robust replication or discovery.

No pooling, inference, causal claim or protein measurements. Replicate labels do not establish donor independence; model, cell composition, assay and developmental time differ from previous studies. Pairs reuse samples.

[Code](gse226705_validation.py) · [Results and SHA256](gse226705-validation-results.json).
Download the two source files GSE226705_iPSCModels_TPM.txt.gz and GSE226705_iPSCModels_raw.txt.gz from GEO and rename to tpm.gz and raw.gz. Run `python3 gse226705_validation.py /path/to/files`. Python standard library.

Original report and derived aggregate results CC BY 4.0; third-party data and code are not relicensed by this notice.
