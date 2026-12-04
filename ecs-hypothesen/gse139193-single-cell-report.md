# GSE139193 — single-cell follow-up of GPR55/CNR2 detection
2026-12-03 · Exploratory secondary analysis, same parent study as bulk GSE139192; not independent validation.

[GEO source](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE139193), six author-filtered 10x matrices at 60 days, four transplanted and two in-vitro samples from one iPSC line. [Plan](gse139193-single-cell-plan.md) committed before target count inspection. Human/mouse feature IDs distinguished; eGFP excluded, at least 90% human endogenous gene UMIs and >=1000 human UMIs required. No additional cell-type or doublet identification performed. Data were processed directly from the author's published matrices.

| Condition | Samples | Eligible barcodes | GPR55 positive | CNR2 positive | Both positive |
|---|---:|---:|---:|---:|---:|
| In vitro | 2 | 13,534 | 1 | 57 | 0 |
| Transplanted | 4 | 19,090 | 25 | 157 | 2 |

Counts are descriptive totals, not independent replicates. The sample-level median aggregate human CPM was GPR55 0.0137 (in vitro) vs 0.4071 (transplanted), CNR2 0.8562 vs 2.0428. GPR55 positive in each of four transplanted samples, and one of two in vitro samples; two barcodes were positive for both genes across two transplanted samples. Each GPR55-positive barcode had one GPR55 UMI at the primary threshold. Ambient RNA, doublets, read depth and cell selection remain possible explanations. Zero counts do not establish absence; verified same-cell transcription and receptor protein are not established.

**Important counter-observation:** GPR55 direction agrees with prior bulk screen; CNR2 median aggregate CPM here is higher rather than lower after transplantation, with substantial between-sample heterogeneity (0–5.510 CPM). Thus a universal opposing GPR55/CNR2 pattern is not supported. The GPR55 direction and rare co-detection remain at thresholds 500 and 2000 human UMIs (per-sample data in JSON). No cell-level p-values or biological independence claims, no pooling across studies.

## Reproduction
[Code](gse139193_single_cell_screen.py) · [Aggregate per-sample results and checksums](gse139193-single-cell-results.json). Inputs:
- https://ftp.ncbi.nlm.nih.gov/geo/series/GSE139nnn/GSE139193/suppl/GSE139193_RAW.tar → raw.tar
- https://ftp.ncbi.nlm.nih.gov/geo/series/GSE139nnn/GSE139193/soft/GSE139193_family.soft.gz → family.gz

Run `python3 gse139193_single_cell_screen.py /path/to/files` using NumPy and SciPy (versions recorded). No barcode-level data published.

