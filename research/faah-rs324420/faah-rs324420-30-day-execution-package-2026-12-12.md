# MOL-FAAH-001 — 30-day execution package

**Start:** 2026-12-12  
**Review date:** 2027-01-11  
**Owner:** MOLITOR Research  
**Priority:** P0 / primary active research package  
**Status:** planned execution package; no tasks below are represented as completed unless a dated artifact is linked.

## Research question

How consistently is FAAH rs324420 (and, where justified, the broader FAAH locus) associated with circulating N-acyl lipid phenotypes across human cohorts, and which associations can be harmonized or independently replicated without conflating distinct analytes, allele codings, ancestry groups or study designs?

A separate secondary branch asks whether the rs324420-associated BDNF signal reported in a 2026 medRxiv preprint is robust to source-data inspection and independent evidence. This branch must not be merged with the lipid-association evidence.

## Scope and exclusions

**In scope**
- Human cohort evidence for rs324420 and FAAH-locus associations with NAEs, N-acyl amino acids and N-acyl taurines.
- Source-table and summary-statistic allele harmonization.
- Cohort overlap, ancestry, phenotype transformation, covariate and sample-size provenance.
- Exact source-level audit of the dementia-MR preprint v2 supplement if obtainable.
- A transparent report suitable for public release after review and approval.

**Out of scope**
- New clinical claims or treatment recommendations.
- Pooling beta estimates across chemically distinct metabolites or incompatible transformations.
- Treating nearby variants as the same SNP without LD evidence.
- Calling a locus-level association same-variant replication.
- Claiming a new discovery from literature synthesis alone.
- Publishing or contacting external researchers without explicit approval.

## Work plan and acceptance criteria

### Days 1–5 — source inventory and evidence freeze
1. Freeze a source manifest for each included paper, supplement, accession and summary-statistic resource.
2. Record DOI/PMID, version/date, URL, access date, cohort, ancestry, phenotype, assay, sample size, effect allele, other allele, effect estimate, SE, p-value, transformation and covariates.
3. Identify cohort overlap explicitly; do not count ARIC evidence twice when the same participants contribute to multiple papers.
4. Record inaccessible or superseded supplementary files as blocked, including exact URL/version and retrieval attempt.

**Acceptance:** every numerical claim in the current synthesis maps to a source table/row or an explicitly marked abstract-only claim. No unresolved allele coding is silently harmonized.

### Days 6–12 — allele and phenotype harmonization
1. Verify rs324420 reference build and genomic representation in every source.
2. Record effect allele and frequency definitions exactly as each source defines them.
3. Separate same-rsID evidence from nearby-variant/locus evidence.
4. Normalize phenotype names and retain chemical identity, assay platform, units and transformation as separate fields.
5. Produce a cohort-overlap ledger and a same-trait/same-variant replication matrix.

**Acceptance:** all effect estimates are classified as harmonizable, direction-only, locus-level only, or not comparable. No meta-analysis is performed unless allele, phenotype and scale compatibility are demonstrated.

### Days 13–18 — robustness and independent evidence
1. Recheck the strongest same-metabolite cross-cohort candidates first: N-oleoyltaurine and oleoylglycine.
2. Search for compatible independent summary statistics and verify sample overlap before treating them as replication.
3. Reassess population-specific allele frequency and LD where suitable public data are available.
4. Keep NAE, N-acyl amino acid and N-acyl taurine evidence as distinct phenotype families.
5. For each candidate, record counterevidence, missing data and plausible confounding.

**Acceptance:** each candidate has a documented validation route and a clear statement of what would falsify or materially weaken the interpretation.

