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
- `run_gse278449_sgsh_deseq2.R`: strict input checks, audited baseline subset selection and age-stratified DESeq2 comparisons.
- `gse278449_aso_tf_perturbation_manifest.csv`: separate metadata manifest for the 36 ASO/TF perturbation samples.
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

## Scope of the series and manifest

GSE278449 contains **58 GEO samples in total**, not just the 22 age/genotype samples in this manifest. The first 22 samples (GSM8546775–GSM8546796) are the baseline WT/SgshKO age series used here. The remaining 36 samples (GSM8546797–GSM8546832) are separate antisense-oligonucleotide / transcription-factor perturbation experiments (including NTC, combo, MITF, TFEB and TFE3 conditions). They are intentionally excluded from this first age-stratified analysis because they are a different experimental design.

The runner requires an exact match between the matrix columns and the 22-row manifest. The runner now explicitly selects the 22 manifest-listed baseline samples and writes a `SAMPLE_SUBSET_AUDIT.txt` documenting the 36 excluded ASO/TF samples. It rejects any other unexpected columns. A separate 36-row manifest for the ASO/TF arm is provided; these samples must be analyzed with a separate design, never mixed into the age-series contrasts.

## Groups represented

| Age | WT | Sgsh knockout |
|---|---:|---:|
| 3 weeks | 3 | 4 |
| 4 months | 2 | 2 |
| 8 months | 4 | 7 |

The 4-month comparison is especially underpowered. Report effect sizes and uncertainty; do not overinterpret non-significance.

## Analysis scope

The script estimates KO-vs-WT contrasts separately at 3 weeks, 4 months and 8 months, plus age differences in the KO effect. It also exports PCA coordinates, library sizes and DESeq2 coefficient names for QC. It exports normalized counts, panel extracts and session information.

Gene panels are exploratory and must be checked against the exact gene-ID convention in the matrix. If IDs are Ensembl IDs rather than gene symbols, map them using the appropriate mouse annotation release and preserve the mapping file.

## Status and limitations

**The matrix was identified on GEO but was not downloaded or analyzed during this repository update.** The R script has not been executed against the source matrix. No differential-expression findings are claimed here.

GSE278449 is bulk RNA-seq of sorted microglia. It is not a GPR18 perturbation experiment. Any overlap with GSE173337 is cross-study convergence, not proof of GPR18→MITF/TFE causality. Confirm sample metadata and count-file layout before interpreting results.
## Separate ASO / transcription-factor perturbation arm

The GEO sample titles identify 36 additional samples: SgshKO NTC/combo arms in two ASO groups (GSM8546797–GSM8546812) and WT PBS/NTC/Mitf/Tfeb/Tfe3 arms across four groups (GSM8546813–GSM8546832). Their sample labels are recorded in `gse278449_aso_tf_perturbation_manifest.csv`.

This is a manifest transcription from public GEO sample titles, not an independently verified treatment protocol. Before statistical modeling, inspect the GSM-level metadata and the paper's methods/supplement to establish what the ASO groups and combo treatment represent, whether replicate blocks are paired, and which contrasts are scientifically estimable. Do not treat the WT and SgshKO arms as one simple factorial design: their intervention structures differ.

## ASO intervention arms — separate count matrices and models

GEO provides two distinct raw count matrices for the intervention experiments:
- WT: `GSE278449_WT_rnaseq_aso_raw.csv.gz` (20 samples)
- SgshKO: `GSE278449_SgshKO_rnaseq_aso_raw.csv.gz` (16 samples)

They must not be combined into one factorial design. The WT arm contains PBS, non-targeting control (NTC), Mitf-ASO, Tfeb-ASO and Tfe3-ASO conditions (four samples per condition). The SgshKO arm contains NTC and combined Mitf+Tfe3 ASO (four samples per condition across two labeled groups).

