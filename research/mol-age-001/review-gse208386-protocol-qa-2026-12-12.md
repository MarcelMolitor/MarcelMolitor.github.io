# Supplemental quality review — GSE208386 protocol and source-bias coverage

- Review date: 2026-12-12
- Role: research-development / internal AI quality control
- Target protocol revision: `validation-protocol-gse208386-2026-12-12.md`
- Target blob SHA reviewed: `2c75d21157c40313c8237bc303cb164b05e79081`
- Companion review checked: `review-gse208386-primary-source-2026-12-12.md`, blob SHA `c808d45be4f71eb4d9324be587b12fe6cce0e8bc`
- Scope: source-level bias and inference audit only. No raw-data download, competing analysis, protocol amendment, result release or external contact.

## Search strategy and source verification

Targeted exact-identifier search for DOI `10.1038/s43587-023-00479-x`, PMID `37697166`, GEO `GSE208386`, and linked correction DOI `10.1038/s43587-024-00571-w` / PMID `38200274`. Inspected the publisher version-of-record page, its Fig. 4 text/legend, GEO series/sample metadata and correction notice. The article's methods/reporting statements were checked for blinding and distribution assumptions.

Primary sources:
- Article, DOI 10.1038/s43587-023-00479-x; PMID 37697166: https://doi.org/10.1038/s43587-023-00479-x
- Publisher correction, DOI 10.1038/s43587-024-00571-w; PMID 38200274: https://doi.org/10.1038/s43587-024-00571-w
- GEO GSE208386: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE208386

## Findings

1. **Dataset attribution is supported.** The primary article explicitly states that bulk RNA-seq compared LPS-treated and PBS-treated microglia at 3, 14 and 24 months (Fig. 4f); Fig. 4c reports n=3–5 mice per group. GEO GSE208386 is the bulk RNA-seq series and contains the corresponding female LPS/PBS sample records. This is mouse evidence, not human replication. The six-library scRNA-seq experiment belongs to GSE207932, not GSE208386.
2. **A material bias item is missing from the prior review's bias summary.** The article's reporting statement says bulk RNA-seq, scRNA-seq and ATAC-seq collection/analysis were not blinded to experimental conditions. It also says data distribution was assumed normal but was not formally tested. These should be added to any future interpretation of the original study's DEG comparisons and to the risk register for any reanalysis. This does not invalidate the dataset, but it increases concern about analytic/observer flexibility and the suitability of unverified parametric assumptions at small group sizes.
3. **Correction status remains narrow.** The publisher correction changes only the grant number in acknowledgements (3217095 to 32170958). The inspected notice does not correct methods, sample sizes, figures or results and is a correction, not a retraction. This is a targeted check, not a guarantee of future status.
4. **No new ECS-panel effect is established.** Neither the paper's DEG totals nor the GEO sample labels provide an independently calculated effect for the fixed nine-gene panel. No expression effects, confidence intervals, p-values or FDR values were calculated in this review.

## Statistical and reproducibility implications

- Original reported group sizes are small (n=3–5); the source states normality was assumed, not tested, and omics analysis was not blinded.
- The GEO supplementary matrix filename includes `after_combatseq`; sample metadata also describes SVA batch correction and RSEM-derived expression. The actual matrix bytes, value scale and processing chain must be inspected before choosing a count-likelihood model. Do not treat the file as raw integer counts or apply another batch correction by filename alone.
- Sample-to-animal mapping, possible pooling/repeated measures, batch estimability and matrix provenance remain unresolved in the target protocol. GEO sample count is not proof of independent animals.
- Published DEG counts (2,435 at 3 months and 1,507 at 24 months) are source-paper outputs under its own pipeline and thresholds, not independent MOL-AGE-001 estimates.
- No null effect was tested; absence of a computed result is not a null finding.

## Human / animal / cell evidence and counterevidence

- Human: none in this source.
- Animal: female and male mouse microglia; the LPS age comparison described in Fig. 4 is female and uses three ages.
- Cell: microglia assays; scRNA-seq cells are nested within animals/libraries and cannot be treated as independent biological replicates.
- Counterevidence/limitations: the study reports weaker/compromised aged-microglia LPS response rather than an exaggerated response; small groups, unblinded omics analysis, untested normality, and unresolved sample provenance constrain reanalysis and generalization.

## Decision

**GO** for bounded metadata and matrix-provenance inspection only.

**NO-GO** for inferential expression modeling, age-clock fitting, causal claims or public result statements until the existing provenance, biological-unit, matrix-scale, batch and prospective-protocol gates are resolved. No protocol change is authorized by this review.

## Rights, AI disclosure and review status

The publisher marks the article and correction CC BY 4.0; this note links and paraphrases rather than reproducing article figures/tables. GEO/SRA files retain their own applicable terms; no blanket license is asserted. This is an AI-assisted internal quality review, not external peer review, independent biological replication or a second independent analyst. No external reviewer was contacted. DOI 10.1111/j.1476-5381.2011.01673.x is unrelated to this dataset-specific source check and was not assessed here; it must not be inferred to be retracted or clear from this note.

## Reproducibility checklist

- Source identifiers and exact target revision: recorded above.
- Raw data checksums / executable analysis / software versions: not applicable; no data analysis performed.
- Statistical results / uncertainty: none computed.
- Protocol deviations: none; this is review-only.
- External review / independent replication: not performed.
