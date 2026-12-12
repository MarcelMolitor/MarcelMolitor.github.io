# MOLITOR ECS Knowledge Registry — starter

**Created:** 2026-12-12  
**Purpose:** minimum viable, traceable index for ECS research. This registry links to source artifacts; it does not replace project protocols, raw data, analysis files or publication records.

## Registry rules

1. Use stable identifiers: project IDs (e.g. MOL-ECS-001), gene symbols, rsIDs, UniProt accessions, PDB IDs, GEO/PRIDE accessions, DOI and PMID.
2. Every factual record must carry a source URL or repository path and a last-checked date.
3. Record evidence status explicitly: hypothesis, literature-reported, exploratory, validated, independently replicated, externally reviewed, null/negative, or unknown.
4. Distinguish a dataset being identified from data being downloaded, inspected, analyzed or independently reproduced.
5. Never infer biological sample size from file/library counts without provenance.
6. Keep third-party data licensing and access conditions attached to the source record. User-owned report licensing does not transfer to source datasets.
7. Do not store credentials, private contact details, sensitive data or unpublished confidential material in this public repository.
8. Update records only after checking the source and relevant project artifact. Keep dated changes in Git history.

## Entity record schema

| Field | Required | Meaning |
|---|---|---|
| id | Yes | Stable registry ID |
| entity_type | Yes | project, gene, variant, receptor, ligand, protein, pathway, paper, dataset, structure, method |
| label | Yes | Human-readable name |
| stable_identifier | Yes where available | HGNC symbol, rsID, DOI, PMID, accession, PDB ID, UniProt ID |
| project_id | Yes where applicable | Linked MOLITOR project |
| source_url | Yes | Original source or maintained artifact |
| evidence_status | Yes | Controlled status from rules above |
| species_tissue_assay | When relevant | Species, tissue/cell type and assay |
| license_access | When relevant | Verified terms, access restrictions or unknown |
| limitations | Yes | What the record does not establish |
| last_checked | Yes | ISO date |
| next_action | Yes | Next verifiable action or none |

## Seed records — initial, deliberately conservative