### Separate repository inputs
- `gse278449_wt_aso_manifest.csv` — 20 WT sample labels
- `gse278449_sgshko_combo_manifest.csv` — 16 SgshKO sample labels
- `run_gse278449_wt_aso_deseq2.R` — WT single-target contrasts
- `run_gse278449_sgshko_combo_deseq2.R` — SgshKO combo-vs-NTC contrast

### Download the two matrices (PowerShell)

```powershell
Invoke-WebRequest -Uri "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE278nnn/GSE278449/suppl/GSE278449_WT_rnaseq_aso_raw.csv.gz" -OutFile ".\\GSE278449_WT_rnaseq_aso_raw.csv.gz"
Invoke-WebRequest -Uri "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE278nnn/GSE278449/suppl/GSE278449_SgshKO_rnaseq_aso_raw.csv.gz" -OutFile ".\\GSE278449_SgshKO_rnaseq_aso_raw.csv.gz"
```

Run the WT and SgshKO analyses separately:

```powershell
Rscript .\\run_gse278449_wt_aso_deseq2.R .\\GSE278449_WT_rnaseq_aso_raw.csv.gz .\\gse278449_wt_aso_manifest.csv .\\WT_ASO_results
Rscript .\\run_gse278449_sgshko_combo_deseq2.R .\\GSE278449_SgshKO_rnaseq_aso_raw.csv.gz .\\gse278449_sgshko_combo_manifest.csv .\\SgshKO_combo_results
```

### Experimental interpretation

The paper's methods describe single-target ASO treatment at 700 μg and combined treatment as 500 μg Mitf-ASO plus 500 μg Tfe3-ASO, administered intracerebroventricularly; tissue was collected 14 days later. The WT arm tests individual factor depletion. The SgshKO arm tests combined Mitf+Tfe3 depletion only. Therefore, the SgshKO contrast cannot identify the separate contribution of MITF versus TFE3, and differences between WT and SgshKO arms are not a clean genotype-by-treatment interaction because the intervention sets differ.

The WT runner retains the four replicate-group labels for audit but does not assume paired blocking. The SgshKO runner includes the two aso_group labels as a blocking factor because both NTC and combo conditions occur in each group; verify this grouping against the full GEO sample records and paper supplement before final interpretation. Both scripts validate exact sample IDs and integer counts. Neither script has yet been run against the downloaded matrices in this repository update.


## GitHub Actions runner

A workflow was added at `.github/workflows/gse278449-reanalysis.yml`. It downloads the three official GEO count matrices, installs DESeq2, runs the baseline, WT-ASO and SgshKO-combination analyses, and uploads outputs as a 30-day Actions artifact.

Workflow file: https://github.com/MarcelMolitor/MarcelMolitor.github.io/blob/main/.github/workflows/gse278449-reanalysis.yml

**Execution status:** no workflow run is currently visible for the workflow-creation commit. The presence of the workflow file is not evidence that the analysis ran. Check the repository's Actions tab and confirm Actions are enabled; only then can the artifact be treated as an actual analysis result.


## Matrix-column mapping correction

The first automated run downloaded all three supplementary matrices and installed DESeq2 successfully, but the baseline runner stopped because the matrix column headers were not GSM accessions. The GEO sample viewer lists both GSM IDs and sample titles (for example, `GSM8546775` → `WT_3wks_rep1`). The manifests now contain both identifiers, and all three runners match either the exact GSM ID or the exact GEO sample title—never fuzzy matching.

The failed run produced no differential-expression results. Its mismatch audit is retained in GitHub Actions artifact `GSE278449-reanalysis-3`. The updated workflow is rerunning with the corrected mapping.


## Important baseline matrix schema finding

Inspection of the downloaded baseline file header shows seven feature-annotation fields — `chr`, `start`, `end`, `strand`, `Length`, `Copies`, and `Annotation/Divergence` — followed by sample-specific count columns named with library prefixes such as `microglia_rna_3wk_1wt_rep1/` and a parenthetical library total. This is not a simple gene-symbol-by-sample matrix.

