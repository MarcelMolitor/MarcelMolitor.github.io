# MOLITOR Research — V7.1 Implementation Roadmap

**Adopted:** 2026-12-12  
**Horizon:** first 90 days, then quarterly review  
**Parent strategy:** [Strategic Masterplan V7.1](strategic-masterplan-v7.md)  
**Motto:** Discover. Validate. Publish. Connect. Reach.

## Purpose and guardrails

Turn V7.1 into a sequenced, auditable execution plan. This is a roadmap, not a claim that tasks are complete or that a live website, automation, social channel or external relationship has been changed. Existing agent schedules and approvals remain in force. Do not create duplicate jobs. No publication, external outreach, account change, paid action or new recurring automation without the required explicit approval.

## Proposed signature direction

**Context-dependent Endocannabinoid Signaling** — investigate how cell state, inflammatory context, genetic variation, tissue and intervention duration modify ECS-related signaling and lipid phenotypes.

This is a proposed umbrella for connected but separately governed projects, not a proven shared mechanism or a claim of established leadership.

## Priority work packages

| Priority | Work package | Concrete deliverable | Acceptance test | Dependency / guardrail |
|---|---|---|---|---|
| P0 | FAAH rs324420 evidence completion | Supplementary-data extraction; allele/analyte harmonization; TWAS row audit; cohort-overlap ledger | Exact source rows, sheet/cell provenance, coded allele, phenotype and tissue documented; unresolved items remain blocked | Obtain actual workbook bytes; no inferred TWAS tissue or effect allele |
| P0 | Project register | One index of active, paused and archived projects | Every active project has ID, protocol link/status, data provenance, evidence state, blocker and next action | Reuse existing knowledge registry; no duplicate project IDs |
| P0 | Validation gates | Shared release/validation checklist | Each consequential report records units, provenance, analysis, counterevidence, uncertainty and release decision | Project-specific protocol remains authoritative |
| P1 | Website-native research experience | Reader-facing HTML pages for masterplan, roadmap, project dossiers, source ledgers and data dictionaries; GitHub reserved for technical source/code/history | Internal navigation, rendered URLs, DE/EN parity, mobile 320px, keyboard/contrast checks and deployed-page verification | Preserve separate Wissensatlas/Evidenzatlas designs; do not claim QA from source edits alone |
| P1 | Research identity | Public positioning copy for researcher profile and site | Only verifiable credentials and contributions; signature direction labelled as research focus | No inflated titles, affiliation or leadership claims |
| P1 | Publication pipeline | Tracker with stage, owner, evidence gate, target repository and approval status | Every output has a defined state; DOI/preprint/peer-review clearly distinguished | No submission or publication without approval |
| P1 | International network | Shortlist of high-fit researchers and methodological reviewers | Every candidate supported by public source and a specific scientific-fit rationale | Draft only; no contact without approval |
| P1 | Social communication | English-first content plan derived from verified research dossiers | Each post has source, evidence label, platform adaptation, accessibility and status | Respect existing queues, schedules, roles and connected accounts |
| P2 | Opportunity and resource strategy | Shortlist of relevant grants, infrastructure and open datasets | Eligibility, deadline, costs, data/IP conditions and institutional requirements checked | No application, purchase or commitment without approval |
| P2 | Impact measurement | Dated baseline and monthly scorecard | Reach, engagement, referrals, scientific discussion, citations and reuse separated | Unknown values stay unknown; do not equate followers with recognition |

## 90-day sequence

### Days 1–14 — establish the control plane
- Reconcile current active projects, deferred tasks, agents and work queues against the existing V4 operating dashboard.
- Complete the project register schema and populate verified project records.
- Finish the FAAH supplementary workbook retrieval and extraction attempt; if unavailable, record the exact blocker and switch to an independent, bounded task.
- Create a single publication tracker and validation checklist.
- Capture website and social baselines without changing schedules or queues.

### Days 15–30 — close evidence gaps
- Complete FAAH allele, analyte, cohort-overlap and TWAS audit only where source data permit.
- Select the next decisive test for each active project; pause projects lacking adequate provenance or feasibility.
- Audit website project pages against the dossier standard and document confirmed defects.
- Prepare profile/website positioning copy and English-first content drafts for review.

### Days 31–60 — produce release-ready work
- Complete one bounded, protocol-compliant research package with counterevidence and reproducibility artifacts.
- Prepare an appropriate public report; determine whether it merits a preprint or repository deposit.
- Conduct a focused accessibility, mobile and link audit on DE/EN pages.
- Prepare a small collaboration/reviewer shortlist and tailored draft questions.

### Days 61–90 — review and selectively publish
- Seek independent methodological review where feasible.
- Release only outputs that pass evidence, licensing and approval gates.
- Link approved outputs across GitHub, Zenodo, ORCID and the website; verify each link.
- Publish approved English-first communications with source links.
- Review measures and choose Continue / Pivot / Pause / Conclude for each work package.

## Project-specific immediate queue

1. **MOL-FAAH-001/002:** retrieve and inspect Rhee et al. Supplementary Data 1–4; resolve analyte feature labels, effect allele, ancestry-stratum estimates and FAAH TWAS details; audit ADNI observational evidence separately.
2. **MOL-ECS-001:** retrieve current project protocol; define cell-state × intervention-duration contrasts and biological units before any inferential analysis.
3. **MOL-GPR55:** inspect supplementary HDX/glycoproteomics data and structure provenance; avoid mechanism claims while construct/condition confounding remains.
4. **MOL-AGE-001:** resolve sample-to-animal/pool mapping, matrix scale and annotation before inferential bulk RNA-seq.
5. **ECS network validator:** run the existing validator against a versioned source snapshot; curate the chemical identity manifest before evaluating interaction edges.

