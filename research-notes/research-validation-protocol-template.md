# MOLITOR Research — Project validation protocol

Version 1.0 | 2026-12-12  
Status: reusable protocol template; not evidence that any project has passed validation.

Use one copy per hypothesis, dataset, or analysis work package. Complete fields from source records. If information is unavailable, write **not reported**, **unknown**, or **pending**; do not infer or fabricate it. Keep exploratory and confirmatory analyses distinct.

## 1. Record identity and responsibility

- Project / hypothesis ID:
- Protocol version and date:
- Responsible author:
- Independent checker (if available):
- Related public project page:
- Current status: not started / in progress / blocked / completed / not applicable
- Change log and deviations from earlier protocol:

## 2. Research question and decision rules

- Primary research question:
- Biological rationale:
- Target population, model, cell type, tissue, receptor or pathway:
- Primary outcome and unit:
- Secondary outcomes:
- Planned comparisons:
- Inclusion and exclusion criteria:
- Falsifiable predictions:
- Results that would weaken or contradict the hypothesis:
- Exploratory questions (clearly separated):

## 3. Source and provenance audit

For every input, record:

| Item | Required record |
|---|---|
| Source identity | DOI, PMID, GEO/GSM, SRA, PDB, accession or stable URL |
| Version | Release, revision, retrieval date and checksum where available |
| Origin | Original study, repository, processed derivative or local analysis |
| Data scope | Samples, subjects, animals, cells, structures or records included |
| Permissions | License, terms of use, privacy and redistribution limits |
| Processing history | Original raw data versus processed/normalized/filtered data |
| Mapping | Sample-to-subject, sample-to-library, batch and pooling relationships |
| Missingness | Missing files, fields, samples and known metadata gaps |

Do not treat cells, reads, peaks, technical wells or repeated measurements as independent biological replicates. State the actual experimental unit and how it was verified.

## 4. Data quality and eligibility

- File integrity and checksums:
- Metadata completeness:
- Sample identity and group labels:
- Biological versus technical replication:
- Pooling, repeated measures and paired structure:
- Sex, age, species/strain, tissue and relevant covariates:
- Batch, processing and platform effects:
- Missing values and exclusions, with reasons:
- Data scale and transformation:
- Reference genome, annotation, structure or database version:
- Quality-control thresholds and rationale:
- Known deviations from the source publication:

## 5. Analysis plan and reproducibility

- Primary analysis model and formula:
- Covariates and rationale:
- Planned subgroup / interaction tests:
- Multiple-testing family and correction:
- Effect-size and uncertainty reporting:
- Sensitivity and robustness analyses:
- Negative controls / positive controls:
- Software, package and version:
- Script or notebook path and commit:
- Environment / dependencies:
- Random seeds, where relevant:
- Exact execution command:
- Run date, logs and exit status:
- Input and output checksums:

Record what was actually executed separately from what was planned. A script existing is not proof that it ran successfully or produced valid results.

## 6. Statistical and biological interpretation

- Number of independent biological units per group:
- Model assumptions and diagnostics:
- Effect estimates with units:
- Confidence intervals or other uncertainty:
- Raw p-values and adjusted p-values:
- Multiplicity and selective-reporting risks:
- Sensitivity-analysis results:
- Replication status: computational rerun / independent dataset / independent experiment / none
- Alternative explanations:
- Biological plausibility and limits:
- Generalizability:
- Null, negative and contradictory results:

Do not use statistical significance alone as evidence of biological importance. Do not describe a computational rerun of the same data as independent biological replication.

## 7. Independent review

| Check | Reviewer | Date | Outcome | Evidence / issue |
|---|---|---|---|---|
| Source identities and provenance | | | pending | |
| Sample mapping and experimental unit | | | pending | |
| Data processing and QC | | | pending | |
| Code execution and reproducibility | | | pending | |
| Statistical methods and multiplicity | | | pending | |
| Interpretation and limitations | | | pending | |
| Public links, licenses and privacy | | | pending | |

The author and checker must be distinguished. If no independent checker is available, state that explicitly; do not label the work independently verified.

## 8. Public release checklist

- [ ] Research question and hypothesis ID are visible.
- [ ] Source identifiers and retrieval/version information are provided.
- [ ] Data permissions and redistribution limits are respected.
- [ ] Methods, parameters and exclusions are documented.
- [ ] Code and execution evidence are linked where shareable.
- [ ] Results include effect sizes and uncertainty where appropriate.
- [ ] Limitations, missing data and contradictory findings are disclosed.
- [ ] Exploratory status is clearly labelled.
- [ ] Independent review status is accurately stated.
- [ ] Author responsibility and AI assistance are disclosed appropriately.
- [ ] Public report and supporting repository links resolve.
- [ ] DOI is assigned only when a suitable, stable research object is ready.

Do not upload third-party data or sensitive information without permission. A DOI, public repository, automated check or completed checklist is not equivalent to peer review or scientific validation.

## 9. Final decision

- Outcome: supported / partially supported / not supported / inconclusive / not yet assessable
- What the evidence supports:
- What it does not support:
- Main limitations:
- Required next validation step:
- Public report URL:
- Data / code / DOI:
- Approval for public release:
- Date and responsible author:

**Completion rule:** A project is not marked validated merely because this form is filled in. Every completed item must point to evidence; unresolved items remain open, blocked, or not applicable with an explanation.