The baseline runner has therefore been rewritten to select samples using the exact library-name prefixes and preserve genomic feature coordinates and annotation. Its output is explicitly feature-level. Do **not** interpret rows as Gpr18, Cnr2 or other named genes unless a validated feature-to-gene annotation is available. The gene-panel export from the earlier script has been removed from the baseline analysis.

The WT and SgshKO ASO matrices have separate schemas and are being inspected independently before their gene-level suitability is assumed. The latest Actions runs are still in progress; no differential-expression results are claimed yet.


## Verified matrix header and baseline selection update

The first full schema inspection shows 30 columns in the baseline matrix: eight feature-annotation columns (`Transcript/RepeatID`, `chr`, `start`, `end`, `strand`, `Length`, `Copies`, `Annotation/Divergence`) and exactly 22 sample-count columns. The 36 ASO/TF samples are **not** extra columns in this baseline file; they are supplied in two separate matrices.

A subsequent run failed because the runner incorrectly expected 36 additional columns in the baseline matrix. This has been corrected: the runner now treats `Transcript/RepeatID` as the stable feature identifier, validates exactly 22 mapped baseline sample columns, and preserves the annotation fields. No differential-expression findings are available yet.


## Explicit ASO matrix-column mapping and GEO discrepancy

The first raw-matrix schema inspection found that the WT ASO matrix has 20 sample columns and the SgshKO ASO matrix has 16 sample columns, each with three gene/transcript annotation columns (`ensGene`, `ensTx`, `gene`). The manifests now include a separate `matrix_column` field, and the ASO runners require an exact one-to-one match to those raw matrix headers.

One discrepancy is recorded rather than hidden: GEO lists GSM8546828 as `WT_aso_grp4_pbs_rep4`, whereas the raw WT count-matrix header uses `WT_aso_grp3_pbs_rep4`. The manifest preserves the GEO sample identity and uses the observed raw-matrix column name in `matrix_column`. This sample should be cross-checked against the paper's supplementary metadata before any block-adjusted model is considered. The current WT DESeq2 design does not use replicate_block as a paired/blocking factor.


## DESeq2 metadata alignment and ASO matrix parsing fixes

Run #22 successfully completed data downloads and schema inspection, then stopped at object construction because the count matrix columns retained library labels while the sample metadata used GSM accessions. The baseline and both ASO runners now explicitly rename count-matrix columns to the corresponding manifest GSM IDs after exact column matching.

A further schema issue was corrected in the ASO runners: the WT and SgshKO matrices each contain three annotation columns (`ensGene`, `ensTx`, `gene`) before the sample counts. These are now excluded from the count matrix, with `ensGene` retained as the stable feature identifier. The next run will test all three analyses from a clean checkout.


## Run #27: successful three-arm DESeq2 execution and baseline marker audit

Run #27 completed successfully, including all three DESeq2 analyses and artifact upload. The artifact is `GSE278449-reanalysis-27` (Actions run 47720641780; SHA256 `84d97feaede5c8e59e2a4f6895f814cce85b206b0eff4bfc85206ac91706fa41`). The result archive contains baseline contrasts, WT ASO contrasts, the SgshKO combo contrast, QC, manifests and session information.

Baseline result tables contain 14,513 transcript/feature rows. At adjusted p < 0.05, the KO-vs-WT contrasts contain 1,594 features (3 weeks), 3,061 (4 months) and 5,981 (8 months). Difference-in-KO-effect tests identify 687 features for 4 months vs 3 weeks and 1,687 for 8 months vs 3 weeks. These are feature-level counts, not counts of unique genes.

### Transcript annotation audit of selected ECS/lysosomal markers

The baseline annotation field contains transcript accessions and a pipe-separated list of gene aliases. Matching that annotation to the DESeq2 feature IDs identifies the following transcript-level estimates (log2 fold change, KO vs WT):