| Registry ID | Type | Label / identifier | Linked project | Status | Source | Limitation / next action |
|---|---|---|---|---|---|---|
| VAR-FAAH-rs324420 | variant | FAAH rs324420; GRCh38 chr1:46405089 C>A | FAAH rs324420 | literature-reported; cross-cohort evidence synthesis documented | [FAAH cross-cohort evidence report](../faah-rs324420/faah-rs324420-cross-cohort-lipid-evidence-2026-12-12.md) | Population-specific LD values remain pending; avoid causal claims beyond evidence. |
| STR-GPR55-9TC7 | structure | PDB 9TC7 | GPR55 structural biology | public structure identified | [RCSB 9TC7](https://www.rcsb.org/structure/9TC7) | Engineered construct; record mutations and chain mapping before quantitative comparison. |
| STR-GPR55-9TC8 | structure | PDB 9TC8 | GPR55 structural biology | public structure identified | [RCSB 9TC8](https://www.rcsb.org/structure/9TC8) | Verify construct and chain mapping before comparison. |
| STR-GPR55-9TC9 | structure | PDB 9TC9 | GPR55 structural biology | public structure identified | [RCSB 9TC9](https://www.rcsb.org/structure/9TC9) | N171Q active Gα13 complex; comparisons to inactive structures are confounded. |
| DATA-GPR55-PXD078417 | dataset | PRIDE PXD078417 | GPR55 glycoproteomics | accession identified; raw-file manifest not yet audited | [PRIDE PXD078417](https://www.ebi.ac.uk/pride/archive/projects/PXD078417) | Verify file manifest, checksums, sample mapping, replicate structure and license before reanalysis. |
| DATA-MOL-AGE-GSE208386 | dataset | GEO GSE208386 | MOL-AGE-001 | metadata audit documented; inferential bulk modeling currently NO-GO | [GEO GSE208386](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE208386) | Resolve sample-to-animal/pool provenance, matrix scale, annotation and batch structure before modeling. |
| HYP-MOL-ECS-001 | hypothesis | CB2 effects depend on cell state and intervention duration | MOL-ECS-001 | hypothesis / validation pending | [Strategic masterplan V7.0](../strategic-masterplan-v7.md) | Do not describe as confirmed mechanism; retain project-specific validation protocol. |

## Next registry actions

1. Add project-level records for every active portfolio project, linking to its current protocol and latest verified artifact.
2. Add genes, variants, ligands and pathways only when they are directly relevant to a documented analysis.
3. Add source-level metadata for accessions, including sample mapping and licensing.
4. Introduce machine-readable CSV/JSON exports only after the field definitions stabilize.
5. Add a periodic consistency review to existing strategic reporting; do not create a new scheduled automation without approval.

## Governance

This is a public working index, not a curated scientific database and not peer reviewed. Registry status labels describe the state of documentation and evidence, not truth probabilities. Corrections must preserve the audit trail. The V7.0 masterplan and project-specific protocols govern prioritization and scientific interpretation.


## Active project register — 2026-12-12

| Project ID | Research area | Current evidence/status | Next decisive action | Current source artifact |
|---|---|---|---|---|
| MOL-FAAH-001 | FAAH rs324420 and circulating N-acyl lipids | Cross-cohort literature evidence synthesis documented; ancestry-specific LD estimates pending | Obtain population-specific LD outputs; harmonize effect alleles and phenotype definitions before further meta-analysis | [Cross-cohort evidence](../faah-rs324420/faah-rs324420-cross-cohort-lipid-evidence-2026-12-12.md) |
| MOL-GPR55-STRUCT | GPR55 structural biology (9TC7/9TC8/9TC9) | M274 computational package concluded; candidate only, biological validation and novelty open | Reopen only with new experimental structures or direct functional/structural validation; retain R119–Y288 comparator | [M274 closeout](../../research-notes/gpr55-m274-closeout-2026-12-11.md) |
| MOL-GPR55-GLYCO | GPR55 N5/N171 glycoproteomics | PRIDE accession PXD078417 identified; raw-file manifest and spectra not yet audited | Audit manifest, sample-to-file mapping, replicate structure, supplementary spectra and licensing | [Glycoproteomics/HDX plan](../gpr55/gpr55-glycoproteomics-hdx-reanalysis-plan-2026-12-12.md) |
| MOL-GPR55-HDX | GPR55 HDX-MS | Methods audit documented; no independent numerical reanalysis completed | Extract Supplementary Data 4; map peptide coverage, time points, conditions and missingness | [HDX-MS methods audit](../gpr55/gpr55-hdx-ms-methods-audit-2026-12-12.md) |
| MOL-ECS-001 | CB2 cell-state and intervention-duration hypothesis | Hypothesis; biological validation pending | Retrieve and verify the project-specific protocol and identify a decisive, feasible test with correct biological units | [V7.0 strategic portfolio](../strategic-masterplan-v7.md) |
| MOL-ECS-002 | ECS hypothesis/research stream | Active portfolio item; detailed current evidence not re-audited in this registry update | Link the current project protocol and latest verified output before assigning a stronger evidence status | [V7.0 strategic portfolio](../strategic-masterplan-v7.md) |
| MOL-AGE-001 | Microglial aging / RNA-seq and companion datasets | GSE208386 metadata audit complete; inferential bulk modeling NO-GO pending provenance and matrix checks | Resolve animal/pool mapping, matrix scale/annotation and batch structure; do not treat GSM count as biological n | [GSE208386 audit](../mol-age-001/gse208386-gsm-strata-audit-2026-12-12.md) · [Validation protocol](../mol-age-001/validation-protocol-gse208386-2026-12-12.md) |
| MOL-ECS-CRYO | ECS Cryo-EM Lab | Project website exists; method development, not a discovery claim | Link current experimental/method protocol and define validation milestones before describing outcomes | [ECS Cryo-EM Lab](https://marcelmolitor.github.io/ecs-cryo-em-lab) |
| MOL-ECS-PLATFORM | ECS knowledge, evidence and education platform | Public modules exist; content and design QA remain ongoing | Maintain source traceability, bilingual parity and separate protected Wissensatlas design | [MOLITOR Research website](https://marcelmolitor.github.io/) |

**Status note:** The project IDs above are registry identifiers for coordination. They do not assert that every project has an approved experimental protocol or completed analysis. Where the current source artifact is not linked, the next action is to locate and verify it before upgrading status.

## Evidence-state vocabulary

- **Identified:** source or resource located; content not necessarily inspected.
- **Inspected:** metadata or content reviewed; no inference implied.
- **Exploratory:** preliminary analysis or hypothesis-generating observation.
- **Robustness-checked:** sensitivity and methodological checks completed for the stated dataset.
- **Validated:** a prespecified validation criterion met with suitable units and uncertainty handling.
- **Independently replicated:** a separate suitable cohort/experiment reproduces the finding; same-data reanalysis does not qualify.
- **Externally reviewed:** documented review by an independent subject-matter expert; not synonymous with replication.
- **Null/negative:** a defined test did not support the stated effect; report precision and power limits.
- **Blocked/unknown:** required evidence or provenance unavailable; do not convert to a null result.


## Radar pilot additions — 2026-12-12

| Registry ID | Type | Label / identifier | Linked project | Status | Source | Limitation / next action |
|---|---|---|---|---|---|---|
| PAPER-FAAH-ADNI-2026 | paper | Mori-Fegan et al. 2026; DOI 10.1097/WAD.0000000000000723; PMID 42127232 | MOL-FAAH-001 | identified from abstract; full methods audit pending | [PubMed](https://pubmed.ncbi.nlm.nih.gov/42127232/) | ADNI rs324420 × amyloid subgroup findings are observational; extract effect estimates, model covariates, multiplicity and genotype coding before interpretation. |
| PAPER-ECS-NETWORK-2026 | paper | Shridhar et al. 2026; DOI 10.1186/s42238-026-00447-3; PMID 42129940 | ECS network architecture / MOL-ECS-NET-001 candidate | full-text methods audit completed | [Paper audit](../intelligence-radar/ecs-network-paper-audit-2026-12-12.md) | Static 80-node/218-edge unweighted undirected network; not a dynamic or causal model. Context-aware extension is a candidate, not an established result. |
| AUDIT-ECS-NETWORK-DATA-2026 | data-quality audit | Public ECS-Network repository CSVs; 40 chemical nodes, 40 protein nodes, 92 PPI edges, 126 protein–chemical edges | MOL-ECS-NET-001 candidate | critical chemical identity/descriptor inconsistencies identified; combined-network interpretation NO-GO pending reconciliation | [Source-data quality audit](../intelligence-radar/ecs-network-source-data-quality-audit-2026-12-12.md) | Seven isolated nodes in the 80-node/218-edge graph; chemical labels/CIDs/formulas/structures show multiple major mismatches. Original repository not modified. |
| TOOL-ECS-IDENTITY-VALIDATOR-2026 | reproducible audit tool | 40 chemical nodes plus protein and interaction CSVs from public ECS-Network repository | MOL-ECS-NET-001 | validator implemented; blank curator manifest template; not yet run with verified references | [Validator README](../ecs-network/README.md) · [Python tool](../ecs-network/tools/validate_chemical_identities.py) · [Manifest template](../ecs-network/data/reference_manifest_template.csv) | Compares CID/formula and optional RDKit-derived InChIKey; checks edge endpoints and duplicates; no automatic identity correction. |
| PAPER-MICROGLIA-SGSH-2026 | paper | Balak et al. 2026; DOI 10.1016/j.immuni.2026.07.008; PMID 42546694 | MOL-AGE-001 | identified; article and data accessions screened | [PubMed](https://pubmed.ncbi.nlm.nih.gov/42546694/) | SGSH-deficiency disease model; comparator resource, not direct ECS/CB2 replication. |
| DATA-MICROGLIA-GSE278447 | dataset | GEO GSE278447 | MOL-AGE-001 | accession identified from article data-availability statement; metadata audit pending | [GEO](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE278447) | Resolve exact assay/sample design, animal/pool units and relations to companion accessions. |
| DATA-MICROGLIA-GSE278448 | dataset | GEO GSE278448 | MOL-AGE-001 | accession identified from article data-availability statement; metadata audit pending | [GEO](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE278448) | Resolve exact assay/sample design, animal/pool units and relations to companion accessions. |
| DATA-MICROGLIA-GSE278449 | dataset | GEO GSE278449; BioProject PRJNA1167285 | MOL-AGE-001 | metadata/design audited; matrix schemas not yet inspected | [GEO](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE278449) · [metadata and ECS panel audit](../mol-age-001/gse278449-gse278451-metadata-ecs-panel-audit-2026-12-12.md) | GEO lists both TPM and a separately named raw matrix; confirm whether raw file contains integer counts. Keep ASO arms separate. |
| DATA-MICROGLIA-GSE278451 | dataset | GEO GSE278451; BioProject PRJNA1167281 | MOL-AGE-001 | sample design audited; H5 type confirmed from GSM metadata; features not yet inspected | [GEO](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE278451) · [GSM8546855](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM8546855) · [metadata and ECS panel audit](../mol-age-001/gse278449-gse278451-metadata-ecs-panel-audit-2026-12-12.md) | Respect n=2 mice/genotype; cells are not independent replicates. Separate BioProject from GSE278449. |
| BIOPROJECT-PRJNA1167281 | dataset | NCBI BioProject PRJNA1167281 | MOL-AGE-001 | project accession identified | [BioProject](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1167281) | Verify run-to-sample relations and overlap with GEO accessions before counting independent samples. |
| BIOPROJECT-PRJNA1167285 | dataset | NCBI BioProject PRJNA1167285 | MOL-AGE-001 | project accession identified via GSE278449 GEO record | [BioProject](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1167285) | Keep distinct from PRJNA1167281; verify run-to-sample relations before combining data. |

**Pilot report:** [ECS Intelligence Radar pilot findings](../intelligence-radar/pilot-findings-2026-12-12.md).


## MOL-AGE-001 comparator audit — 2026-12-12

A source-checked metadata and design audit is available: [GSE278449 / GSE278451 metadata and ECS panel audit](../mol-age-001/gse278449-gse278451-metadata-ecs-panel-audit-2026-12-12.md).

Key verified points:
- GSE278449 age time-course biological n reported by the paper: 3wk WT=3, SgshKO=4; 4mo WT=2, SgshKO=2; 8mo WT=4, SgshKO=7. The series has 58 samples overall and includes separate ASO arms; do not combine those arms with the time course.
- GSE278451 has 10 GEO samples: 4 sorted CD45+ scRNA-seq samples at 4 months (2 mice/genotype) and 6 cortex snRNA-seq samples at 6 months (2 mice/genotype across WT, heterozygous and SgshKO). Cells are not independent biological replicates.
- The ECS/lysosomal panel is specified but feature presence and expression have not yet been measured from the actual matrices.
- Next action: inspect the small GSE278449 processed matrices and the GSE278451 H5 feature tables; keep the Sgsh model as a lysosomal comparator, not direct ECS/CB2 evidence.


Expanded PubChem cross-checks added: additional mismatches confirmed for Noladin, Δ8-THC, 12-HETE, 15-HETE, LTB4 and NADA. Full 40/40 reconciliation remains pending; no error percentage is asserted. See `ecs-network-source-data-quality-audit-2026-12-12.md`.


## ECS-Network chemical identity validator (2026-12-12)

- Audit-only implementation: [MOLITOR ECS Chemical Identity Validator](../ecs-chemical-identity-validator/README.md).
- Covers all 40 chemical labels through an unresolved human-review manifest; checks existing PubChem CIDs and basic node-label membership for protein–chemical edges.
- Status: files committed; not yet executed against local source snapshots. No identities or interactions are validated by the implementation scaffold alone.


### Validator implementation update — v0.2.0

The read-only validator now also counts duplicate chemical labels, duplicate repository CIDs, duplicate manifest labels and duplicate protein–chemical edge pairs; it accepts either PubChem SMILES or ConnectivitySMILES as a comparison candidate to reduce avoidable serialization flags. Three network-free unit tests cover the deterministic duplicate helper. **These tests have been committed but not executed in this environment.**


### ECS interaction evidence register

- [Interaction evidence register](../ecs-chemical-identity-validator/interaction_evidence_register.csv): 126 source-edge rows, stable IDs ECSNET-001–ECSNET-126; all statuses begin as `unassessed`.
- [Schema](../ecs-chemical-identity-validator/schema.json) and [review protocol](../ecs-chemical-identity-validator/interaction-evidence-register-README.md) define required identity, target, assay, endpoint, units, species, publication and reviewer provenance.
- Source snapshot: upstream edge CSV Git blob `1d9e2bd4b1ad1df9cf2235e52251342427683d1f`.
- This is a blank evidence ledger, not 126 validated biological interactions.


- **FAAH state/genotype/lipid/PET synthesis (2026-12-12):** `research/faah-rs324420/faah-state-genotype-lipid-imaging-synthesis-2026-12-12.md` — integrated human evidence map with assay distinctions, cohort-overlap caveat and follow-up study priorities.

## Strategic identity and project-dossier standard — 2026-12-12

**Proposed umbrella research direction:** *Context-dependent Endocannabinoid Signaling* — how cell state, inflammatory context, genetic variation, tissue and intervention duration modify ECS-related signaling and lipid phenotypes. This is a research direction, not a claim of a proven shared mechanism.

Use the dossier standard in the V7.0 roadmap for every active project. Minimum required fields:
- stable project ID and exact research question;
- current hypothesis and protocol version/status;
- source/data manifest, access/license and biological units;
- methods, code/environment and analysis provenance where available;
- results, uncertainty, counterevidence and limitations;
- evidence status and Continue/Pivot/Pause/Conclude decision;
- blocker, next decisive action, last verification date;
- links to approved report, website page, DOI and ORCID record where verified.

The register must include paused and archived projects as well as active projects, clearly separated. Do not remove historical records. A project page is not complete merely because its registry row exists; the linked protocol, evidence and status must be checked.

**Operational sequence:** use [V7.0 Implementation Roadmap](../strategic-masterplan-v7-implementation-roadmap.md). The roadmap is a plan; it does not certify website deployment, external review, publication, social scheduling or automation configuration.


## V7.1 claim ledger and operating scorecard extension — 2026-12-12

The registry remains the single index; this section extends its schema and does not create a duplicate database.

### Claim-level record fields
| Field | Required | Meaning |
|---|---|---|
| claim_id | Yes | Stable identifier, e.g. CLAIM-FAAH-001 |
| exact_wording | Yes | Narrow, falsifiable wording; define population/species, tissue/cell, assay, exposure and time |
| scope | Yes | Context in which the claim is supported |
| source_version | Yes | DOI/URL, version/date and exact table/figure/row or data object |
| evidence_class | Yes | Controlled evidence state; not a truth probability |
| estimate_uncertainty | If reported | Effect, units, CI/SE/P and scale; never compare incompatible measures |
| counterevidence | Yes | Alternative explanations, null findings and contradictory evidence |
| limitations | Yes | Bias, sample size, overlap, missingness, generalisability and access constraints |
| public_wording | Yes | Conservative wording approved for external communication |
| last_verified | Yes | Date of last source-level check |
| next_test | Yes | Decisive validation or falsification step |

### Reproducibility record
For each consequential computational analysis, link the immutable source/version/checksum, sample-to-biological-unit map, analysis protocol, code revision, environment, execution instructions, QC/log outputs, deviations and rerun status. Use the statuses available, partial, blocked or not_applicable; a code commit alone is not a successful rerun.

### Monthly scorecard
Record date, measurement window, source and numerator/denominator where meaningful. Separate protocol-gated analyses from raw task counts; sourced claims from claims awaiting provenance; clean reruns from committed-but-unexecuted code; reports, repository deposits, preprints, submissions and peer-reviewed outputs; candidate researchers from approved contacts, replies, reviews and collaborations; source-code QA from automated tests, deployed-page checks and manual accessibility/mobile review; draft, approved, scheduled, published and failed social content; actual expenditure from estimated or proposed costs.

No numeric growth targets until dated baselines exist. Unknown remains unknown.

### Priority decision record
For each monthly review, record the active priority packages (normally no more than three), rubric scores with rationale, gate failures, Continue/Pivot/Pause/Conclude decision, blocker and next decisive action. Do not promote a project solely because it is novel or generates high social engagement.

See the [V7.1 implementation roadmap](../strategic-masterplan-v7-implementation-roadmap.md) for acceptance criteria and sequencing.
