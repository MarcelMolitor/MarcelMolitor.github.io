# FAAH rs324420 in the ARIC eicosanoid GWAS — contextual evidence audit

**Date:** 2026-12-12  
**Project:** MOL-FAAH-002 / broader lipid-context evidence  
**Evidence class:** independent cohort; different lipid class; contextual support only

## Source

Rhee EP et al. (2023), “A genome-wide association study identifies 41 loci associated with eicosanoid levels.” *Communications Biology* 6:792. DOI: 10.1038/s42003-023-05159-5. PMID: 37524825. PMCID: PMC10390489. Open access CC BY 4.0.

Full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC10390489/

## Study design and cohort

The study analysed 8,406 ARIC participants (6,496 self-identified European American and 1,910 self-identified African American participants). Plasma profiling covered 223 eicosanoids and related metabolites. The GWAS tested additive genetic models and applied a multiple-trait genome-wide significance threshold of P < 2.24×10^-10.

## FAAH rs324420 result

Table 2 reports:
- Locus: FAAH
- Variant: rs324420
- Position/alleles as reported: chr1:46405089:C:A
- Associated analytes: 13,14-DiHDPA; 16,17-DiHDPA; 19,20-DiHDPA_b
- Beta: -0.14
- SE: 0.02
- P: 1.20×10^-14
- EA CAF: 0.20; AA CAF: 0.37 (the coded allele/frequency definition must be confirmed from the supplementary metadata)
- Variant consequence: missense

This passes the study's stated P < 2.24×10^-10 threshold. The table presents one locus/analyte-group association; before any deeper interpretation, the exact analyte coding and whether the same estimate is shared across the listed related analytes must be checked against Supplementary Data 2.

## CYP4F2 context in the same study

Table 2 separately reports CYP4F2 rs2108622 for 8-iso-PGF1a, 8-iso-PGF1b and PGF1beta_a:
- Beta -0.22
- SE 0.02
- P 6.77×10^-32
- EA CAF 0.28; AA CAF 0.09
- Missense variant

This shows that both FAAH and CYP4F2 loci appear in this broad eicosanoid GWAS, but for distinct analyte groups. It does not show the same FAAH-versus-CYP4F2 substrate split observed in the JHS N-oleoyl amino-acid study.

## Interpretation boundaries

1. These are eicosanoids/oxylipins, not N-oleoyl amino acids or N-acylethanolamines. This is not a direct replication of MOL-FAAH-002.
2. ARIC provides an additional human cohort in which rs324420 is associated with a different lipid-metabolite group. This supports broader lipid-metabolism relevance, not the specific JHS head-group hypothesis.
3. The direction/effect allele must be confirmed from the full supplementary metadata before cross-study direction comparisons. Do not compare beta signs without allele harmonization.
4. The HCHS/SOL–ARIC N-oleoyltaurine publication also includes ARIC participants; these ARIC datasets must not be counted as separate independent replications without checking sample overlap and source cohort.
5. The three DiHDPA-related labels and suffix “_b” require analyte-level mapping to the authors' Supplementary Data 1/2 before mechanistic interpretation.
6. No causal effect, FAAH enzymatic mechanism, or clinical implication is established by this association alone.

## Decision

**GO:** retain as independent-cohort contextual evidence for rs324420 associations with another lipid-metabolite class; inspect Supplementary Data 1/2 and harmonize allele coding.

**NO-GO:** count as replication of the N-acyl amino-acid hypothesis, combine its beta with JHS N-oleoyl traits, or infer a shared biochemical mechanism.

## Sources

- Rhee et al. 2023 full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC10390489/
- DOI: https://doi.org/10.1038/s42003-023-05159-5
- Tanzo et al. 2023 JHS N-acyl amino-acid study: https://pmc.ncbi.nlm.nih.gov/articles/PMC10318452/

## Provenance

Values above were transcribed from Table 2 in the published article. Supplementary Data 1/2 have not yet been downloaded and audited for analyte mapping, allele coding and cohort/sample overlap. No raw-data reanalysis was performed.