| Marker | Transcript feature | 3 weeks | 4 months | 8 months |
|---|---|---:|---:|---:|
| Cnr2 | NM_009924 | +0.660 (FDR 4.43e-9) | +0.930 (3.59e-10) | +0.704 (7.34e-18) |
| Nlrc5 | NM_001033207 | +1.177 (6.09e-6) | +1.231 (3.09e-4) | +1.963 (4.26e-26) |
| Cst7 | NM_009977 | +1.759 (6.13e-25) | +5.516 (1.37e-115) | +5.606 (reported padj 0 due to floating-point underflow) |
| Ctsb | NM_007798 | +1.442 (6.94e-84) | +1.605 (2.38e-60) | +1.910 (3.69e-221) |
| Ctsd | NM_009983 | +0.936 (4.17e-28) | +1.037 (2.83e-20) | +1.261 (8.24e-78) |
| Lamp1 | NM_001317353 | +0.779 (2.69e-22) | +0.910 (9.01e-18) | +1.134 (8.01e-72) |
| Apoe | NM_009696 | +2.084 (2.49e-12) | +4.923 (5.76e-40) | +4.104 (2.18e-72) |
| Gpr18 | NM_182806 | -0.999 (FDR NA) | -0.124 (0.972) | +0.119 (0.930) |

Important: these are transcript-feature results from the deposited annotation, not gene-level aggregation across all isoforms. In particular, Cnr2 has more than one annotated transcript feature; the table reports NM_009924 only. Gpr18 does not show a significant KO-vs-WT difference at 4 or 8 months, and its 3-week adjusted p-value is unavailable (NA). Do not describe this as evidence that GPR18 is absent or biologically irrelevant.

### Interpretation

The baseline data support a robust SGSH-deficiency-associated lysosomal/disease-associated microglia transcriptional signature, with increased Cnr2 transcript NM_009924 and multiple lysosomal markers. They do not establish that CB2 signaling causes the lysosomal program: Cnr2 mRNA abundance is not receptor activity, protein abundance, ligand tone or causal perturbation. The Gpr18 transcript result is not significant at the older ages.

Run #27 ASO output tables were generated before gene symbols were attached. Runs #28/#29 add a GEO `gene` annotation mapping to the WT and SgshKO intervention result tables; use those new artifacts for gene-symbol-based intervention interpretation, not the older run #27 files. Run #29 was still processing at the time of this note.


## Run #29: gene-symbol annotated intervention analyses completed

Run #29 completed successfully (Actions run 47721356651). Artifact: `GSE278449-reanalysis-29`, SHA256 `abf92c20ad45408d49a6fa2ff3ca20561d6d4d2d84bf0f42479b05674fe2755e`. Unlike Run #27, this archive adds GEO `gene` symbols to the WT and SgshKO intervention tables via a separate `gene_annotation_map.csv`.

### Primary unblocked WT single-factor contrasts (each group n=4)

| Contrast | FDR < 0.05 | Target transcript log2FC | Target FDR |
|---|---:|---:|---:|
| MITF-ASO vs NTC | 395 | Mitf -4.823 | 4.98e-164 |
| TFEB-ASO vs NTC | 53 | Tfeb -3.223 | 8.79e-142 |
| TFE3-ASO vs NTC | 76 | Tfe3 -2.371 | 6.40e-240 |

Examples: MITF-ASO also increased Ctsb (+0.821, FDR 5.63e-24), Ctsd (+0.503, 2.18e-14), Lamp1 (+0.524, 1.67e-16), and Cst7 (+1.410, 8.71e-5) in this unblocked model. These are associations in the intervention contrast; interpret with care, and compare the blocked sensitivity results because the WT experiment has an `aso_group` structure.

The WT blocked sensitivity analyses completed, but yielded different numbers of significant features (MITF 1,319; TFEB 213; TFE3 403) than the primary unblocked analyses (395, 53, 76). This sensitivity difference is material. The correct experimental blocking structure must be confirmed from the study methods and sample metadata before choosing the primary model. The sensitivity tables currently do not include gene symbols; join them to `gene_annotation_map.csv` by `gene_id` for interpretation.

