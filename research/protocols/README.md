# MOLITOR Research Protocol Standard

This directory contains the common protocol template and governance rules for active MOLITOR Research projects.

## Required project documentation
Every active project should have:
1. A stable project ID and public project profile.
2. A versioned protocol based on `templates/research-protocol-template.md`.
3. Source and data provenance, including accession/version/license and transformations.
4. Explicit biological or observational units; technical and biological replicates must not be conflated.
5. A method and analysis plan, including software versions and QC.
6. A dated deviation log; frozen protocols are preserved rather than silently overwritten.
7. Results, null findings, counterevidence, uncertainty and interpretation limits.
8. A reproducibility record and a separate statement of independent replication status.
9. A decision (GO / CONDITIONAL GO / HOLD / NO-GO), owner and next review.

## Controlled status vocabulary
- `planned`: scoped but not started.
- `in_progress`: work has started; execution evidence is recorded.
- `blocked`: a required dependency or permission is missing.
- `exploratory`: hypothesis-generating work; not confirmatory.
- `analysis_complete`: analysis executed and outputs archived; not necessarily independently reproduced.
- `independently_reanalysed`: another analyst or workflow reproduced/reanalysed the same source material; this is not biological replication.
- `independently_replicated`: a genuinely independent sample/cohort/experiment supports the finding, with independence documented.
- `peer_reviewed`: a peer-reviewed output exists and is linked.
- `superseded`: replaced by a newer version; prior version remains accessible.

Never infer one status from another. A passing software test does not mean a biological hypothesis is validated; a DOI does not mean peer review; a rerun of the same data is not independent replication.

## Publication and disclosure gates
- Verify third-party data licenses and access conditions before redistribution.
- Never publish credentials, private participant data, restricted files or unapproved personal information.
- Cite original data producers and publications.
- Preserve exact source versions, commit hashes, parameters and checksums where feasible.
- Clearly separate pre-specified analyses from post hoc exploration.
- Keep negative findings and material deviations visible.
- Do not claim preregistration unless the protocol was registered in a suitable time-stamped registry before the relevant analysis or data collection.
- Apply field-specific reporting checklists where appropriate; this general template does not replace them.

## Public index
- https://marcelmolitor.github.io/research-notes/transparency-center.html
- https://marcelmolitor.github.io/research-notes/transparency-center-de.html

## Scientific basis
The template operationalizes provenance, versioning, sample-size and replicate transparency, software/data availability and reproducible methods. Relevant references include the GigaScience minimum reporting checklist, the SMART life-sciences protocol reporting guideline, and FAIR data guidance. These are adaptable principles, not a claim that one checklist fits every ECS study.


## MOLITOR Research Laboratory Standard (MRLS) V1.0 — 2026-12-16

Owner-approved internal computational research standard. This section extends the existing protocol system rather than creating a parallel registry. Masterplan V9.2, project-specific frozen protocols, MOLITOR-QA-2026-12-16 and MOLITOR-WEB-2026-12-16 remain binding; stricter requirements prevail. MRLS is not accreditation, GLP/GxP certification, external review, or evidence of physical laboratory facilities.

### Nine operational requirements / Neun Arbeitsanforderungen

