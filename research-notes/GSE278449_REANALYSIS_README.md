# GSE278449 temporal microglia RNA-seq — reproduction package

## Verified public source

GEO Series: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE278449

The GEO record identifies this as mouse bulk RNA-seq. It lists:
- `GSE278449_WT_SgshKO_rnaseq_raw.txt.gz` (1.6 MB)
- `GSE278449_WT_SgshKO_rnaseq_tpm.txt.gz` (2.0 MB)

Use the raw file for count-based DESeq2 only after checking that values are non-negative integers and columns match the sample manifest. Do not use the TPM file as DESeq2 input.

Direct raw file:
https://ftp.ncbi.nlm.nih.gov/geo/series/GSE278nnn/GSE278449/suppl/GSE278449_WT_SgshKO_rnaseq_raw.txt.gz

## Repository files

- `gse278449_sgsh_microglia_manifest.csv`: 22 sample IDs and group labels taken from GEO sample titles.
- `run_gse278449_sgsh_deseq2.R`: strict input checks and age-stratified DESeq2 comparisons.
- `GSE278449_REANALYSIS_README.md`: this guide.

## Download on Windows PowerShell

```powershell
New-Item -ItemType Directory -Force .\GSE278449 | Out-Null
Invoke-WebRequest -Uri "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE278nnn/GSE278449/suppl/GSE278449_WT_SgshKO_rnaseq_raw.txt.gz" -OutFile ".\GSE278449\GSE278449_WT_SgshKO_rnaseq_raw.txt.gz"
```

Download the manifest and R script from this repository into the same folder, then run in an R environment with Bioconductor DESeq2 installed:

```r
if (!requireNamespace("BiocManager", quietly=TRUE)) install.packages("BiocManager")
BiocManager::install("DESeq2")
```

```powershell
Rscript .\run_gse278449_sgsh_deseq2.R .\GSE278449_WT_SgshKO_rnaseq_raw.txt.gz .\gse278449_sgsh_microglia_manifest.csv .\results
```

The runner stops if sample IDs differ, values are not raw integers, or the design is incomplete. It does not silently reorder or drop samples.

## Groups represented

| Age | WT | Sgsh knockout |
|---|---:|---:|
| 3 weeks | 3 | 4 |
| 4 months | 2 | 2 |
| 8 months | 4 | 7 |

The 4-month comparison is especially underpowered. Report effect sizes and uncertainty; do not overinterpret non-significance.

## Analysis scope

The script estimates KO-vs-WT contrasts separately at 3 weeks, 4 months and 8 months, plus age differences in the KO effect. It exports normalized counts, panel extracts and session information.

Gene panels are exploratory and must be checked against the exact gene-ID convention in the matrix. If IDs are Ensembl IDs rather than gene symbols, map them using the appropriate mouse annotation release and preserve the mapping file.

## Status and limitations

**The matrix was identified on GEO but was not downloaded or analyzed during this repository update.** The R script has not been executed against the source matrix. No differential-expression findings are claimed here.

GSE278449 is bulk RNA-seq of sorted microglia. It is not a GPR18 perturbation experiment. Any overlap with GSE173337 is cross-study convergence, not proof of GPR18→MITF/TFE causality. Confirm sample metadata and count-file layout before interpreting results.