### SgshKO combined Mitf+Tfe3 ASO vs NTC (n=8 per treatment; two aso_group strata)

The blocked model completed and identified 1,301 features at FDR < 0.05 (729 higher, 572 lower in combo-ASO vs NTC). Target knockdown is visible: Mitf log2FC -2.258 (FDR 3.71e-80), Tfe3 -1.076 (2.12e-61). Selected changes include Cnr2 -0.354 (FDR 1.63e-4), Cst7 -0.373 (6.31e-10), Gpnmb -0.749 (0.0101), Clec7a -0.549 (1.49e-11), Itgax -0.636 (3.99e-38), and Hif1a -0.544 (1.81e-10). Isg15 (+0.836, 7.47e-5) and Ifit1 (+0.500, 0.00739) increased.

This pattern is consistent with the direction of a partial reduction in the SGSH-associated disease-microglia program and a rise in some interferon-responsive genes. It does not show that CB2 mediates these effects. The combo arm cannot distinguish Mitf-specific from Tfe3-specific effects.

### Important replication discrepancy

The paper reports 444 downregulated and 482 upregulated genes (926 total) after combined Mitf+Tfe3 depletion in Sgsh-deficient microglia (FDR < 0.05; n=8 per treatment). Our current run reports 1,301 significant features. This is not an exact numerical reproduction yet. Before publication, reconcile the analysis universe, count filtering, normalization, model formula, batch/block treatment, and DESeq2 settings against the authors' pipeline. Do not present the 1,301 count as a reproduced published result.

### Corrected script limitation notes

The WT and KO scripts have been updated to state that Run #29 completed successfully and that target transcript reductions are visible. Sample QC and original experimental design remain necessary for final interpretation.


## Run #29 audit: corrections to the first interpretation

The Run #29 artifact was independently inspected. The 1,301 significant SGSH-KO combo-ASO entries are 1,301 unique Ensembl gene IDs with one gene symbol each in this matrix (not transcript features). At FDR <0.05, 729 have positive and 572 negative log2 fold changes. The primary WT contrasts contain 395 MITF, 53 TFEB and 76 TFE3 significant entries under the initial unblocked model.

The combo-ASO marker effects are not a uniform lysosomal reversal: Cnr2 (-0.354, FDR 1.63e-4), Cst7 (-0.373, 6.31e-10), Gpnmb (-0.749, 0.0101), Clec7a (-0.549, 1.49e-11), Itgax (-0.636, 3.99e-38), and Hif1a (-0.544, 1.81e-10) decrease; Isg15 (+0.836, 7.47e-5) and Ifit1 (+0.500, 0.00739) increase. Ctsb, Ctsd and Lamp1 are not significant in this combo contrast (FDR 0.148, 0.313 and 0.231 respectively). Therefore describe this as selective modulation of disease-associated and immune programs, not broad lysosomal-program reversal.

The target mRNA reductions correspond to approximately 79.1% lower Mitf and 52.6% lower Tfe3 abundance based on 2^log2FC in the current matrix. The paper reports 80% and 56%, respectively, which is directionally close.

## Method alignment with the original ASO analysis

The article's methods specify tximport of Kallisto abundance files into DESeq2 v1.36.0, design `~batch + treatment`, and retention of genes with a sum of normalized counts >50 in each treatment group. The raw GEO supplementary matrices used in our first analysis are not the original Kallisto abundance files. The initial WT primary model was also unblocked, and its blocked sensitivity produced materially different results.

The WT runner has now been corrected so the primary model is `~aso_group + intervention` (the GEO batch labels), with the unblocked model retained only as sensitivity analysis. Both WT and SgshKO combo runners now apply the published per-treatment normalized-count sum >50 filter. This is a closer methodological alignment, but **not yet an exact reproduction** because the input remains the GEO raw supplementary matrix rather than the original Kallisto abundance files and tximport workflow.

