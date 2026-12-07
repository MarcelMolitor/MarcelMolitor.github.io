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

## DESeq2 results — completed 2026-12-07

The GitHub Actions run completed successfully. DESeq2 analysed 22,994 genes across four separately fitted contrasts (APOE-ASO vs vehicle and TREM2-ASO vs vehicle at 1 and 4 weeks), using the 24 human-mapped samples (n=4/group/time). Benjamini–Hochberg adjusted p-values were calculated across all tested genes within each contrast. The predeclared marker panel contains 47 genes represented in the filtered matrix; 77 marker-by-contrast rows had padj < 0.05 across the four contrasts.

### ECS-specific results

| Gene | APOE 1w log2FC (FDR) | TREM2 1w log2FC (FDR) | APOE 4w log2FC (FDR) | TREM2 4w log2FC (FDR) |
|---|---:|---:|---:|---:|
| GPR18 | +0.10 (ns) | +0.72 (ns) | +1.00 (0.043) | +1.02 (0.021) |
| FAAH | +0.31 (ns) | +1.42 (0.018) | -0.12 (ns) | +0.52 (ns) |
| CNR2 | +2.42 (ns) | -1.91 (ns) | +0.15 (ns) | -1.46 (ns) |
| GPR55 | +2.19 (ns) | -1.40 (ns) | +1.19 (ns) | -1.18 (ns) |
| DAGLA | +1.91 (ns) | -0.34 (ns) | +1.30 (ns) | +0.78 (ns) |

ns = adjusted p-value >= 0.05 or not estimable. CNR2 and GPR55 are very low-abundance in this matrix and have large standard errors; their non-significant results do not establish absence of biological involvement.

### Lysosomal and microglial marker pattern

- TFEB and TFE3 RNA were significantly higher in all four contrasts (TFEB log2FC approximately +0.79 to +1.05; TFE3 approximately +1.06 to +1.35).
- LAMP1 was higher in all four contrasts (approximately +1.39 to +1.62), while LAMP2 was lower in all four (approximately -1.71 to -2.81).
- Multiple lysosomal genes were lower, including ATP6V1B2, ATP6V0D1, CTSB, CTSS and HEXB in several or all contrasts.
- The pattern is therefore **discordant**, not a uniform lysosomal activation signature. TFEB/TFE3 transcript abundance alone does not demonstrate TFEB/TFE3 nuclear localization or transcriptional activity; RNA counts do not measure lysosomal acidification, proteolysis or flux.
- GPR18 is the only highlighted ECS receptor with FDR-significant upregulation in both 4-week ASO contrasts. It was not significant at 1 week. This temporal pattern is a candidate observation, not evidence that GPR18 causes lysosomal changes.

### Updated interpretation

The earlier descriptive impression that higher GPR18, TFEB and TFE3 means implied a coordinated lysosomal response is too strong. DESeq2 supports a more specific interpretation: a delayed GPR18 RNA increase occurs alongside a mixed lysosomal and microglial-state transcriptional response. The study does not test GPR18 perturbation, and its APOE/TREM2 ASO interventions can have broader transcriptional effects. No causal ECS–lysosome link is established.

### Dataset provenance and design checks

GEO describes 24 samples from FACS-sorted CD11b+/human-CD45+ xenotransplanted human microglia in App-NL-G-F mice, with six groups and four mice per group. The study uses human embryonic-stem-cell-derived microglia in a mouse brain environment; it is not a patient-derived human AD cohort. See the [GEO record](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE219284) and the associated 2024 paper (PMID 38654375). The paper reports the intended APOE/TREM2 ASO target knockdown and transcriptional changes in this xenograft model; our secondary analysis asks a separate marker-focused question.

### Reproducible outputs

GitHub Actions artifact: GSE219284-human-microglia-marker-audit (90-day retention), including raw human-only count matrix, sample metadata, all-gene DESeq2 results, four marker tables and R session information. The workflow is available at https://github.com/MarcelMolitor/MarcelMolitor.github.io/actions/workflows/gse219284-human-audit.yml.

The next validation step is an independent dataset and a formal stimulus/time interaction analysis where sample-level design supports it. A mechanistic claim would require direct GPR18 perturbation and functional lysosomal assays.