## Addendum — table and allele-frequency interpretation correction (2026-12-12)

The full PMC article text was inspected directly. The FAAH rs324420 row is Table 2, row 31, and the analyte group is exactly **13,14-DiHDPA; 16,17-DiHDPA; 19,20-DiHDPA_b** (not 19,20-DiHDPA_a). The _a label occurs in a separate row for CYP3A137P/CYP3A43. The earlier provisional _a correction in conversation was itself incorrect; this addendum supersedes it.

The table columns are labelled **EA CAF** and **AA CAF**. EA and AA refer to the study's European American and African American strata; these are cohort-specific allele frequencies, not labels meaning “effect allele”. The paper reports the variant as chr1:46405089:C:A but the displayed table does not unambiguously specify the beta-coded allele. Therefore the beta of -0.14 must not be interpreted as the effect of A versus C until Supplementary Data 2 (and its allele coding) has been inspected.

The paper's 8,406 participants comprise 6,496 EA and 1,910 AA participants; association results were obtained in the two strata and combined by fixed-effect meta-analysis. The authors explicitly state that there was no independent replication cohort. These ancestry strata are not independent external replications.

The PMC record identifies one workbook, 42003_2023_5159_MOESM4_ESM.xlsx, containing Supplementary Data 1–4. It has not yet been downloaded or audited here. Consequently, analyte-specific estimates, per-stratum FAAH results, allele coding, and TWAS details remain pending. No claim is made that this workbook was successfully retrieved.


## Addendum 2 — internal analyte-suffix discrepancy in the article (2026-12-12)

A line-by-line comparison of the full-text HTML reveals an unresolved inconsistency in the publication itself:

- **Table 2**, the primary significant-locus table, assigns FAAH rs324420 to **13,14-DiHDPA; 16,17-DiHDPA; 19,20-DiHDPA_b** (beta -0.14, SE 0.02, P=1.20×10^-14).
- **Table 3**, which groups analytes with three or more significant loci, places the FAAH rs324420 row under a group header labelled **13,14-DiHDPA; 16,17-DiHDPA; 19,20-DiHDPA_a**. The Results prose immediately above Table 3 also describes the FAAH-associated group with the _a suffix.
- In contrast, the Table 3 rows for ARPC1A/ARPC1B and SULT2A1 are shown with the _a group header, whereas Table 2 assigns ARPC1A/ARPC1B and SULT2A1 to the _b analyte group. This indicates that the suffix inconsistency is not resolved by simply preferring the Table 2 label; it needs source-data inspection.

Therefore, the analyte identity attached to the FAAH association is **unresolved pending Supplementary Data 1/2**. The earlier report's single definitive _b assignment is withdrawn. Do not silently choose _a or _b, and do not infer that the same analyte group was measured identically across these rows until the supplementary workbook is checked.

The main association statistics (rs324420, beta -0.14, SE 0.02, P=1.20×10^-14; Table 2) remain transcribed as published. The study's own limitations note that unambiguous classification/identification of some eicosanoids is challenging and that some measurements may correspond to more than one isomer.

**Current decision:** retain the FAAH locus-level result as reported, but mark analyte-level mapping as unresolved. Supplementary Data 1–4 workbook (42003_2023_5159_MOESM4_ESM.xlsx) must be obtained and inspected before making analyte-specific statements.


## Addendum 3 — source-file locator and direct-text cross-check (2026-12-12)

The article's PMC supplementary-material section identifies the exact workbook as **42003_2023_5159_MOESM4_ESM.xlsx**, labelled “Supplementary Data 1–4” (213.2 KB). The PMC page exposes it at:
https://pmc.ncbi.nlm.nih.gov/articles/instance/10390489/bin/42003_2023_5159_MOESM4_ESM.xlsx

The browser tool reached the PMC “Preparing to download” endpoint, but the workbook bytes could not be retrieved into the analysis runtime in this session. The workbook is therefore **located but not downloaded or parsed**. No spreadsheet values are claimed.

