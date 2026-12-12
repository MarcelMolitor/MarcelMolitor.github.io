# MOL-AGE-001 — Buckley sample-label / age provenance audit

**Date:** 2026-12-12  
**Scope:** one technical provenance check; no expression analysis, feature selection, clock fitting, or protocol change.

## Question

Do the published Buckley preprocessing scripts reproduce the age labels attached to the 28 sample labels in the existing MOL-AGE-001 audit, and does that establish animal-level identity?

## Sources inspected

- Buckley et al., *Nature Aging* (2023), DOI: https://doi.org/10.1038/s43587-022-00335-4. The paper describes 28 male mice across four independent cohorts, ages 3.3–29 months.
- Public analysis repository: https://github.com/sunericd/svz_singlecell_aging_clocks
- Batch 1 processing script: https://github.com/sunericd/svz_singlecell_aging_clocks/blob/main/00_core/00_multiseq_aging/Batch1_4SVZ_2019_09/3.Seurat/seurat_part1.R and https://github.com/sunericd/svz_singlecell_aging_clocks/blob/main/00_core/00_multiseq_aging/Batch1_4SVZ_2019_09/3.Seurat/seurat_part2.R
- Batch 2 scripts: https://github.com/sunericd/svz_singlecell_aging_clocks/tree/main/00_core/00_multiseq_aging/Batch2_8SVZ_2019_12/3.Seurat
- Batch 3 scripts: https://github.com/sunericd/svz_singlecell_aging_clocks/tree/main/00_core/00_multiseq_aging/Batch3_8SVZ_2020_03/3.Seurat
- Batch 4 scripts: https://github.com/sunericd/svz_singlecell_aging_clocks/tree/main/00_core/00_multiseq_aging/Batch4_8SVZ_2020_11/3.Seurat
- Existing local repository evidence: `research-notes/mol-age-001-buckley-raw-audit-results-2026-12-11.json`, blob SHA `078c6946c9bc2ad7979a6c0a18753782013d24ad`.

## Method

The original R scripts assign ages explicitly to the four Batch-1 labels. For Batches 2–4, they derive age from the LMO/hash label using batch-specific regular expressions and remove the trailing nucleotide barcode. The accompanying Python script independently reproduces those transformations against the existing audit JSON and checks:
1. exactly 28 sample-label rows;
2. uniqueness of each (processing batch, sample label) pair;
3. expected per-batch row counts (4, 8, 8, 8);
4. exact agreement between parsed and stored `age_continuous`.

## Result

**Parser test: PASS on the 28-row fixture transcribed from the existing audit JSON.**  
28 sample labels; 28 unique batch/label pairs; Batch-1=4, Batch-2=8, Batch-3=8, Batch-4=8; zero age mismatches.

This is a technical reproduction of label-to-age parsing, not an expression result.

## Interpretation and limits

- The paper independently reports N=28 male mice and four independent cohorts. The processing repository has four dated Batch-1…Batch-4 directories, and the existing AnnData-derived audit records 28 labels across four `orig.ident` groups.
- The LMO/hash strings are multiplexing labels. The `BC` prefix must **not** be treated as a unique animal identifier: the same barcode-like strings recur in different processing batches. The batch field is therefore essential to disambiguate labels.
- Reproducing age from a hash label does **not** prove the animal identity, animal-to-library chain of custody, cohort assignment, or sample-level independence. The currently inspected public scripts do not provide an explicit stable animal ID crosswalk for every label. The manuscript's cohort-level design statement does not by itself resolve that crosswalk.
- Consequently, no per-cell inference, donor-level pseudobulk, age model, or independent replication is authorized by this audit. Preserve the existing provenance gate until a source table or raw metadata explicitly links each label to an animal and cohort.
- Existing raw-audit evidence also says the processed matrix values are non-integer; integer-ness is not a criterion for this sample-identity audit, and this work does not relabel that matrix as raw molecular counts.

## Reproduction

Run from the repository root:

```bash
python3 research-notes/mol-age-001-buckley-hash-age-provenance-audit-2026-12-12.py research-notes/mol-age-001-buckley-raw-audit-results-2026-12-11.json
```

The test executed during preparation used the 28 sample rows returned by the existing JSON audit. It returned PASS with 0 mismatches. Re-run the command against the checked-in JSON to verify the exact file in the current checkout.

## Decision

**PIVOT / provenance gate remains open.** Age parsing is reproducible; animal-level identity and cohort crosswalk are not established by this check. Next decisive source: locate a published supplementary sample table or raw sequencing metadata that maps all 28 hash labels to stable animal/sample identifiers and cohorts. Do not start the biological model before that evidence and the remaining protocol gates are met.

## Rights / disclosure

This artifact contains no raw sequencing data or personal data. It links to third-party study data and scripts without redistributing them. The original analysis repository's reuse license was not established in this audit; the new parser is independently authored for this metadata check. AI assistance was used to inspect sources and draft/test the parser; this is not external review or independent biological replication.