| ID | Deutsch | English / acceptance evidence |
|---|---|---|
| MRLS-01 | Forschungsfrage und Widerlegung | Define question, estimand, competing explanation, falsification criterion and primary endpoint before outcome inspection. Freeze a dated protocol; distinguish internal freeze from formal preregistration. Log deviations and exploratory work. |
| MRLS-02 | Datenherkunft und Rechte | Record original producer, accession, version, retrieval date, permitted use, source file and SHA-256 when bytes available; preserve original and derived files separately. Unknown access, missing values and observed zeros are distinct. No sensitive or restricted public data. |
| MRLS-03 | Biologische Einheiten und Design | Authenticate donors/animals/cultures, pooling, technical replicates, sex, species, condition, batch and dependencies; inspect overlap and confounding. Stop affected inference if identification fails. No pseudoreplication. |
| MRLS-04 | Rechnerische Methoden und QC | Record code revision, software and dependency versions, command, parameters, seeds, genome/structure/annotation versions, exclusions and QC. Execute suitable checks against known cases; retain logs and output fingerprints. Distinguish tests from real analysis. |
| MRLS-05 | Statistik und Unsicherheit | Justify model and scale, effect and uncertainty, multiplicity, assumptions, missingness and sensitivity. For prediction, isolate all data-dependent preprocessing, feature selection and tuning within training partitions; split by biological unit and keep independent evaluation separate. Do not equate significance with importance or non-significance with equivalence. |
| MRLS-06 | ECS-spezifische Aussagegrenzen | Verify receptor/gene/protein/ligand identity, species, isoforms and assay context; distinguish expression, detection, binding, activity, pathway response and causation. For structures record PDB IDs, chain/state, alignment/contact definitions and sensitivity; for omics document mapping, QC, biological aggregation and detection limitations. No clinical extrapolation from models alone. |
| MRLS-07 | Validierung und Gegenprüfung | Preserve E0–E5 definitions. Separate software correctness, same-data rerun, independent reanalysis, independent biological replication and external review. Audit strongest counterevidence, uncertainty and alternative mechanisms. AI role separation is not independent external review. |
| MRLS-08 | Berichterstattung und Freigabe | Report actual results including nulls, failures, exclusions, material deviations, limitations, attribution and AI assistance. Apply existing release manifest, rights, privacy, bilingual and deployment checks. No change to release receipt schema, existing reviewer roles or approval gates. |
| MRLS-09 | Archivierung und Wiederverwendung | Keep versioned source references, code, manifests, logs, decisions and reproducibility instructions in existing dossiers; preserve corrections and prior versions. Use durable metadata and access conditions; FAIR does not require unrestricted public access. Aim for ten-year retention of relevant research records where lawful and feasible, document exceptions and storage/backup limitations; no guarantee of retention or new spending. |

### Operational application

For a new analysis or material revision, use the existing project protocol and handoff, recording applicable MRLS IDs, status (passed / failed / blocked / not applicable), evidence reference, limitation and corrective action. A pass requires actual evidence; not applicable requires justification. Record unresolved items in the same dossier, not a second checklist database. Material failure blocks the affected inference/release, not unrelated work. Existing results are not retroactively certified. Review historical records only when reused or released, preserving their original status. The QA agent audits one disjoint package per existing daily run, prioritizing consequential claims, unresolved objections and reproducibility; the responsible analysis/development role corrects defects, strategic role owns release, outreach uses only eligible verified public claims. No new agents, jobs, schedules, paid resources or recurring full audits.

### External reference mapping (reviewed 2026-12-16)

- DFG Code of Conduct, [good research practice](https://www.dfg.de/de/grundlagen-themen/grundlagen-und-prinzipien-der-foerderung/gwp/kodex): quality, responsibilities, design, methods, documentation, public access and archiving; orientation, not a claim of institutional compliance.
- Wilkinson et al. (2016), [FAIR principles](https://doi.org/10.1038/sdata.2016.18): reusable data/metadata and governed access (02,09).
- MHRA (2018), [GxP data integrity guidance](https://assets.publishing.service.gov.uk/media/5aa2b9ede5274a3e391e37f3/MHRA_GxP_data_integrity_guide_March_edited_Final.pdf): adapt ALCOA+ record attributes (02,04,08,09), not regulatory GxP compliance.
- Macleod et al. (2021), [MDAR](https://doi.org/10.1073/pnas.2103238118): materials, design, analysis and reporting (01–08).
- [ARRIVE 2.0](https://arriveguidelines.org/arrive-guidelines): use relevant reporting items when evaluating animal studies; no authorization for animal experimentation or claim that secondary analysis meets all original experiment reporting requirements. Apply additional field-specific guidance as applicable.

Document adoption is not evidence that all projects comply. Full external conformity has not been assessed.


### DE/EN content and functionality parity — owner-approved 2026-12-16

Apply MRLS-08 to both language editions of public research reports, educational resources, books and website features. Neither language may systematically omit scientific information or functionality. Compare hypotheses, methods, numerical results, tables, references, counterevidence, uncertainty, evidence status, release version, navigation and interactive features. Translations may differ in length and idiom but not in meaning or scope. Clearly label original third-party sources that exist only in one language; provide equivalent author-written context, without implying permission to translate or redistribute protected third-party works. Review EPUB content separately from EPUB packaging and catalogue links. Automated presence, link and structural checks are screening tools, not proof of semantic equivalence. Record source revisions, checked scope, discrepancies, corrective action and actual verification in existing dossiers. Preserve approved release pins; substantive revisions require the existing review and release process. The strategic daily agent coordinates corrections and QA samples consequential content within existing runs. No new agents, schedules or paid resources. 