The new workflow run triggered by these changes must be reviewed before replacing the Run #29 results. Do not mix the old unblocked WT results with the new batch-adjusted results in a single biological conclusion.


## Exploratory cross-contrast overlap: baseline SGSH signature vs Mitf+Tfe3 ASO

Using the Run #29 archive, an exploratory gene-symbol join was performed between the 8-month baseline KO-vs-WT contrast and the SgshKO combo-ASO-vs-NTC contrast. Baseline feature annotations were provisionally mapped to the first pipe-delimited alias in `annotation_divergence`; transcript-level results were collapsed by gene symbol using the median log2FC and minimum adjusted p-value. This is a screening approximation, not the authors' transcript-to-gene aggregation pipeline.

- 10,147 gene symbols were common to both result sets.
- 823 symbols were baseline-upregulated at 8 months (FDR < 0.05, log2FC > 1).
- 557 symbols were combo-ASO-downregulated (FDR < 0.05, log2FC < 0).
- 135 symbols met both directional criteria.

Among the approximately 200 most significant baseline-upregulated symbols across the three age contrasts (ranked here by the strongest adjusted p-value among age-specific transcript rows), 195 were found in the combo-ASO result; 134/195 had a negative combo-ASO log2FC and 85/195 (43.6%) were negative with combo-ASO FDR < 0.1. This is directionally consistent with the paper's report that more than one-third of the top ~200 SGSH-upregulated genes were reduced by Mitf+Tfe3 ASO. It is not an exact reproduction because our ranking, feature-to-symbol mapping, count matrix source, and filtering differ from the published pipeline.

A broad Spearman comparison across all 10,147 mapped symbols was weak (rho=0.013, p=0.179); within the union of genes significant in either contrast it was rho=-0.073 (p=9.79e-8). This does not reproduce the paper's reported rho=-0.30. These correlations are highly sensitive to the provisional annotation mapping and transcript-level collapse and must not be interpreted as a biological contradiction until the original Kallisto/tximport pipeline and gene universe are reproduced.

### Interpretation boundary

The overlap supports a focused follow-up on the reversal of a subset of the SGSH-associated microglial transcriptional signature by combined Mitf+Tfe3 depletion. It does not show that CNR2 mediates this reversal. Cnr2 is one candidate in the altered gene set; receptor function, protein abundance, ligand availability, and causal CB2 perturbation were not measured in this dataset.


## Run #33: batch-adjusted ASO models completed successfully

GitHub Actions run 47722401738 completed successfully on 2026-12-07. Artifact: `GSE278449-reanalysis-33`, SHA256 digest `f4d78812e518e697c1188c887f9571d6600f6d36b83d2b5af05161f1403ab4f`. All three analysis steps and artifact upload succeeded.

The WT primary model now uses `~aso_group + intervention`, with the unblocked model retained as sensitivity analysis. This provisionally maps GEO `aso_group` labels to the publication's batch term. The WT and SgshKO ASO scripts apply a per-treatment normalized-count sum >50 filter. This is closer to the article's stated method than Run #29.

### Updated WT results

Counts below are FDR < 0.05, followed in parentheses by the stricter publication-style threshold FDR < 0.05 and absolute log2FC > 1 (FC > 2):

| Contrast | FDR < 0.05 | FDR < 0.05 and FC > 2 | Target log2FC (FDR) |
|---|---:|---:|---|
| MITF-ASO vs NTC | 1,318 | 27 | Mitf -4.813 (2.38e-199) |
| TFEB-ASO vs NTC | 212 | 5 | Tfeb -3.234 (8.84e-225) |
| TFE3-ASO vs NTC | 402 | 15 | Tfe3 -2.371 (reported 0 due to numerical underflow) |

