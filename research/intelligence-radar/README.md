# MOLITOR ECS Intelligence Radar — specification V1.0

**Created:** 2026-12-12  
**Status:** architecture/specification only; no recurring job or live feed has been configured.

## Objective

Surface relevant, traceable ECS research developments and map them to active MOLITOR projects. The radar is a discovery and triage layer, not an automated evidence-grading engine and not a substitute for reading papers or auditing datasets.

## Source families

| Source family | What to monitor | Candidate identifiers/filters | Required verification |
|---|---|---|---|
| Europe PMC / PubMed | New papers, reviews, preprints where indexed | ECS, FAAH, CNR1/CB1, CNR2/CB2, GPR55, GPR18, GPR119, TRPV2, TRPM7, PPAR, endocannabinoid, lipid mediators, microglia | Confirm publication type, date, DOI/PMID, species, tissue, assay and full-text availability |
| GEO / NCBI SRA | Transcriptomic and sequencing datasets | gene/target terms plus microglia, macrophage, brain, immune, aging, inflammation | Check sample metadata, biological units, design, raw/processed files, platform and access terms |
| PRIDE / ProteomeXchange | Proteomics, lipid-associated proteins and glycoproteomics | FAAH, GPR55, CNR2, ECS targets, glycopeptide, lipid metabolism | Check manifest, sample-to-file mapping, instrument, replicate structure, processing and license |
| RCSB PDB / EMDB | Receptor structures and cryo-EM maps | GPR55, CB1, CB2, GPCR, G-protein complexes | Inspect construct mutations, ligands, chains, resolution, map availability and publication |
| GWAS Catalog / dbSNP / Ensembl | Variant associations and annotation | rs324420, FAAH, ECS lipid traits, immune/neural traits | Harmonize genome build, alleles, ancestry, phenotype, effect scale and cohort overlap |
| ClinicalTrials.gov / WHO ICTRP | Human interventional and observational studies | cannabinoid/ECS targets, FAAH inhibitors, CB2/CB1, inflammatory and neurological contexts | Verify study status, intervention, endpoints, population, dates and registry record |
| Crossref / OpenAlex | DOI metadata, citation graph and related works | DOI, PMID, author, institution, topic | Treat citation counts and author matches as metadata requiring disambiguation |

Source coverage and API availability must be rechecked before implementation. This table is a proposed source map, not proof that every feed has been connected.

## Topic-to-project routing

- **FAAH / rs324420 / N-acyl lipids / NAE / N-acyl amino acids** → MOL-FAAH-001.
- **GPR55 / glycosylation / N171 / N5 / G13 / β-arrestin / cryo-EM / HDX-MS** → MOL-GPR55-STRUCT, MOL-GPR55-GLYCO, MOL-GPR55-HDX.
- **CB2 / CNR2 / lysosome / TLR / cell state / intervention duration** → MOL-ECS-001.
- **ECS aging / microglia / RNA-seq / ABHD6 / MGLL / CNR2 / GPR55** → MOL-AGE-001.
- **ECS receptor structures and experimental methods** → MOL-ECS-CRYO.
- **Broad educational or evidence resources** → MOL-ECS-PLATFORM.

Routing is a candidate suggestion. A human review must confirm relevance before the item is attached to a project.

## Triage workflow

1. **Capture:** store title, source identifier, DOI/PMID/accession/PDB ID, publication or release date, source URL and retrieval date.
2. **Deduplicate:** merge records by stable identifier; preserve preprint-to-publication relationships.
3. **Classify:** literature, dataset, structure, clinical trial, method, funding or collaboration opportunity.
4. **Route:** suggest one or more project IDs with a short reason.
5. **Screen:** check source quality, study design, species, biological system, sample units, assay, data availability, licensing and potential cohort overlap.
6. **Evidence review:** record what the source directly demonstrates, what the authors infer, and what remains unknown.
7. **Action:** choose Read, Audit dataset, Compare, Add to hypothesis, Monitor, or Ignore with a reason.
8. **Update registry:** only after inspection; do not upgrade evidence status from a title/abstract alone.

## Radar record schema

| Field | Description |
|---|---|
| radar_id | Stable internal ID |
| source_id | DOI, PMID, accession, PDB ID or registry ID |
| title | Exact source title |
| source_family | Europe PMC, GEO, PRIDE, RCSB, GWAS Catalog, trial registry, Crossref/OpenAlex |
| published_or_released | Source date, with date type identified |
| retrieved_at | ISO timestamp |
| project_candidates | One or more project IDs |
| relevance_reason | Why it may matter |
| study_context | Species, tissue/cell, population, assay and design where known |
| evidence_summary | Direct observation, author interpretation and uncertainty separated |
| data_access | URL, availability and restrictions |
| license | Verified terms or unknown |
| action | Read, Audit, Compare, Monitor, Ignore |
| owner | Research-development, data-analysis or strategic coordination role |
| status | New, screened, in-review, actioned, archived |
| last_checked | ISO date |

## Search and alert policy

- Search by stable target identifiers and controlled synonym groups; do not rely on one broad phrase.
- Use incremental date windows and source-specific pagination to avoid missing records.
- Store query text, source, retrieval date and result count for reproducibility.
- Use a rolling review window; deduplicate before alerting.
- Escalate only items with a plausible project connection or meaningful methods/data opportunity.
- Avoid repeatedly reporting unchanged records.
- No claims of comprehensive coverage: indexing delays, missing full text and API limits are expected.

## Output format for each radar item

**New item:** exact title and source identifier  
**Why it matters:** project-specific relevance, not hype  
**What is actually known:** direct source evidence  
**What remains unknown:** key limitations and missing metadata  
**Suggested next action:** one bounded, testable step  
**Evidence status:** identified / inspected / exploratory / validated / independently replicated / externally reviewed / null / blocked

## Governance and implementation boundary

- This specification does not create an automation, schedule, agent, account connection or API credential.
- Do not store API tokens in public files or conversation messages. Use approved secret storage only if a connector or workflow is later configured.
- Do not scrape sources contrary to their terms; use documented APIs and respect rate limits.
- Do not automatically download large sequencing or proteomics datasets. Inspect metadata and expected file sizes first.
- Do not contact authors, collaborators, funders or institutions automatically.
- Do not change project protocols or publish research claims based on radar alerts.
- Integrate review into existing agent responsibilities and schedules only after prompt/configuration synchronization is explicitly approved and verified.

## First bounded pilot

Run a manual, source-linked pilot across three streams:
1. GPR55: new glycoproteomics, HDX-MS, structural and signaling literature/data relevant to N171/N5 and pathway bias.
2. FAAH: rs324420, circulating N-acyl lipids, ancestry-specific LD and independent pQTL/metabolomics evidence.
3. Microglia/ECS: CNR2, GPR55, ABHD6/MGLL, lysosomal and TLR-response datasets with sample-provenance checks.

The pilot is complete only when each candidate item has a source identifier, retrieval date, project route, evidence/limitations note and an explicit action decision. No new recurring schedule is implied.
