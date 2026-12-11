# Independent AI quality review — GSE208386 feasibility note

- Review date: 2026-12-11
- Reviewed artifact: `research/mol-age-001/gse208386-independent-bulk-feasibility-2026-12-11.md`
- Exact reviewed blob SHA: `42a4ada7aaee0db02402159e46624f912d2406ff`
- Source commit: `422fd226ce952c08fef1ed180af66aaf79d884c1`
- Review type: internal AI-assisted source/method review; **not external peer review**.
- Scope: one dataset-feasibility artifact only; no expression reanalysis and no protocol amendment.

## Primary-source cross-check

1. NCBI GEO GSE208386: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE208386
   - Public accession; title “Bulk RNA-seq of microglia at different ages”; organism *Mus musculus*; 64 samples; platform GPL23479 (BGISEQ-500).
   - GEO design states purified microglia from female and male mouse brains, ages 3–24 months.
2. Li et al., *Nature Aging* (2023), DOI: https://doi.org/10.1038/s43587-023-00479-x ; PMID: 37697166.
   - Publisher full text and PubMed abstract/data-availability section identify GSE208386 as the bulk RNA-seq dataset.
   - The article reports sex differences and age-dependent microglial transcriptional changes. No effect size for the fixed nine-gene panel was assessed in this review.
3. Publisher correction, DOI: https://doi.org/10.1038/s43587-024-00571-w ; PMID: 38200274.
   - Correction is limited to a grant-number typo in the Acknowledgements (3217095 corrected to 32170958). The correction record does not report a change to the dataset, analyses, results, or conclusions.
   - The reviewed publisher/PubMed records identify a correction, not a retraction. This is not a comprehensive global retraction-database search.

## Search strategy

Searched exact accession `GSE208386`, exact article DOI `10.1038/s43587-023-00479-x`, PMID `37697166`, and correction DOI `10.1038/s43587-024-00571-w` / PMID `38200274`; compared GEO accession metadata, publisher article/data-availability text, PubMed record, and publisher correction notice. The publisher article was available as HTML; no sample-level matrix or supplementary count file was downloaded in this review.

## Findings

- **Supported:** The accession is a public mouse purified-microglia bulk RNA-seq resource; the stated 64 samples, species, platform, sex inclusion, and age span are consistent with GEO and the primary article.
- **Supported with qualification:** It is a distinct dataset from the Buckley SVZ single-cell cohort at the assay/accession level and may be evaluated as a bulk-level external comparator. Do not call it independent biological replication until sample provenance, animal-level independence, cohort overlap, and study design are verified.
- **No detected result-level correction:** The located 2024 publisher correction changes only an acknowledgement grant identifier. It does not, on its face, invalidate the feasibility note's biological/data-source statements.
- **No effect estimate / null result:** No nine-gene expression values, effect sizes, confidence intervals, p-values, FDR values, or null findings can be inferred from this source-level audit.

## Methodological limitations and bias risks

- The article explicitly reports sex-related differences; age analyses must account for sex and inspect age-by-sex balance/interaction rather than pool sexes by default.
- GEO's 64 GSM records are not proof of 64 independent animals. Sample-to-animal mapping, possible repeated measures, and any shared cohort structure remain unverified.
- Tissue/region consistency, treatment/control composition, batch/library/run covariates, count scale, annotation release, and fixed-panel stable-ID mapping remain unresolved.
- Bulk expression cannot support single-cell detection-rate claims or cell-state-specific conclusions.
- Abstract and data-availability information establish resource identity, not all analytical details. No full sample-level provenance or count-file checksum was independently inspected here.
- No human data; this is a mouse in-vivo-derived purified-cell bulk transcriptomic resource.

## Decision

**GO only for a bounded metadata/provenance feasibility audit; NO-GO for age modeling or inferential expression analysis at this stage.** Before any model, verify each GSM-to-animal mapping, biological replicate unit, age, sex, tissue/region, treatment, batch, raw integer-count status, gene annotation and checksums. Then assess compatibility with the already approved prospective plan; any bulk-specific analysis requires prospective protocol coverage. Do not modify the fixed nine-gene panel.

## Reproducibility and rights

No raw data were downloaded, no code or statistical test was run, no model was fitted, and no external contact or deposit occurred. The primary article and correction are marked CC BY 4.0, but that license must not be assumed for GEO-hosted third-party files without checking their own terms. This review is a technical working artifact, not a research result, publication, independent biological replication, or external review.

## Evidence-stage assessment

Dataset discovery / technical feasibility only. No E1 biological result is established by this review.