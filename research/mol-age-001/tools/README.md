# GSE278449 matrix audit — reproducible download and feature check

This bounded audit downloads only the two small submitter-processed bulk time-course matrices listed on the official GEO Series page:

- `GSE278449_WT_SgshKO_rnaseq_raw.txt.gz`
- `GSE278449_WT_SgshKO_rnaseq_tpm.txt.gz`

It does **not** download SRA reads or the 680 MB GSE278451 H5 archive.

## Run on Windows 11

1. Install/use Python (the Windows Python launcher is `py`).
2. Download `audit_geo_matrices.py` from this folder.
3. In PowerShell, run:

```powershell
py audit_geo_matrices.py --outdir data/geo-audit
```

The script uses only the Python standard library. It downloads the two matrices over HTTPS, caches them, and writes `GSE278449_matrix_audit.json`.

## What it checks

- HTTP download success and non-trivial file size
- delimiter, header, dimensions and malformed row widths
- first-column identifier uniqueness and duplicates
- GSM-like sample identifiers in the matrix header, when present
- numeric-cell range and fraction of integer-like values
- exact gene-symbol matches in the first column and all row fields for a prespecified ECS, microglia/immune and lysosome/autophagy panel

## Interpretation guardrails

- A filename containing `raw` does not prove that values are integer raw counts. The script reports numeric properties; it does not certify count provenance or suitability for DESeq2/edgeR.
- If the matrix uses Ensembl IDs without a symbol annotation column, zero symbol matches remain inconclusive. Map IDs with the correct genome annotation before interpreting them.
- TPM is descriptive/normalized abundance and must not be passed to a count-based model as raw counts.
- This is a feature/file audit only. No differential expression, causal claim, independent replication or ECS mechanism is tested.
- GSE278449 is a lysosomal-stress comparator, not a direct ECS perturbation experiment.
- Keep WT/SgshKO time-course and ASO knockdown arms separate. Do not combine their matrices merely because they share a series accession.
- For GSE278451, cell barcodes/cells are not biological replicates. The GEO design currently indicates n=2 biological samples per genotype in each of its distinct scRNA/snRNA blocks; do not inflate n by counting cells.

## Provenance

Dataset: NCBI GEO GSE278449, BioProject PRJNA1167285. The official GEO Series record lists the six supplementary files and the two matrices targeted here. See the [GEO record](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE278449) and [NCBI GEO download guidance](https://www.ncbi.nlm.nih.gov/geo/info/download.html).
