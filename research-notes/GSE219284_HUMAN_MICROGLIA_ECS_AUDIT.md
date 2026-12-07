# MOLITOR Research — GSE219284 human microglia ECS/lysosome audit

**Status:** GEO matrix and sample mapping validated; descriptive marker audit completed; DESeq2 inferential analysis pending.

## Dataset and design

GEO GSE219284, public count matrix from bulk RNA-seq of FACS-sorted human iPSC-derived microglia xenotransplanted into APP-NL-G-F mouse brain. 24 samples: vehicle, APOE-targeting ASO and TREM2-targeting ASO, each at 1 and 4 weeks, four biological mouse replicates per group. FeatureCounts used a combined GRCh38/mm10 reference. The audit explicitly retained only GRCh38-prefixed human features and excluded mouse rows.

## Reproducible sample mapping

The GEO family SOFT metadata mapped all 24 matrix columns to GSM accessions and treatment/time labels:
- vehicle 1w / 4w: n=4 each
- APOE-ASO 1w / 4w: n=4 each
- TREM2-ASO 1w / 4w: n=4 each

The full human-only raw count matrix and sample metadata are exported for DESeq2. A separate marker table contains 49 predeclared ECS, lysosomal and microglia genes. Per-sample CPM summaries are descriptive, not differential-expression tests.

## Preliminary descriptive observations

The following log2 fold changes are based on group mean CPM with a 0.5 pseudocount. **They are not DESeq2 estimates, have no p-values, and must not be called significant.**

| Gene | APOE-ASO 1w | TREM2-ASO 1w | APOE-ASO 4w | TREM2-ASO 4w |
|---|---:|---:|---:|---:|
| GPR18 | +0.43 | +0.99 | +1.21 | +1.23 |
| FAAH | +0.68 | +1.69 | +0.22 | +0.82 |
| DAGLA | +1.41 | +0.07 | +1.22 | +0.87 |
| TFEB | +1.39 | +1.39 | +0.79 | +1.07 |
| TFE3 | +1.45 | +1.68 | +0.97 | +1.33 |
| CTSB | -0.59 | -1.47 | -0.52 | -0.77 |
| CTSD | +0.44 | -0.34 | +0.24 | +0.71 |
| GPNMB | -0.90 | -1.14 | -0.64 | +0.24 |

CNR2 and GPR55 counts are very low in this matrix, so apparent changes in CPM are especially sensitive to sparse counts and should not be overinterpreted. GPR18 has higher mean CPM in both ASO arms at four weeks. TFEB/TFE3 transcripts also have higher group means in all four contrasts, while CTSB has lower group means. These patterns motivate formal testing but do not establish TFEB activity, lysosomal flux, receptor function, or causal coupling.

## Statistical analysis now being run

The pipeline uses raw integer counts from human-only GRCh38 rows, aggregates duplicate gene symbols, filters genes with fewer than 10 total counts, and fits separate DESeq2 models at 1 and 4 weeks with treatment as the factor and vehicle as reference. Four contrasts are tested: APOE-ASO vs vehicle and TREM2-ASO vs vehicle at each time. The full gene-level results and predeclared marker results will be saved with session information. FDR correction is performed by DESeq2 within each contrast.

## Interpretation and limitations

- This is an experimental xenograft model, not patient-derived microglia or a human AD donor cohort.
- Human iPSC-derived microglia are in an APP-NL-G-F mouse brain environment; host and xenograft context may affect phenotype.
- APOE/TREM2 ASOs are perturbations; this design does not isolate a natural disease association.
- The 1- and 4-week windows do not define long-term biology.
- RNA abundance is not receptor protein, ligand availability, receptor activation, TFEB nuclear localization, CLEAR activity, or lysosomal flux.
- Bulk sorted-cell RNA-seq does not resolve microglial sub-states.
- No direct ECS–lysosome mechanism can be inferred from correlated marker changes.

## Reproducibility

- GEO series: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE219284
- Human count-matrix audit: `audit_gse219284_human_microglia.py`
- DESeq2 analysis: `analyze_gse219284_deseq2.R`
- GitHub Actions: https://github.com/MarcelMolitor/MarcelMolitor.github.io/actions/workflows/gse219284-human-audit.yml
