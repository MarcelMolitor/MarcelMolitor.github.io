# CRA048855 analysis package

**Current status:** scripts and analysis plan committed; no CRA048855 sample sheet or count matrix has yet been retrieved. No new expression results are claimed.

## Files

- `audit_cra_metadata.py`: inventories iSeq CSV/XLSX metadata; does not infer animal-level replication.
- `cra048855_deseq2_analysis_plan.md`: prespecified biological and statistical analysis plan.
- `run_cra048855_deseq2.R`: guarded DESeq2 runner for verified raw integer counts and a verified sample manifest.

## 1. Retrieve metadata first

Follow the official iSeq GSA instructions: https://github.com/BioOmics/iSeq

Use the documented metadata-only workflow for CRA048855. Check the installed iSeq version and follow its current CLI help. Do not start FASTQ download until sample metadata, file sizes and available storage have been reviewed.

## 2. Inventory metadata

After obtaining the metadata CSV and project workbook:

```bash
python audit_cra_metadata.py CRA048855.metadata.csv CRA048855.metadata.xlsx
```

Review the generated TXT and CSV. Manually reconcile Run → Experiment → Sample and identify whether multiple sequencing runs belong to one biological sample.

## 3. Prepare verified input files

### counts.tsv
Tab-separated raw integer gene counts:
- first column: `gene_id`
- remaining columns: exact sample IDs matching the manifest
- one row per gene identifier
- do not use TPM, FPKM, CPM or normalized counts

### manifest.csv
At minimum, use these exact columns:

```csv
sample_id,genotype,treatment
SAMPLE_001,WT,PBS
SAMPLE_002,KO,PBS
SAMPLE_003,WT,alpha_syn
SAMPLE_004,KO,alpha_syn
```

The four example rows above are placeholders only, not CRA048855 sample identifiers. Add a `batch` column only if batch is documented. Retain source accessions and animal/litter identifiers in an archival copy even though the runner only requires the three core columns.

Do not fill genotype/treatment by guessing from run order, filenames, or figures. Resolve every sample against the official sample sheet and paper.

## 4. Install and run

In an R environment with Bioconductor DESeq2 installed:

```r
if (!requireNamespace("BiocManager", quietly=TRUE)) install.packages("BiocManager")
BiocManager::install("DESeq2")
```

Run:

```bash
Rscript run_cra048855_deseq2.R counts.tsv manifest.csv CRA048855_results
```

The runner stops if sample IDs do not match, count values are not non-negative integers, group cells are too small, or the design matrix is rank-deficient. It writes group sizes, ordered manifest, model terms, normalized counts, genome-wide interaction and KO-vs-WT α-syn contrasts, gene-panel extracts and session information.

## 5. Mandatory review before interpreting output

- Verify each row is an independent biological sample, not a sequencing run.
- Confirm littermate/genetic-background matching from source records.
- Confirm NAc tissue and acute α-syn/PBS treatment.
- Review sample QC, PCA, library sizes, dispersion and outliers.
- Review the design matrix and any batch term for confounding.
- The panel extracts only work directly if `gene_id` contains current mouse gene symbols; otherwise map Ensembl IDs using the exact annotation release and preserve the mapping table.
- Bulk NAc results cannot be called microglia-specific.
- This analysis cannot establish lysosomal pH, cathepsin activity or autophagic flux.

## Current reproducibility status

| Item | Status |
|---|---|
| Metadata inventory script | Committed; not run on project data |
| DESeq2 analysis plan | Committed |
| DESeq2 runner | Committed; not executed on project data |
| CRA048855 metadata | Not retrieved in this session |
| Raw integer count matrix | Not retrieved in this session |
| Independent expression reanalysis | Not performed |