The batch-adjusted counts differ substantially from Run #29's unblocked model (395, 53, 76 at FDR < 0.05). This confirms that batch specification materially affects WT intervention results. Do not mix the two model outputs. The paper describes relatively few global changes after individual WT factor knockdowns; the FC>2 threshold yields 27, 5 and 15 features respectively, which is more consistent with that qualitative description than FDR-only counts.

Selected WT marker effects:
- MITF-ASO: Cnr2 +0.242 (FDR 0.0527; not significant), Ctsb +0.821 (3.24e-63), Ctsd +0.503 (4.86e-23), Lamp1 +0.524 (7.63e-29), Cst7 +1.460 (3.01e-5).
- TFEB-ASO: Cnr2 +0.059 (0.829), Ctsb +0.282 (1.63e-6), Ctsd +0.181 (0.0146), Lamp1 +0.150 (0.0445), Cst7 +0.417 (0.547).
- TFE3-ASO: Cnr2 +0.049 (0.867), Ctsb +0.406 (1.62e-14), Ctsd +0.389 (5.13e-13), Lamp1 -0.041 (0.729), Cst7 +1.176 (0.00422).

### SgshKO combined Mitf+Tfe3 model

The result remains 1,301 FDR-significant genes (729 up, 572 down) in the batch-adjusted model. At FDR <0.05 and FC>2, 11 genes pass (7 up, 4 down). Selected marker effects: Cnr2 -0.354 (FDR 1.63e-4), Cst7 -0.373 (6.31e-10), Gpnmb -0.749 (0.0101), Clec7a -0.549 (1.49e-11), Itgax -0.636 (3.99e-38), Hif1a -0.544 (1.81e-10); Ctsb, Ctsd and Lamp1 are not significant in this contrast (FDR 0.148, 0.313 and 0.231).

### What is and is not reproduced

The ASO models now use the paper's stated batch + treatment design structure and normalized-count group filter. However, the available GEO supplementary count matrices are not the original Kallisto abundance files imported with tximport in the published workflow. The exact mapping of `aso_group` to the experimental batch should also be checked against the supplementary metadata. Therefore Run #33 is a method-aligned reanalysis, not an exact reproduction of the authors' pipeline.

The paper reports 444 downregulated and 482 upregulated genes after combined Mitf+Tfe3 depletion (FDR <0.05). Our 1,301 FDR-significant genes remain discrepant. Do not claim exact reproduction. Further reconciliation requires original Kallisto abundance files, transcript-to-gene mapping, exact batch metadata, and the authors' filtering and import settings.

Workflow: https://github.com/MarcelMolitor/MarcelMolitor.github.io/actions/runs/47722401738
Artifact expires 2027-01-06. SHA256: `f4d78812e518e697c1188c887f9571d6600f6d36b83d2b5af05161f1403ab4f`.


## Critical methods audit against the final published article (2026)

A direct check of the final *Immunity* methods identifies an important limit to the current ASO reproduction. The publication states that ASO FASTQ files were pseudoaligned with Kallisto v0.44.0 using `--single -l 200 -s 30 --rf-stranded --single-overhang -b 50`; abundance files were imported with tximport v1.24.0 and analyzed with DESeq2 v1.36.0 using `~batch + treatment`. Genes were retained when the **sum of normalized counts in each treatment group** exceeded 50. For the other bulk RNA-seq, counts were generated using HOMER `analyzeRepeats -condenseGenes -count exons -noadj`, with TPM filtering (<3 in all conditions) and removal of non-microglial contamination using reference single-cell data.

Our current Run #33 uses the GEO supplementary CSV count matrices directly and DESeq2 on those values. Although the WT model now uses `~aso_group + intervention` as a provisional proxy for `~batch + treatment`, the identity of `aso_group` as the original sequencing batch has not yet been verified from the authors' sample-level metadata. The current pipeline also does not reconstruct the Kallisto → tximport workflow. Therefore Run #33 is a transparent secondary reanalysis, **not an exact reproduction of the published ASO pipeline**. The previously reported 1,301 significant KO-combo features versus the paper's 926 genes must not be interpreted as a biological disagreement until these preprocessing and filtering differences are resolved.