The full-text comparison is now more precisely characterized:
- Table 2 explicitly assigns FAAH rs324420 to the metabolite label group ending in **19,20-DiHDPA_b** (article Table 2).
- The Results prose at the start of “Eicosanoids regulated by multiple genetic loci” names the group ending in **19,20-DiHDPA_a** and says it has significant associations at FAAH, HSD17B4, SULT2A1 and ARPC1A/ARPC1B.
- Table 3's displayed group header for the relevant block is **19,20-DiHDPA_a**, while its FAAH row itself does not repeat the analyte label. In Table 2, however, ARPC1A/ARPC1B, SULT2A1 and HSD17B4 are all assigned to the **_b** group; Table 2 separately assigns CYP3A137P/CYP3A43 to the **_a** group.
- Thus the publication has a genuine internal _a/_b mismatch across its narrative/table presentation. Table 2 alone is explicit for FAAH and says _b, but the prose/Table 3 block is inconsistent. The supplement is required to resolve the underlying analyte identities.

Additional methodological extraction from the article:
- The GWAS is a fixed-effect meta-analysis of separate EA and AA analyses, with n=6,496 and n=1,910, respectively; 8,406 total.
- Phenotypes were log2-transformed; missing values were imputed at half the minimum for each analyte; analytes missing in >50% were excluded; outliers >5 SD were winsorized.
- Residuals after adjustment for age, sex, and the first ten genetic and eicosanoid principal components were inverse-rank normalized before GWAS.
- The study notes effect sizes were highly consistent across ancestry overall, but this does not replace inspecting the FAAH-specific stratum results in Supplementary Data 2.
- The summary-level data were submitted to NHGRI-EBI GWAS Catalog under **GCP000680**. Individual-level ARIC data are not openly posted; requests require ARIC Steering Board approval. This is separate from the supplementary workbook, which is an openly listed article attachment.

**Decision:** retain the FAAH rs324420 locus association as a significant published result (beta -0.14, SE 0.02, P=1.20×10^-14), but keep analyte identity flagged as unresolved because of the internal suffix discrepancy. Do not claim the supplement was downloaded or independently reanalysed.


## Addendum 4 — GWAS Catalog identifier correction (2026-12-12)

The article states that summary-level data were submitted under **GCP000680**. Current GWAS Catalog documentation distinguishes a **GCP submission ID** from the searchable **GCST study accession**: GCP is not the identifier used to find a study on the Catalog website; studies receive GCST accessions. Therefore GCP000680 must not be treated as a GCST accession, and an FTP path must not be constructed by substituting or guessing an accession.

The current Catalog FAQ says that if a published paper cites Catalog summary statistics but no corresponding study/file can be found on the study list or FTP, users should contact gwas-info@ebi.ac.uk. The Catalog's summary-statistics documentation describes FTP paths as being keyed to GCST accessions. A search for the exact GCP ID did not surface a verified GCST accession or a downloadable ARIC summary-statistics file in this audit.

**Operational result:** the ARIC summary statistics are reported by the paper as submitted, but their public file and GCST accession remain **unresolved**. The next valid route is to search the Catalog by PMID 37524825 / title, and if no linked study with full summary statistics is exposed, request the GCST accession or public file location from GWAS Catalog support using GCP000680 and PMID 37524825. Do not claim that rs324420 has been queried in full summary statistics.

The supplementary workbook remains separately identified by the PMC article as 42003_2023_5159_MOESM4_ESM.xlsx, but its bytes were not retrieved or parsed in this session.

## Revised decision

- **Published top-locus association:** retained as reported (Table 2).
- **Analyte identity:** unresolved because of the internal _a/_b mismatch between the Results/Table 3 and Table 2 presentation.
- **Effect-allele orientation:** unresolved pending supplementary/summary-statistics metadata.
- **Full summary statistics:** unresolved; GCP000680 is a submission identifier, not a verified GCST accession.
- **Raw or summary-statistics reanalysis:** not performed.


## Addendum 5 — current PMC Cloud retrieval route identified (2026-12-12)

