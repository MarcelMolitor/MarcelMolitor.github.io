# Independent source-quality review — MOL-AGE-001 / GSE208386

- Review date: 2026-12-12
- Reviewer role: internal AI research-development quality control
- Target: `validation-protocol-gse208386-2026-12-12.md`
- Exact target blob SHA reviewed: `2c75d21157c40313c8237bc303cb164b05e79081`
- Companion metadata audit reviewed: `gse208386-gsm-strata-audit-2026-12-12.md`, blob SHA `ce30a5f85ac863e9e26e6e6ea0496cf037a3223f`
- This is not external peer review, independent biological replication, or authorization to analyze or publish results.

## Search and source method

Targeted source check of the publisher's version-of-record page and PubMed record for DOI `10.1038/s43587-023-00479-x` / PMID `37697166`; followed the publisher's linked correction DOI `10.1038/s43587-024-00571-w` / PMID `38200274`. The publisher full text, figure legends, methods and data-availability section were inspected, with emphasis on animal n, assay/library pooling, LPS dose/timing, and GEO accessions. No broad novelty search was performed because this review tests dataset-design claims, not novelty.

Primary article: https://doi.org/10.1038/s43587-023-00479-x
PubMed: https://pubmed.ncbi.nlm.nih.gov/37697166/
Publisher correction: https://doi.org/10.1038/s43587-024-00571-w
Correction PubMed: https://pubmed.ncbi.nlm.nih.gov/38200274/
GEO: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE208386

## Findings against the primary source

1. **Organism and study scope — supported.** The primary paper studies mouse microglia across 3–24 months and reports sex differences. The GSE208386 series is the bulk RNA-seq source. This is animal evidence, not human evidence.
2. **Bulk female age-matched LPS comparison — broadly supported, with provenance still unresolved.** The paper's Fig. 4 describes bulk LPS-versus-PBS comparisons at 3, 14 and 24 months and reports n=3–5 mice across groups. The protocol's GEO-derived female GSM strata (PBS 4/5/3; LPS 3/5/3) are compatible with that scale, but matching sample counts do not prove unique animals, absence of pooling, or independent biological units. Keep the provenance gate.
3. **scRNA-seq biological n — correction in the working audit is necessary and appropriate.** The paper's Fig. 2 legend reports n=5 mice per age group for the aging scRNA-seq experiment. Fig. 4's LPS-response legend reports group-specific mouse n (PBS 5/4/3; LPS 3/3/3 in the displayed sequence). Six GEO GSM libraries do not expose the individual mouse-to-library mapping. Therefore neither “one animal per GSM” nor recoverable replicate-level matrices can be inferred from GEO's six library records. The working audit's later correction properly avoids equating GSMs with animals; the exact pooling/multiplexing map remains unresolved.
4. **ATAC-seq pooling — supported.** The paper's Fig. 3 legend states n=2 ATAC-seq tests per group and that microglia from 2–3 mice were pooled for each test. The inferential unit in a reanalysis is the independently prepared pool/library, not each contributing mouse, peak, read or genomic bin. With two pools per group, estimates are fragile and animal-level variance cannot be reconstructed.
5. **LPS protocol — primary method supports 0.5 mg/kg intraperitoneal LPS and euthanasia 2 h after administration.** This does not resolve the different 1.5 h wording noted in the GSE208346 series overview. Preserve the discrepancy as assay-specific metadata uncertainty; do not harmonize it by assumption.
6. **Published effects are not MOL-AGE-001 results.** The article reports age-dependent LPS responses and DEG counts (including 2,435 at 3 months and 1,507 at 24 months in its reported bulk comparisons). These are the original authors' analyses under their own pipeline and thresholds, not a reanalysis of the fixed nine-gene panel. No gene-specific effect estimate for the MOL-AGE-001 panel is established by this source audit.
7. **Correction / retraction status.** The publisher correction dated 2024-01-10 changes only an acknowledgement grant number (3217095 to 32170958). It does not report a correction to sample sizes, figures, methods or results. The primary article is listed as a journal article and the linked notice as a publisher correction/erratum, not as a retraction in the inspected publisher/PubMed records. This is a targeted status check, not a guarantee against future notices.

## Statistical and reproducibility assessment

- No raw expression matrix, FASTQ, or supplementary workbook was downloaded or reanalyzed in this review.
- No new effect sizes, confidence intervals, p-values, adjusted p-values, FDR values, or null effects were computed.
- The paper's reported DEG counts and figure-level tests cannot substitute for an independently specified reanalysis. The GEO matrix filename includes `after_combatseq`; matrix scale and processing must be inspected before selecting a count-likelihood model or considering any further batch adjustment.
- A female-only age-by-treatment model remains a candidate design, not a finalized formula. Biological unit mapping, pooling, batch estimability, matrix scale/annotation, and prospective coverage of the bulk analysis remain gates.
- The single-cell companion can support descriptive state/context work only to the extent allowed by its actual sample-level replicate mapping; cells are not independent biological replicates.
- The ATAC companion is exploratory pool-level evidence. Cross-assay matching at animal level is not established.
- The article is a mouse study. It does not supply human replication for MOL-AGE-001.

## Bias, counterevidence and limitations

Potential design constraints include small group sizes, unequal group sizes, sex-restricted LPS comparisons, missing male LPS groups, uncertain sample-to-animal linkage, pooled ATAC libraries, possible batch confounding, and the early 2-hour post-LPS collection window. The paper itself notes that the attenuated response may reflect an early response rather than a peak. These issues limit generalization and power for age-by-treatment interaction estimates. The article's reported findings are not a substitute for independent replication in another cohort.

No direct contradiction was found between the primary paper and the protocol's conservative no-model decision. The key unresolved discrepancies are provenance/library mapping and the 1.5 h versus 2 h assay timing description.

## Decision

**GO:** retain GSE208386 for bounded provenance and matrix-feasibility work only.

**NO-GO:** inferential expression modeling, age-model construction, causal claims, or public result statements until the stated data provenance, biological-unit, matrix and prospective-protocol gates are resolved. No protocol amendment is implied.

## Next decisive checks

1. Resolve each GSM → BioSample → SRA run → individual animal/pool mapping using primary sample metadata and study methods.
2. Inspect the supplementary matrix bytes, dimensions, value scale, integer properties, annotation and preprocessing history; record SHA-256.
3. Reconcile assay-specific LPS timing from the primary methods and GEO records.
4. Verify the unchanged nine-gene panel's coverage before any model.
5. Freeze a protocol-compliant model and multiplicity plan before examining candidate-gene outcomes.
6. Obtain a genuinely independent methods review before any release decision.

## Rights, AI disclosure and release boundary

The primary article and correction are publisher-marked CC BY 4.0; this review paraphrases rather than redistributes article figures or tables. GEO/SRA data remain governed by their own source terms; no blanket license is asserted for those data. This note is an AI-assisted internal quality review and must not be described as external peer review. It is a technical working artifact, not a formal research-result release. No website catalogue, publication registry, Zenodo, ORCID, journal submission, social announcement, or external contact was changed or authorized.