## Monthly scorecard

| Dimension | Report |
|---|---|
| Research quality | Protocols, analyses, robustness checks, counterevidence, blocked provenance |
| Reproducibility | Code/data manifests, environment, independent reanalysis and replication (separate) |
| Publication | Drafts, repository deposits, preprints, submissions, peer-reviewed outputs (separate) |
| Website | Availability, deployment, defects, accessibility checks, Core Web Vitals, search performance |
| Communication | Scheduled vs published, reach, engagement, qualified scientific discussion, referrals |
| Network | Candidates, approved contacts, replies, reviews and actual collaborations |
| Resources | Actual costs, access constraints, eligible opportunities and infrastructure |

All metrics require a date, source and measurement window. Do not fabricate baselines or completion.

## Decision rule

Prioritize the next task that most reduces a consequential uncertainty while satisfying scientific quality, feasibility, access, licensing, privacy, cost and approval gates. A blocked high-priority task does not justify repeating failed retrievals indefinitely; document the blocker and switch to a useful independent task.


## V7.1 execution controls — acceptance criteria

This layer converts the seven optimisation themes into checkable operating rules. It does not create new agent schedules or authorize publication/outreach.

### A. Portfolio triage
Maintain one ranked board with a maximum of three active priority work packages at a time; background, paused and blocked work remains visible but is not treated as an equal priority. For each candidate, record the decisive question, information value, evidence quality, feasibility, validation route, resource burden and blocker. Apply non-negotiable gates before scoring. Unknown dimensions remain unscored. At each monthly review, explicitly Continue / Pivot / Pause / Conclude each priority package.

### B. Claim ledger and dossier quality
Every consequential public claim must link to an exact source and source version, define scope, state evidence class, include counterevidence/limitations and provide approved wording. A claim without adequate provenance is pending/unknown and must not be used as a discovery or causal claim. Project dossiers identify biological units, cohort overlap, missingness/exclusions, analysis deviations and the next falsification test where applicable.

### C. Reproducibility gate
A computational result cannot be labelled reproducible merely because code is committed. Record source version/checksum, data/sample mapping, environment, code revision, execution instructions, QC outputs and whether a clean rerun or independent check succeeded. If data access prevents rerun, label the limitation explicitly.

### D. Publication and external review gate
A release checklist confirms evidence traceability, rights/licensing, complete methods, figures/tables provenance, counterevidence, limitations, reproducibility statement and recorded review decision. Keep internal review, external methodological review, preprint, submission, peer review and publication distinct. Obtain explicit approval before external release or contact.

### E. Website and communication quality
Website QA reports separately: source audit, automated checks, deployed-page check, manual mobile review and accessibility/keyboard/contrast review. Keep the research register bilingual, ECS-first and linked to project dossiers and transparency resources; preserve separate atlas designs. Social communication uses verified, source-linked claims with evidence labels and accessibility review. Track draft, approved, scheduled, published and failed separately.

### F. Monthly scorecard template
| Domain | Required fields |
|---|---|
| Portfolio | Priority, decision, blocker, next decisive action, last verified |
| Claims | Claims reviewed, fully sourced, pending, corrected/superseded |
| Reproducibility | Packages complete, reruns successful, reruns blocked |
| Publication | Reports, deposits, preprints, submissions, peer-reviewed papers separately |
| Website | Source checks, deployed checks, accessibility checks, open defects |
| Communication | Drafts, approved, scheduled, published, reach, engagement, qualified discussion |
| Network | Candidates, approved contacts, replies, reviews, collaborations |
| Resources | Actual costs, access limits, eligible opportunities |

Every metric carries a timestamp, source and measurement window. Establish baselines before numeric growth targets.

### G. First implementation sequence
1. Reconcile the existing V4 operating board and current agent roles before changing schedules.
2. Add claim-ledger fields to the existing knowledge registry; do not create a second database.
3. Identify the three current priority packages using the rubric and current blockers.
4. Add a reproducibility checklist to active project dossiers.
5. Establish source/deployed/manual website QA evidence separately.
6. Capture a first dated website/social/network baseline.
7. Review after 30 days and adjust only on documented evidence.


## V7.1 priority scoring decision — 2026-12-12

The initial evidence-based triage is recorded in [V7.1 priority scoring decision](operations/v7.1-priority-scoring-2026-12-12.md). The provisional weighted order is FAAH rs324420 (3.65/4), GPR55 structural biology (2.95/4), and MOL-AGE-001 (2.85/4). These scores rank near-term work packages only; they are not probabilities of discovery or scientific-quality ratings.

**Operating allocation:** FAAH is the primary active package; GPR55 is the secondary bounded audit; MOL-AGE-001 remains conditional/blocked for inferential modeling and may proceed only with provenance and matrix checks. Re-score on the explicit evidence/access triggers in the decision record.


## FAAH 30-day execution package

The primary P0 package is now specified in [MOL-FAAH-001 — 30-day execution package](faah-rs324420/faah-rs324420-30-day-execution-package-2026-12-12.md). It separates the human lipid-association synthesis from the secondary BDNF/dementia-preprint branch, defines source-level allele/phenotype harmonization, cohort-overlap checks, stop criteria and release gates. The review date is 2027-01-11. The package is a plan; it does not imply the listed analyses or retrievals are complete.