The previous direct PMC supplementary URL failed from the analysis runtime. PMC's official documentation confirms that the legacy FTP and Cloud distribution were retired on 26 August 2026 and that the current supported route is the world-readable S3 bucket `pmc-oa-opendata`. The current object layout stores each article version under `PMC<PMCID>.<version>/`, with its individual media/supplementary files alongside the article XML/JSON. The official README gives the HTTPS listing pattern and individual-object download pattern.

For this article, the candidate current object key is:
`https://pmc-oa-opendata.s3.amazonaws.com/PMC10390489.1/42003_2023_5159_MOESM4_ESM.xlsx`

This exact object URL was attempted via the browser and direct runtime download, but neither returned file bytes in this session. Therefore the file remains **not downloaded/not parsed**; the object key is a source-derived retrieval candidate, not a confirmed successful download. The article's publisher page independently lists “Supplementary Data 1–4 (download XLSX)” and the PMC record identifies the exact filename.

### Reproducible Windows PowerShell retrieval attempt

```powershell
$url = "https://pmc-oa-opendata.s3.amazonaws.com/PMC10390489.1/42003_2023_5159_MOESM4_ESM.xlsx"
$out = "42003_2023_5159_MOESM4_ESM.xlsx"
Invoke-WebRequest -Uri $url -OutFile $out
Get-FileHash $out -Algorithm SHA256
```

If this returns 404, the next check is the article-version prefix listing described in the official PMC AWS README; do not guess another version number or filename. If it succeeds, retain the SHA-256, inspect workbook sheet names and dimensions, then extract Supplementary Data 1–4 with exact sheet/cell provenance.

Official current access documentation:
- https://pmc.ncbi.nlm.nih.gov/tools/pmcaws/
- https://pmc-oa-opendata.s3.amazonaws.com/README.txt
- Publisher supplement listing: https://www.nature.com/articles/s42003-023-05159-5

## Current retrieval decision

The correct post-August-2026 PMC distribution pathway is now identified. Actual object existence and workbook contents remain unverified. No analyte suffix, effect allele, or stratum-specific effect has been resolved by this retrieval attempt.


## Addendum 6 — precise reconciliation of Table 2 and Table 3 (2026-12-12)

The current PMC full-text HTML was re-opened and the relevant rows were compared directly.

**Table 2 is explicit for the FAAH top-locus association:** rs324420 is assigned to **13,14-DiHDPA; 16,17-DiHDPA; 19,20-DiHDPA_b**, beta -0.14, SE 0.02, P=1.20×10^-14, EA CAF 0.20, AA CAF 0.37 (Table 2, row 31).

**Table 3 contains a systematic-looking label mismatch in the grouped presentation:**
- Its prose names the multi-locus analyte group ending in _a for FAAH, HSD17B4, SULT2A1 and ARPC1A/ARPC1B.
- In the Table 3 grouped rows, the group header _a is followed by ARPC1A/ARPC1B, SULT2A1, FAAH and HSD17B4.
- Yet Table 2 assigns all four of those loci to the _b analyte group.
- Conversely, Table 2 assigns CYP3A137P/CYP3A43 to the _a group, whereas Table 3 places that locus under the _b group.

This is stronger evidence of a Table 3 group-label/transcription inconsistency than a single FAAH typo. The most direct published association table (Table 2) explicitly says _b for rs324420. Therefore the report should present **_b as the Table 2 assignment**, and describe Table 3 as contradictory/mislabelled rather than stating that the analyte identity is wholly unknown. The actual mass-spectrometry feature/isomer identity still requires Supplementary Data 1–2 and assay annotation.

### Effect allele caution

The Table 2 columns are explicitly labelled **EA CAF** and **AA CAF**, and the variant is written chr1:46405089:C:A. The article text inspected here does not define whether the CAF columns refer to the effect allele, alternate allele, or another coded allele in the summary row. Do not call 0.20/0.37 effect-allele frequencies until Supplementary Data 2 or the original summary-statistics format confirms this. Likewise, beta -0.14 cannot yet be attributed to A versus C.