### Days 19–24 — separate BDNF / dementia-preprint audit
1. Obtain the exact version 2 supplementary files for Javidnia et al. medRxiv DOI 10.64898/2026.09.08.26362514.
2. Inspect the specified tables S1, S3–S9 and S32 only from v2; preserve file checksum and table/row provenance.
3. Verify SNP/instrument, allele, exposure and outcome definitions, scale, harmonization, instrument strength and colocalization inputs.
4. Extract the ADNI observational paper separately, including genotype-by-amyloid interaction estimates, confidence intervals, covariates, multiplicity and missingness where full text permits.
5. Do not combine MR BDNF estimates with lipid GWAS betas or observational ADNI cognitive outcomes.

**Acceptance:** BDNF branch is labelled supported, weakened, unresolved or blocked based on exact source evidence. No causal or dementia-risk claim is made from the current preprint alone.

### Days 25–30 — synthesis, review and release decision
1. Update the cross-cohort evidence report and machine-readable evidence table.
2. Add a limitations and counterevidence section; include negative and non-replicated traits.
3. Run internal source-link, arithmetic, allele-consistency and duplicate-cohort checks.
4. Prepare a release candidate with methods, provenance, scope, limitations, AI-use disclosure where required and licensing review.
5. Decide Continue / Pivot / Pause / Conclude for each sub-branch.

**Acceptance:** report passes the checklist below and receives explicit user approval before any external publication or outreach.

## Required evidence table fields

- study_id, DOI/PMID, version, source_url, table/supplement, row identifier
- cohort, recruitment context, ancestry, sample size, overlap_group
- variant_id, genome_build, chromosome, position, effect_allele, other_allele
- allele_frequency, frequency_definition, beta, SE, p_value, CI
- analyte_name, standardized_chemical_identifier where verified, analyte_class
- assay/platform, units, transformation, covariates
- replication_class (same variant/same trait; same locus/same trait; different trait; discovery only)
- harmonization_status, limitations, last_checked

## Stop / pivot criteria

- If the required supplement cannot be obtained after documented retrieval attempts, mark that branch blocked and move to source-table audits that can be completed.
- If effect allele or phenotype scale cannot be resolved, do not harmonize the beta; report the association as direction/scale unresolved.
- If cohorts overlap, do not count them as independent replications.
- If analytes differ, do not pool effect sizes or call them one replicated metabolite.
- If independent evidence is unavailable, state that explicitly rather than substituting a proxy trait.
- If a public claim depends on an inaccessible source, hold that claim from release.

## Deliverables

1. Versioned source manifest and cohort-overlap ledger.
2. Allele/phenotype harmonization table.
3. Same-trait replication matrix.
4. Separate BDNF/ADNI evidence memo.
5. Updated cross-cohort report with counterevidence and limitations.
6. Release-readiness checklist and Continue/Pivot/Pause/Conclude decision.

## Current baseline

The existing literature synthesis documents multiple human FAAH-locus associations across distinct N-acyl lipid classes. The clearest same-metabolite/same-rsID cross-cohort candidate identified to date is N-oleoyltaurine in HCHS/SOL and ARIC; effect-allele coding still needs source-level resolution. Oleoylglycine has same-metabolite support across JHS and CRIC, but the CRIC Black-cohort result uses a different nearby variant. The 2026 dementia-MR preprint's BDNF result is a separate, not-yet-independently-validated secondary branch.

## Release-readiness checklist

- [ ] Every reported number linked to exact source table/row or clearly labelled abstract-only.
- [ ] Variant build, alleles and frequency definitions recorded.
- [ ] Cohort overlap explicitly assessed.
- [ ] Analyte identity and phenotype transformation verified.
- [ ] Same-variant and locus-level evidence separated.
- [ ] Counterevidence, null results and missingness described.
- [ ] No unsupported causal, clinical or novelty claims.
- [ ] Third-party data terms and user-owned output license reviewed.
- [ ] Reproducibility/source manifest attached.
- [ ] User approval recorded before external release.

## Review cadence

Review progress at the end of each work block and formally on 2027-01-11. Existing agent schedules and queues remain unchanged. This package does not authorize new automation, external contact, data purchases or publication.