The final article reports that the combined Mitf+Tfe3 ASO experiment reduced Mitf and Tfe3 mRNA by 80% and 56%, respectively, and that downregulated genes significantly overlapped the SGSH-induced program (Spearman rho = -0.30). It also describes interferon-responsive genes among those increased after ASO treatment. Our observed direction for selected markers is qualitatively compatible with parts of this model, but our analysis is not sufficient to claim replication.

### Next validation sequence

1. Obtain the exact Kallisto abundance files or raw ASO FASTQ data and the authors' batch labels; do not infer batch from GEO group labels without verification.
2. Reproduce tximport + DESeq2 v1.36.0 and the exact per-treatment-group normalized-count filter.
3. Reconcile gene identifiers, transcript-to-gene mapping, exclusion of non-microglial contaminants, and the article's FC >2 / adjusted-p thresholds.
4. Only then compare the reported 444 downregulated and 482 upregulated genes with our reanalysis.
5. For independent validation, prioritize the article's external microglia datasets GSE101689 (APP/PS1 Clec7a-high/low microglia) and GSE206368 (tau/ApoE4 reactive microglia), with cell type, species, platform and contrast harmonized before scoring.

### Exploratory directional overlap — provisional only

An exploratory join was performed between the Run #29 baseline transcript annotation and the combo-ASO gene-symbol table. It used the first pipe-delimited alias in the baseline annotation as a provisional gene symbol and collapsed transcript rows by median log2 fold-change and minimum adjusted p-value. Under the deliberately explicit screen (8-month SGSH-KO vs WT: FDR <0.05 and log2FC >1; combo-ASO vs NTC: FDR <0.05 and log2FC <0), 135 provisional symbols overlapped. This is **not** a publication-grade enrichment test: alias ambiguity, transcript-to-gene collapsing, duplicated symbols, gene universe, and model mismatch can bias the count. It is a candidate list for remapping and formal testing only; do not report 135 as a validated overlap.

### ECS-specific interpretation

The current dataset does not establish a causal role for CNR2/CB2 or GPR18. The significant Cnr2 decrease in the combo-ASO contrast is a transcript-level association in an SGSH-deficient mouse microglia experiment. It does not measure CB2 protein, receptor signaling, endocannabinoid ligand availability, or CB2 dependence. Gpr18 transcript abundance in the baseline data is low and not significantly changed at the older ages in the selected transcript-level test. Prioritize independent replication before proposing a receptor mechanism.


## External validation dataset triage

The GEO record for GSE206368 is suitable for a cell-state-level validation attempt: it contains mouse hippocampal PU.1-positive nuclei, 10x single-nucleus RNA-seq, six samples (three mice pooled per experimental group), and processed matrix/barcode/feature files. The associated publication defines a Tau/ApoE4-reactive microglia (TERM) state with lysosomal genes including Ctsb, Cd63 and Cd68, alongside homeostatic marker reductions. This is a useful independent context, but it is a distinct model (P301S tau/ApoE4/TREM2) and should be tested at cell-state level rather than treated as a direct SGSH replication.

GSE101689 requires more caution. The GEO SuperSeries includes multiple subseries/platforms, and the Clec7a-positive/negative sample records inspected use NanoString nCounter panels with 534 probes and housekeeping-gene normalization, not an unrestricted whole-transcriptome count matrix. It can support a limited targeted marker check only after confirming the relevant subseries and probe annotation; it is not the first choice for genome-wide CNR2/GPR18 validation.

Priority order: (1) GSE206368 cell-state scoring and differential expression in microglial nuclei; (2) identify a true whole-transcriptome APP/PS1 microglia dataset from the article's other cited accessions; (3) use GSE101689 only for supported panel markers where probes exist.