### Methods cross-check

The article Methods confirm:
- EA and AA GWAS were run separately and combined by fixed-effect meta-analysis.
- Eicosanoid values were log2-transformed; missing values were imputed at half the analyte-specific minimum; analytes with >50% missingness were excluded; values >5 SD from the mean were winsorized.
- Residuals after age, sex, and the first ten genetic and eicosanoid principal components were inverse-rank normalized before GWAS.
- The study reports no independent replication cohort in its Discussion.

These details reinforce that beta is an inverse-rank-normalized association estimate, not a direct concentration-unit change.

### Supplement retrieval status

The official PMC article page's supplementary section links directly to the file **42003_2023_5159_MOESM4_ESM.xlsx** (213.2 KB). Clicking the link returns a “Preparing to download” endpoint, but neither the browser nor this session's container retrieved the workbook bytes. The workbook remains located but unparsed.

**Revised conclusion:** FAAH rs324420 is a genome-wide significant published locus association for the Table 2 analyte group ending in _b. Table 3's grouped presentation contradicts that assignment and appears to contain a group-label inconsistency. The underlying isomer/feature identity, coded allele, and ancestry-specific estimates remain pending the supplementary workbook.


## Addendum 7 — final cross-check against the PMC-rendered tables (2026-12-12)

The current PMC full-text rendering was opened with line-level table extraction. This confirms the table-level mapping more clearly than earlier search snippets:

- **Table 2, FAAH row:** analyte group **13,14-DiHDPA; 16,17-DiHDPA; 19,20-DiHDPA_b**; rs324420; beta -0.14; SE 0.02; P=1.20E-14; EA CAF 0.20; AA CAF 0.37.
- **Table 2, ARPC1A/ARPC1B:** same _b group; beta -0.32; SE 0.03; P=2.12E-21.
- **Table 2, SULT2A1:** same _b group; beta -0.19; SE 0.02; P=5.73E-16.
- **Table 2, HSD17B4:** same _b group; beta +0.16; SE 0.02; P=1.88E-11.
- **Table 2, CYP3A137P/CYP3A43:** the _a group; beta -0.35; SE 0.04; P=6.52E-17.

By contrast, **Table 3** places CYP3A137P/CYP3A43 under the _b group and ARPC1A/ARPC1B, SULT2A1, FAAH and HSD17B4 under the _a group. The Results prose at the start of the Table 3 section also uses _a for the latter group. This confirms a cross-table _a/_b mismatch. The direct Table 2 entries are explicit and internally consistent for the five loci listed above; however, the manuscript's Table 3 grouping labels reverse the two groups. Treat Table 2 as the primary per-locus assignment, and preserve the Table 3 discrepancy as a publication-level annotation issue until Supplementary Data 1/2 resolves the underlying mass-spectrometry feature identities.

### Important Table 2 mini-network: same analyte group, different biological roles

The Table 2 associations suggest four distinct functional classes linked to the same _b analyte group:
1. **FAAH** — fatty amide hydrolysis.
2. **HSD17B4** — peroxisomal multifunctional enzyme involved in fatty-acid beta-oxidation and steroid metabolism.
3. **SULT2A1** — sulfation/conjugation, potentially increasing metabolite solubility.
4. **ARPC1A/ARPC1B** — actin-related complex loci; not a canonical lipid-metabolizing enzyme. The authors note that TWAS suggests the association may instead be attributable to a nearby cytochrome P450 enzyme.

This is a potentially useful systems-level observation: the same reported metabolite group has genome-wide signals at loci associated with hydrolysis, peroxisomal lipid processing, conjugation, and a locus whose causal gene assignment is uncertain. It does **not** prove these genes act in one linear pathway, nor that FAAH directly hydrolyses the named DiHDPA compounds.

### Association summary for the _b group (Table 2)

