# GSE204702 prospective validation protocol (v1.0)

Frozen 2026-12-04, after exploratory PM051/PM057 results and before analysis of additional libraries under this protocol. This is a timestamped repository protocol, not an externally registered preregistration.

## Question
Does the descriptive direction of GPR55 RNA detection (other author-annotated cells versus microglia) recur across additional independent donor libraries?

## Eligibility and selection
Use the pinned author repository d54e6fc33141b57896f000b7f7202cf540753f63 and GEO GSE204702. Exclude exploratory PM051 and PM057 and any libraries from their donors. Resolve donor identity and sequencing IDs using the author metadata; exclude ambiguous or pooled/hash libraries from this first validation stage. Inventory all eligible nonhash libraries before inspecting target expression; sort by GEO accession and select up to 10 distinct donors, taking the first eligible library per donor. Publish the selection manifest, exclusions and metadata provenance before examining outcomes. If fewer than five independent donors qualify, report feasibility only.

## Mapping gate
Verify H5 file hashes, unique raw barcode ordering against the original Seurat Read10X_h5 reader, author nonhash numbering and exact agreement of reconstructed QC and top-level annotation sets; require microglia annotations to be a subset. Fail closed on any mismatch. Record reader version and feature modality. Do not silently substitute another library for a failed mapping.

## Primary endpoint
Within each eligible donor library, compare GPR55-positive fraction (raw target UMI > 0) in author-annotated microglia versus other author-annotated cells at >=1000 total gene-expression UMIs. Require both groups to contain at least 20 eligible barcodes; report failures and zero-zero pairs. Report all donor-level numerators, denominators, percentage-point differences (other minus microglia), and median difference across eligible donors. Do not pool cells for inferential tests. No confirmatory significance claim planned at this feasibility stage.

## Secondary descriptive endpoints
Repeat at additional minima 0 and 2000; report raw target UMI counts and CPM, CNR1/CNR2 detection and GPR55/CNR2 co-detection. Report microglia CSV clusters 2 and 3 separately, alongside all remaining clusters, without treating absent cluster groups as zero. Marker panel from the pilot is exploratory only. No additional target selection based on observed results.

## Interpretation
Detection is not receptor protein or activity. Sparse counts, sequencing depth, ambient RNA, doublets, tissue composition and donor dependence are limitations. Filtered matrices alone do not establish ambient contamination rates. No disease or causal comparisons. Report discordant and null observations. Preserve raw aggregate results, scripts, checksums and workflow logs. Amendments must be dated and distinguish pre-outcome decisions from post-outcome exploration.

## Implementation audit
The prospective endpoint module passed all six synthetic regression tests in [run 47443719566](https://github.com/MarcelMolitor/marcelmolitor.github.io/actions/runs/47443719566), workflow commit `a6e9d76b56769558adc9bcb73c54c639c85035d9`. Tested primary difference, minimum group size, zero-zero pairs, invalid annotation subset, invalid UMI counts and inconsistent array lengths. These tests validate selected software behavior only, not biological findings or the real-data mapping. The independent reader verification [run 47443096392](https://github.com/MarcelMolitor/marcelmolitor.github.io/actions/runs/47443096392) was still in progress at this audit; no prospective expression outcomes were examined. Frozen selection and endpoints remain unchanged.

## Reader verification audit
Run [47443096392](https://github.com/MarcelMolitor/marcelmolitor.github.io/actions/runs/47443096392) passed all twelve libraries using Seurat 6.0.1 and hdf5r 1.3.16. Direct H5 and Seurat barcode sequences were identical and unique; each matrix was gene expression only. [Archived checksums and results](gse204702-reader-verification.json). The tested Seurat version is not asserted to be the original study version. Author QC set concordance remains mandatory for each new library. No prospective target outcomes examined.