## Post-result marker sensitivity (2026-12-03)
The same matrices were screened for at least 0, 1, 2 or 3 detected markers among human P2RY12, TMEM119, AIF1 and CX3CR1, holding the original >=1000 human UMI and >=90% human fraction requirements. These markers are not exclusive to microglia and their detection depends on maturity, RNA depth and dropout; this is not a definitive cell-type annotation. The [original publication](https://pmc.ncbi.nlm.nih.gov/articles/PMC6911218/) assessed P2RY12, TMEM119 and IBA1 protein markers.

| Minimum markers | In vitro eligible / GPR55+ / both+ | Transplanted eligible / GPR55+ / both+ |
|---|---|---|
| 0 | 13,534 / 1 / 0 | 19,090 / 25 / 2 |
| 1 | 12,951 / 1 / 0 | 18,985 / 25 / 2 |
| 2 | 5,061 / 1 / 0 | 17,933 / 24 / 2 |
| 3 | 112 / 0 / 0 | 14,219 / 21 / 2 |

Both double-positive barcodes retain at least three markers, but there are no GPR55-positive barcodes with more than one GPR55 UMI. The sum of per-sample descriptive independent-detection expectations (GPR55+ × CNR2+ / eligible) for transplanted barcodes with >=2 markers is 0.254 versus 2 observed. This is **not** an enrichment test or evidence of receptor co-expression: sparse counts, variable cell depth, ambient RNA, doublets and marker-based selection violate a simple independence interpretation. The strongly differing marker-filter retention (5,061/13,534 vs 17,933/19,090 at >=2) prevents treating filtered groups as matched populations. No cell-level statistical tests.

[Marker sensitivity code](gse139193_marker_screen.py) · [Aggregate JSON](gse139193-marker-results.json). Same inputs and dependencies as primary analysis. Run `python3 gse139193_marker_screen.py /path/to/files`. No barcode identities or individual expression records released.

## Reporting standards self-audit (2026-12-04)
Document review against [MOLITOR research standards](/research-notes/research-standards.html); not an independent reproduction or peer review.

| Requirement | Assessment from this report |
|---|---|
| Exploratory versus confirmatory | Explicitly exploratory; marker sensitivity was post-result. |
| Biological replication | Six samples from one iPSC line; no donor-level generalization or barcode-level inference. |
| Effect size and uncertainty | Descriptive counts and median aggregate CPM reported; uncertainty intervals not provided. |
| Sensitivity and exclusions | UMI and marker thresholds documented; ambient RNA and doublets remain unresolved. |
| Multiple testing | No inferential tests reported; any future target panel requires a prespecified multiplicity strategy. |
| Counter-evidence | CNR2 direction conflicts with the earlier bulk pattern; universal opposition not supported. |
| Reproducibility | Code, inputs and aggregate outputs linked; independent rerun not verified in this audit. |

**Next validation gate:** independently sourced donor-level data, predefined cell-type and ambient-RNA quality control, and sample-level analysis with uncertainty estimates. Until then, rare GPR55/CNR2 co-detection is a descriptive observation, not verified receptor co-expression.

## Candidate external validation cohort (2026-12-04)
GSE204702 ([GEO](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE204702); [primary publication](https://doi.org/10.1038/s41593-024-01764-7)) reports 215,680 human microglia from 74 donors across CNS regions and disease conditions. Candidate for external assessment of GPR55 and CNR2 transcript detection, not a direct replication of the transplantation contrast. Before inspecting target counts, verify accessible count matrices, donor identifiers, original microglial annotations, assay chemistry and absence of overlap with the original cohort. Report per-donor detection fractions and pseudobulk expression, stratify by tissue and disease where supported, and assess depth, doublets and ambient RNA. Do not equate transcript detection with receptor protein or functional coupling. Report non-detection and conflicting results. No target counts have been inspected in this planning step; suitability and data availability remain to be verified.

### External cohort source verification (2026-12-04)
The [primary publication](https://doi.org/10.1038/s41593-024-01764-7) and [GEO record](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE204702) confirm the cohort description. GEO lists GSE204702_RAW.tar (603 MB, H5 files) as supplementary processed data. Archive contents, donor-to-barcode mapping and microglial annotations have not yet been inspected. The GEO cohort includes CD45-positive cells; the full deposited archive must not automatically be treated as the published microglia-only subset. Download and hash files, validate count semantics and join author annotations before target analysis. No expression result or independent replication is claimed.

### Small-file pilot and analysis unit (2026-12-04)
GEO sample records [GSM6186064](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM6186064) and [GSM6186058](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM6186058) list individual CellRanger filtered feature-barcode H5 matrices (6.4 and 9.1 MB respectively). Use these two files only for format and pipeline checks before full-cohort processing; they are not a representative validation sample. Verify feature identifiers and raw UMI counts. For each annotated donor, sum target UMIs and total gene-expression UMIs across eligible microglia to calculate pseudobulk CPM, and report the fraction of cells with at least one target UMI. Keep missing genes distinct from zero detected counts. Aggregate repeated donor samples within prespecified strata; do not treat samples or cells as independent donors. Obtain author cell annotations before interpreting cell-type-specific results. No pilot file has been processed yet.

### Synthetic technical test (2026-12-04)
The pilot inspection function and seven assertions from its regression test were reconstructed locally from the displayed repository source because direct raw GitHub download failed (DNS). One unittest passed (0.018 s), using Python 3.13.5, h5py 3.15.1, NumPy 2.3.5 and SciPy 1.17.0. Assertions covered eligible barcode count, RNA-only denominator, GPR55 and CNR2 CPM, missing CNR1, double detection and detection fraction. This verifies the reconstructed counting logic on one synthetic matrix, not the exact repository checkout, CLI, real GEO data or biological validity.

## External technical pilot results (2026-12-04)
[Successful GitHub Actions run 47439971825](https://github.com/MarcelMolitor/marcelmolitor.github.io/actions/runs/47439971825), [aggregate JSON extracted from job log](gse204702-pilot-results.json). Original GEO filtered H5 matrices; >=1000 gene-expression UMIs per barcode; cell identities and donor mapping not verified.

| GEO sample | Eligible barcodes | GPR55+ | CNR1+ | CNR2+ | GPR55/CNR2 both+ |
|---|---:|---:|---:|---:|---:|
| GSM6186058 | 2908 | 3 | 26 | 6 | 0 |
| GSM6186064 | 1528 | 6 | 0 | 6 | 0 |

GPR55 aggregate CPM: 0.3672 and 0.7483 respectively. All three target features present in both matrices. No GPR55/CNR2 double detection in these two pilot samples; sparse counts do not establish absence or refute co-expression. No disease comparison, microglia-specific inference or independent biological validation is supported. Next gate: author cell annotations and donor mapping before cohort-wide analysis.

### Annotation provenance gate (2026-12-04)
The [original authors' repository](https://github.com/jtuddenham/single-cell-microglia-v2/) README identifies Table S1 in intermediate_data as the sequencing-ID-to-donor-ID mapping and describes final cluster labels among intermediate outputs. The [primary article](https://doi.org/10.1038/s41593-024-01764-7) confirms the preprocessing and clustering code provenance. Directory retrieval was unsuccessful in this check; actual annotation files, completeness, barcode keys and licensing have not been verified. Before joining, require unique library-plus-barcode keys, explicit donor mapping, documented microglial cluster selection, match-rate reporting and exclusion of unmatched or ambiguous records. Do not infer identity from gene detection alone. Existing pilot results remain all-barcode descriptive results.

### Pinned annotation schema audit (2026-12-04)
[Successful workflow 47440496037](https://github.com/MarcelMolitor/marcelmolitor.github.io/actions/runs/47440496037), upstream commit `d54e6fc33141b57896f000b7f7202cf540753f63`. `microglia_IDs.csv`: 215680 data rows, two columns (empty header and x), SHA256 `1d52ba7ec158c6e5d03d61161f0c90c63233b5512b7faa93733e2683ad25df21`. `top_level_IDs.csv`: 225382 data rows, same header and width, SHA256 `572ed2e62887e64a482020368adc1806b21eae5b0253e9e2b8c5e0cb8bcd2d3d`. Table S1 workbook: 11 sheets, SHA256 `51b9089bafbb17a5c176282250b8d5cd90fcdc103d16086b14d3fdfe4d90ee7f`; includes Demographic Table, CellRanger Metrics, Hashing Strategy, Hashtag information, QC_Clusters, QC_tech, QC_gender, QC_region, QC_diagnosis, QC_ID and QC_donor-region. Row counts do not establish unique cell identifiers or successful joins. Next inspect identifier formats and author preprocessing conventions, then validate one library join with explicit match and ambiguity rates before cohort analysis. No individual records exported and no new expression estimates calculated in this audit.

### Annotation key audit: negative join result (2026-12-04)
[Workflow 47440688149](https://github.com/MarcelMolitor/marcelmolitor.github.io/actions/runs/47440688149) confirmed 215680 unique microglia annotation keys and 225382 unique top-level keys, with no duplicates in either table. Most keys have a library-plus-numeric-ID shape (e.g. PM<n>-<n>), rather than a recognizable raw nucleotide barcode. For PM051 (3106 raw barcodes) and PM057 (1634 raw barcodes), all five tested candidate transformations (raw, library prefix/suffix with underscore or colon) yielded zero matches in both tables. This is a technical negative result, not evidence of absent microglia or transcripts. Do not infer a mapping from numeric suffixes or matrix column order. Inspect author preprocessing and identifier generation code and seek a documented barcode-to-cell-ID crosswalk before any cell-type-specific inference.

### Author identifier generation code inspected (2026-12-04)
Pinned upstream commit `d54e6fc33141b57896f000b7f7202cf540753f63`, [functions](https://github.com/jtuddenham/single-cell-microglia-v2/blob/d54e6fc33141b57896f000b7f7202cf540753f63/Preprocessing%20and%20Clustering/clustering_diffex_functions.R) and corresponding pipeline. `aggfilter_nonhash` (lines 20–29) assigns library plus one-based matrix-column index before mitochondrial and UMI filtering, preserving original barcodes separately. `aggfilter_hash` (lines 91–134) intersects RNA/HTO barcodes, filters and constructs a Seurat object before assigning numeric IDs; reproducing this route requires exact preprocessing and ordering. The pipeline selects the hashing branch using sequencing IDs in Table S1 sheet 3. Thus numeric IDs are not universally raw matrix positions. Before attempting joins, establish PM051/PM057 branch membership from the workbook, verify the original input matrix and Read10X_h5 ordering, reproduce applicable preprocessing, and check annotation membership and consistency. No mapping or new expression estimates have yet been established.

### Nonhash positional join QC concordance (2026-12-04)
[Branch audit run 47440943340](https://github.com/MarcelMolitor/marcelmolitor.github.io/actions/runs/47440943340) established that PM051 and PM057 are nonhash libraries with unique annotation indices within the original matrix bounds. [QC concordance run 47441123577](https://github.com/MarcelMolitor/marcelmolitor.github.io/actions/runs/47441123577) verified pinned inputs and reconstructed author filters.

| Library | Author QC reconstructed | Top-level annotations | Microglia annotations | Top-level outside QC | Microglia outside QC | Microglia outside top-level |
|---|---:|---:|---:|---:|---:|---:|
| PM051 | 2635 | 2635 | 2459 | 0 | 0 | 0 |
| PM057 | 1287 | 1287 | 1141 | 0 | 0 | 0 |

Equal counts and zero top-level annotations outside the reconstructed QC set imply exact set concordance for the candidate positional joins in these two libraries. Mitochondrial cutoffs were 19.373171% and 20.843904%, respectively. This is strong technical consistency evidence, not independent proof of matrix column ordering, cell identity or donor-level biological validity. Next compare raw H5 column order with the original Seurat Read10X_h5 implementation, and independently reproduce the join using the author reader before reporting cluster-specific target counts. No new target expression results calculated in this step.

### Provisional annotated microglia expression pilot (2026-12-04)
[Successful workflow 47441343548](https://github.com/MarcelMolitor/marcelmolitor.github.io/actions/runs/47441343548); [aggregate results](gse204702-microglia-pilot-results.json). The exact QC concordance gate passed for both libraries. Positional mapping remains provisional; independent reader/order verification pending.

| Library | Additional RNA UMI minimum | Eligible annotated barcodes | GPR55+ | CNR1+ | CNR2+ | GPR55/CNR2 both+ |
|---|---:|---:|---:|---:|---:|---:|
| PM051 | 0 | 2459 | 0 | 4 | 4 | 0 |
| PM051 | 1000 | 2364 | 0 | 4 | 4 | 0 |
| PM051 | 2000 | 1894 | 0 | 3 | 4 | 0 |
| PM057 | 0 | 1141 | 3 | 0 | 4 | 0 |
| PM057 | 1000 | 1114 | 3 | 0 | 4 | 0 |
| PM057 | 2000 | 1004 | 3 | 0 | 4 | 0 |

At the common >=1000 RNA UMI threshold, three of nine GPR55-positive barcodes from the earlier all-barcode pilot fall within the provisional microglia assignments. All three are in PM057, each with a single target UMI, and remain at >=2000. No double detection. These sparse transcript observations cannot establish receptor protein, disease differences, absence in PM051, or independent biological validation. The thresholds are depth sensitivity filters, not independent samples. No cluster-specific or donor-level conclusions. Next verify positional mapping independently and assess ambient RNA and cell-state labels before expansion.

### Post-result population contrast (2026-12-04)
[Successful workflow 47441593049](https://github.com/MarcelMolitor/marcelmolitor.github.io/actions/runs/47441593049); [aggregate JSON](gse204702-population-contrast-results.json). The same two matrices and provisional positional assignments were partitioned into microglia, other author-annotated cells and barcodes outside author QC. No additional RNA minimum in this table.

| Library | Population | Barcodes | GPR55+ | CNR1+ | CNR2+ |
|---|---|---:|---:|---:|---:|
| PM051 | Microglia | 2459 | 0 | 4 | 4 |
| PM051 | Other annotated | 176 | 2 | 18 | 3 |
| PM051 | Outside author QC | 471 | 1 | 4 | 0 |
| PM057 | Microglia | 1141 | 3 | 0 | 4 |
| PM057 | Other annotated | 146 | 3 | 0 | 0 |
| PM057 | Outside author QC | 347 | 0 | 0 | 2 |

GPR55 detection fraction is descriptively higher in other annotated cells in each library at all three additional RNA minima (0, 1000, 2000). Pooled descriptive rates at minimum 0 are 3/3600 versus 5/322 (0.0833% versus 1.5528%; crude ratio 18.63). Pooling is not donor-level inference. Other annotated cells comprise heterogeneous populations; excluded barcodes are not an interpretable cell population. No GPR55/CNR2 double detection across these groups. Sparse counts, depth differences, ambient RNA, cell composition, provisional column mapping and post-result selection limit interpretation. No enrichment test, disease comparison, receptor protein claim or independent replication. Next resolve actual top-level cluster identities and verify the original reader ordering, then prespecify donor-stratified analysis in additional independent libraries.

### Post-result cluster contrast (2026-12-04)
[Successful workflow 47441796898](https://github.com/MarcelMolitor/marcelmolitor.github.io/actions/runs/47441796898); [aggregate JSON](gse204702-cluster-contrast-results.json). Ninety cluster-library-threshold summaries; separate original annotation namespaces retained. At no additional RNA minimum, all eight GPR55-positive author-QC barcodes occur in four cluster-library groups: PM051 top-level 14 (2/166, 3 UMIs); PM057 top-level 9 (3/133, 3 UMIs), microglia 2 (1/100, 1 UMI), microglia 3 (2/75, 2 UMIs). All eight remain at minimum 2000 RNA UMIs. PM051 top-level 14 also has 18 CNR1-positive and 3 CNR2-positive barcodes at minimum 0; no GPR55/CNR2 double detection in any annotated cluster. These are post-result sparse descriptive observations, not cluster enrichment tests. Cluster IDs are original numeric labels, not verified biological names; absent cluster-library groups are not zero expression. Provisional positional mapping, ambient RNA, doublets, depth, donor dependence and lack of independent replication remain unresolved. Next verify author cluster nomenclature and mapping independently; freeze prospective endpoints before additional library analysis.

### Published microglia cluster nomenclature crosswalk (2026-12-04)
The pinned [author pipeline](https://github.com/jtuddenham/single-cell-microglia-v2/blob/d54e6fc33141b57896f000b7f7202cf540753f63/Preprocessing%20and%20Clustering/clustering_diffex_pipeline.R) explicitly maps original microglia CSV IDs 0..11 to Seurat labels 1..12 before differential expression. Accordingly, provisional PM057 CSV cluster 2 (1/100 GPR55-positive) corresponds to pipeline label 3, and CSV cluster 3 (2/75) to label 4. In the [original article](https://doi.org/10.1038/s41593-024-01764-7), cluster 3 has an intermediate homeostatic-like expression profile and cluster 4 belongs to a metabolic/immune-response-associated branch. This is a source-based interpretation of the author's labels, not a demonstration of these programs in the three GPR55-positive barcodes. Confirm published figure nomenclature with supplementary marker tables before final biological labeling. Do not apply the +1 mapping to top-level IDs 9 or 14; their biological identities remain unresolved. No new expression counts calculated; positional mapping and independent biological replication remain pending.

### Post-result marker context (2026-12-04)
[Successful workflow 47442097934](https://github.com/MarcelMolitor/marcelmolitor.github.io/actions/runs/47442097934); [aggregate JSON](gse204702-marker-context-results.json). At >=1000 RNA UMIs, all three GPR55-positive provisional microglia barcodes (PM057, CSV clusters 2 and 3) also detect APOE, TREM2, CX3CR1, AIF1, C1QA, TYROBP and HLA-DRA. P2RY12 and TMEM119 each occur in two of three, ABCA1 in one; LPL and IL1B in none. The markers are not exclusive to these barcodes: for example, APOE and HLA-DRA were detected in all 98 and 73 GPR55-nondetected comparator barcodes in the respective clusters. In CSV cluster 3 the two detected barcodes have aggregate APOE CPM 11188.33 versus 5171.97 in 73 comparators; in CSV cluster 2 the corresponding single barcode has 2537.15 versus 4467.10 in 98 comparators. Thus the directions differ by cluster and no consistent APOE elevation is established. These are sparse post-result descriptions, not differential expression, functional interactions or validated cell-state associations. Provisional positional mapping, ambient RNA, depth and donor-level replication remain unresolved. Next prioritize independent reader/order verification and prospective additional donor analysis rather than further post hoc marker selection.

### Prospective additional-donor feasibility results and depth sensitivity
[Run 47444092765](https://github.com/MarcelMolitor/marcelmolitor.github.io/actions/runs/47444092765); [archived results](gse204702-prospective-results.json). All ten frozen libraries passed mapping and exact author QC set concordance. Only four met the prespecified minimum of 20 barcodes per comparison group at >=1000 RNA UMIs: zero positive directions, one negative direction (-0.613079 percentage points), three zero-zero ties. Below five eligible donors: feasibility only, no primary median or confirmatory inference. The exploratory higher detection outside microglia was not reproduced in eligible libraries.

| Additional RNA UMI minimum | Microglia barcodes | GPR55+ | CNR1+ | CNR2+ | Donors with GPR55+ | Donors with CNR1+ | Donors with CNR2+ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 15905 | 11 | 1 | 28 | 3 | 1 | 9 |
| 1000 | 12036 | 10 | 1 | 24 | 2 | 1 | 8 |
| 2000 | 6460 | 7 | 1 | 13 | 1 | 1 | 6 |

At >=1000, GPR55-positive microglia occur in MA001 CSV clusters 0 (1/329), 1 (5/424), 2 (1/158), 3 (2/177), and PM023 CSV cluster 1 (1/294). Every positive has one target UMI. At >=2000, only MA001 clusters 1 and 3 retain positive barcodes. No GPR55/CNR2 double detection at any threshold. These secondary summaries use all ten libraries, not just primary-eligible donors; pooled counts are descriptive only. Different detection frequencies do not establish comparative receptor abundance or activity. Sparse counts, assay sensitivity, ambient RNA, cell composition and donor heterogeneity remain limitations. The observed concentration in MA001 warrants independent investigation, not a causal explanation. No additional libraries selected after outcomes.

### Post-outcome donor concentration and depth audit
Using the archived prospective results at >=1000 RNA UMIs, MA001 contributes 1468/12036 eligible microglia barcodes (12.20%) but 9/10 GPR55-positive barcodes (90%). The pooled descriptive detection rate is 10/12036 (0.0831%); excluding MA001 it is 1/10568 (0.00946%). MA001 alone has 9/1468 (0.6131%). Mean RNA UMI depth in MA001 is 3427.83, highest of the ten libraries; the other positive library PM023 has 1446.23, lowest of the ten. Aggregate depth does not establish a causal explanation, and CPM normalization cannot eliminate detection bias. This is post-outcome leave-one-library-out sensitivity, not a prespecified inferential endpoint. No donor excluded from the archived prospective results. No new expression data examined. Next compare library-level technical metadata and independently evaluate contamination using unfiltered matrices if available; avoid fitting multivariable models to two positive donors.

### Post-outcome chemistry follow-up design
Technical metadata audit [run 47444702243](https://github.com/MarcelMolitor/marcelmolitor.github.io/actions/runs/47444702243) found MA001 was the only v3 library among ten prospective donors; nine other libraries used v2. The descriptive GPR55 detection fractions at >=1000 RNA UMIs were 9/1468 versus 1/10568, respectively; chemistry is completely confounded with MA001 in that comparison. CellRanger metric joins were unresolved. The [chemistry inventory](gse204702-chemistry-inventory-results.json) identified six remaining metadata-resolved nonhash donor candidates (one v2, five v3). All six were frozen in [follow-up selection](gse204702-chemistry-followup-selection.json) before their expression outcomes were inspected. Use identical reader, hash, QC and endpoint gates as the prior analysis; retain failures, no replacements. This separate exploratory extension was motivated by observed outcomes, not an independent confirmatory chemistry study. The reader verification run 47445055200 remains pending at this audit. No additional target data inspected.

### Exploratory chemistry extension results
[Run 47445701092](https://github.com/MarcelMolitor/marcelmolitor.github.io/actions/runs/47445701092), [archived results](gse204702-chemistry-followup-results.json). All six additional libraries passed reader/checksum and exact author QC gates. At >=1000 RNA UMIs, microglia GPR55 detection was PM030 0/842, PM036 6/1566, PM040 5/816, PM045 5/3820, PM053 3/890, PM075 0/1225; 19/9159 overall. Four libraries met the comparison group minimum: three positive directions (other minus microglia), one zero-zero tie. This separate exploratory extension does not rescue the original prospective feasibility endpoint. Across all 18 examined donors, including the two exploratory pilots, v2 has 1/11410 GPR55-positive microglia barcodes (1/10 donors detected) and v3 has 31/13263 (6/8 donors detected), at >=1000 RNA UMIs. These pooled summaries are descriptive and chemistry is confounded with donor, sampling and other technical factors. All 19 new microglia-positive barcodes contain one GPR55 UMI; no GPR55/CNR2 double detection at this threshold. No causal chemistry effect or receptor activity established. A separate unrelated quality-workflow log retrieval failed after successful archive creation; the chemistry calculation and archive were retrieved successfully.