| Locus | rsID | Beta | SE | P |
|---|---|---:|---:|---:|
| ARPC1A/ARPC1B | rs143524414 | -0.32 | 0.03 | 2.12E-21 |
| SULT2A1 | rs296361 | -0.19 | 0.02 | 5.73E-16 |
| FAAH | rs324420 | -0.14 | 0.02 | 1.20E-14 |
| HSD17B4 | rs3850200 | +0.16 | 0.02 | 1.88E-11 |

The betas are from the same published meta-analysis but should not be compared as if they were standardized on identical genetic alleles or directly comparable biochemical effect sizes without checking allele coding and analyte-level scaling. The signs are not a pathway direction diagram.

**Updated conclusion:** Table 2 assigns FAAH rs324420 to the _b group; Table 3's grouped presentation reverses _a/_b labels for the two multi-locus groups. The locus association is robustly reported at the study's corrected genome-wide threshold, but chemical identity and allele orientation still require Supplementary Data 1/2.


## Addendum 8 — TWAS results and gene-assignment caution (2026-12-12)

The published full text's TWAS section was inspected directly (Rhee et al. 2023, Results: “Transcriptome-wide association study corroborates genes implicated by eicosanoid GWAS”; Methods: “Transcriptome-wide association studies”).

### Published TWAS design and overall result

- The authors used GTEx v8 tissue expression prediction models.
- They tested genes within a 500 kb window around each GWAS locus.
- The reported Bonferroni threshold was P < 4.63×10^-6, accounting for 10,806 transcript-by-tissue tests.
- 35 of the 41 eicosanoid-associated loci had at least one significant TWAS association in one or more tissues.

### Important gene reassignment signal

For the locus annotated to ARPC1A/ARPC1B, the most significant TWAS association was **CYP3A7 expression in adrenal gland**. The authors therefore note that this GWAS association may be attributable to a nearby cytochrome P450 gene rather than the actin-related genes assigned by proximity. This is a direct warning against treating nearest-gene annotation as causal-gene identification.

The article also reports multi-gene/tissue TWAS signals at CYP3A5, CYP2C18 and CYP4F2 loci, illustrating that regional expression models can implicate several members of clustered cytochrome P450 gene families.

### FAAH-specific TWAS status

The main-text TWAS narrative does **not** give the FAAH rs324420 locus's exact significant gene, tissue, Z-score/effect, or P-value. Those details are in the article's Supplementary Data 4 workbook, which is listed by PMC as:

`42003_2023_5159_MOESM4_ESM.xlsx`

The workbook download endpoint was reached, but its bytes were not retrieved or parsed in this session. Therefore:

- Do not claim that FAAH has a specific significant GTEx tissue TWAS hit based solely on the main text.
- Do not infer a FAAH tissue of action from the variant's biology or from separate eQTL literature.
- The exact FAAH TWAS result remains **pending Supplementary Data 4 extraction**.

### Interpretation

The TWAS analysis is supportive functional-context evidence at the locus level, not proof of causal mediation. TWAS associations can reflect linkage disequilibrium, correlated predicted expression, tissue model limitations, or another nearby gene. A stronger causal-gene claim would require, at minimum, inspection of the complete Supplementary Data 4 row(s), colocalization or fine-mapping, and ideally independent tissue-specific functional evidence.

### Current decision

**GO:** use the published TWAS section to flag the ARPC1A/ARPC1B nearest-gene assignment as uncertain and prioritize CYP3A7/adrenal tissue as a candidate explanation for that locus.

**PENDING:** extract the FAAH-specific TWAS rows, tissues, statistics and gene identities from Supplementary Data 4.

**NO-GO:** claim that the ARIC paper demonstrates a particular FAAH tissue of action or that TWAS establishes FAAH-mediated causality for the DiHDPA association.

Source: Rhee et al. 2023, PMC full text, Results lines 265–270 and Methods lines 405–407:
https://pmc.ncbi.nlm.nih.gov/articles/PMC10390489/
Supplementary workbook locator:
https://pmc.ncbi.nlm.nih.gov/articles/instance/10390489/bin/42003_2023_5159_MOESM4_ESM.xlsx
