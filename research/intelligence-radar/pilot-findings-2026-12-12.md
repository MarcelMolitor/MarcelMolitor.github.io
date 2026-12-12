# ECS Intelligence Radar — pilot findings, 2026-12-12

**Status:** source-screened candidates; no raw dataset downloaded and no independent analysis performed.  
**Purpose:** record high-relevance items discovered during the first bounded radar pass.

## Candidate 1 — FAAH rs324420 and Alzheimer's disease / aging

**Source:** Mori-Fegan DK et al. (2026), *Cognitive and Neuroanatomical Effects of Fatty Acid Amide Hydrolase Polymorphism rs324420 in Aging and Alzheimer Disease*. Alzheimer Disease & Associated Disorders 40(2):115–123. DOI: 10.1097/WAD.0000000000000723; PMID: 42127232.

**Reported design:** 1,507 ADNI participants (631 cognitively normal; 876 Alzheimer's disease/mild cognitive impairment); cross-sectional and 48-month longitudinal models; genotype carrier status examined in interaction with amyloid-β PET positivity.

**Reported observations in the abstract:** selected cognitive and regional brain-volume associations differed by amyloid status and diagnostic group. The authors interpret some results as potentially neuroprotective in amyloid-positive groups.

**Why it matters:** this extends the FAAH rs324420 portfolio beyond circulating N-acyl lipids into a human brain-aging/AD context and suggests a biomarker-context interaction worth scrutinizing.

**Critical limitations / unresolved checks:**
- The abstract is not enough to audit genotype coding, model covariates, missingness, multiplicity, subgroup sizes, effect estimates and confidence intervals.
- Observational genotype associations do not establish that rs324420 or reduced FAAH activity causes neuroprotection.
- The result is not an independent replication of the previously documented NAE/N-acyl-lipid associations; it is a different phenotype and cohort.
- Need full-text and supplementary review, exact effect-allele/coding harmonization, ADNI cohort overlap checks against any future comparator, and sensitivity review.

**Radar decision:** `AUDIT` — high-priority literature follow-up for MOL-FAAH-001; do not upgrade the variant's overall evidence level based on abstract alone.

**Source:** [PubMed PMID 42127232](https://pubmed.ncbi.nlm.nih.gov/42127232/); [DOI](https://doi.org/10.1097/WAD.0000000000000723).

## Candidate 2 — Lysosomal dysfunction and disease-associated microglia

**Source:** Balak CD et al. (2026), *Lysosomal dysfunction drives a transcriptional and epigenetic signature found in disease-associated microglia in neurodegenerative diseases*. Immunity 59(8):2142–2163.e8. DOI: 10.1016/j.immuni.2026.07.008; PMID: 42546694.

**Reported biology:** a mouse MPS-IIIA / Sgsh-deficiency model; microglia are strongly affected, with MITF/TFE-family factors cooperating with AP-1/ATF, C/EBP and PU.1/ETS in lysosomal-stress-associated transcriptional and epigenetic changes. The authors also report overlap with microglial signatures from age-related neurodegeneration models and human Alzheimer's disease.

**Public data resources identified:**
- **GSE278447:** bulk sorted-cell RNA-seq (listed in the paper's data-availability statement).
- **GSE278448:** single-cell / single-nucleus RNA-seq (listed in the paper's data-availability statement).
- **GSE278449:** RNA-seq; GEO describes temporal polyA RNA-seq of sorted ex vivo microglia and ASO knockdown experiments, among other designs.
- **GSE278451:** scRNA-seq / snRNA-seq; GEO lists 10 samples and the Sgsh WT/heterozygous/KO contexts.
- **BioProject:** PRJNA1167281.

**Why it matters:** this offers a newer, richer lysosomal-stress comparator for MOL-AGE-001 and a possible cross-dataset framework for examining lysosomal, microglial and immune programs. It may help refine gene-set coverage and distinguish age-associated from disease/lysosomal-stress-associated signatures.

**Critical limitations:**
- This is an SGSH-deficiency / MPS-IIIA model, not a direct CB2, FAAH or GPR55 experiment.
- It is not a direct replication of MOL-ECS-001 or the GSE208386 age-by-LPS question.
- Each GEO series has its own sample design and biological-unit structure; do not combine sample counts across accessions without resolving overlaps and animal/pool mapping.
- Raw sequencing resources may be large. Inspect metadata and file sizes before downloading.
- No expression matrices, differential expression, enrichment or cross-study comparison have been calculated in this pilot.

**Radar decision:** `AUDIT_METADATA` — high-priority dataset-provenance and gene-panel review for MOL-AGE-001; no inferential analysis until the sample design is verified.

**Sources:** [Immunity article DOI](https://doi.org/10.1016/j.immuni.2026.07.008); [PubMed PMID 42546694](https://pubmed.ncbi.nlm.nih.gov/42546694/); [GSE278449](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE278449); [GSE278451](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE278451); [BioProject PRJNA1167281](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1167281).

## Candidate 3 — GPR55 glycosylation and atypical activation

**Source:** Claff T et al. (2026), *Molecular insights into GPR55 modulation reveal an atypical activation mechanism and glycosylation-dependent efficacy regulation*. Nature Communications 17, 11079. DOI: 10.1038/s41467-026-78538-1; PMID: 42926240; PRIDE PXD078417.

**Radar status:** already represented in the GPR55 glycoproteomics and HDX-MS work packages. Do not create a duplicate record. The next action remains a source-level audit of supplementary spectra, HDX peptide tables and the PRIDE manifest.

**Source:** [Nature Communications article](https://doi.org/10.1038/s41467-026-78538-1); [PRIDE PXD078417](https://www.ebi.ac.uk/pride/archive/projects/PXD078417).

## Pilot summary and next actions

| Priority | Candidate | Project | Next bounded action |
|---|---|---|---|
| 1 | ADNI rs324420 × amyloid study | MOL-FAAH-001 | Obtain full text; extract model covariates, subgroup sizes, effect estimates, multiplicity and genotype coding |
| 2 | Sgsh / lysosomal microglia datasets | MOL-AGE-001 | Audit all four GEO accessions, sample relations, animal/pool units, matrices, platforms and data sizes |
| 3 | GPR55 glycoproteomics / HDX | MOL-GPR55-GLYCO / HDX | Inspect Supplementary Data 1 and 4 and PRIDE manifest |

## Governance

This is a discovery-screening log, not a systematic review. Search coverage is not exhaustive. Search-result abstracts and GEO metadata are not substitutes for full-text methods, raw data or sample-provenance checks. No independent replication, new biological discovery or completed reanalysis is claimed.


## New critical follow-up: published ECS network source-data quality (2026-12-12)

Direct inspection of the public ECS-Network repository's four core CSVs found multiple major chemical identity/descriptor inconsistencies in its 40-row chemical node table. Spot-checked examples include OEA, PEA, THCV, CBD, arachidonic acid, THCA, NAGly, NADA, LEA and Virodhamine. The same edge files contain 92 PPI edges and 126 protein–chemical edges; independently parsed graph topology yields 80 nodes, 218 edges, eight connected components and seven isolated nodes.

This is a **data-quality concern, not proof of misconduct or proof that every reported topology is wrong**. It does mean chemical-node centrality labels and any biological interpretation involving those chemical identities must be held until the complete node table and all protein–chemical edge records are reconciled.

Detailed audit: [ECS-Network source-data quality audit](ecs-network-source-data-quality-audit-2026-12-12.md).

Decision: combined chemical network NO-GO for mechanistic reuse pending identity/edge audit; protein-only PPI network separately held for provenance audit. The original authors' repository was not modified. No corrected network or new biological mechanism has been produced.


Expanded PubChem cross-checks added: additional mismatches confirmed for Noladin, Δ8-THC, 12-HETE, 15-HETE, LTB4 and NADA. Full 40/40 reconciliation remains pending; no error percentage is asserted. See `ecs-network-source-data-quality-audit-2026-12-12.md`.


## Follow-up action — reproducible chemical identity screening

A read-only validator scaffold has now been committed: [README](../ecs-chemical-identity-validator/README.md), [Python script](../ecs-chemical-identity-validator/validate_chemical_identities.py), [40-label review manifest](../ecs-chemical-identity-validator/identity_review_manifest.csv).

**Status:** implementation committed; execution pending local retrieval of the two frozen upstream CSVs. The manifest deliberately leaves all 40 entities unresolved. This tool checks existing-CID descriptors and label membership only; it does not validate any of the 126 pharmacological edges. The combined network remains NO-GO for mechanistic reuse pending complete identity and assay-level evidence review.


### Validator hardening — v0.2.0

- Added duplicate checks for chemical labels, PubChem CIDs, manifest labels and protein–chemical edge pairs.
- Added a blank protein-label count and duplicate-edge marker to the edge audit.
- SMILES comparison now checks both PubChem isomeric SMILES and connectivity-only SMILES before raising a review flag.
- Added three network-free unit tests for the duplicate-detection helper. Tests are committed, not yet run.

This remains a structural screening tool. It does not resolve identity or validate pharmacological evidence.


### New deliverable — 126-edge evidence register

Created a row-per-edge review ledger for the upstream ECS-Network protein–chemical edge file: [CSV register](../ecs-chemical-identity-validator/interaction_evidence_register.csv), [schema](../ecs-chemical-identity-validator/schema.json), [review protocol](../ecs-chemical-identity-validator/interaction-evidence-register-README.md).

**Source snapshot:** `aanyashridhar/ECS-Network/data/Edges/ecs_protein_to_chemical_edges.csv`, Git blob `1d9e2bd4b1ad1df9cf2235e52251342427683d1f`. The table has exactly two source columns (Chemical, Protein). The new 126 rows preserve source labels and stable IDs; identity, target mapping and evidence statuses are all `unassessed`. No primary assay has yet been independently verified. ChEMBL evidence retrieval must connect activity records to assay and source-document records, not rely on compound/target names alone.


## AEA / 2-AG × CB1 / CB2 primary evidence pilot — 2026-12-12

A bounded literature screen was completed for four source-network edges: AEA–CNR1, AEA–CNR2, 2-AG–CNR1 and 2-AG–CNR2. Primary functional evidence was located in two different contexts: Savinainen et al. 2001 (PMID 11588122; rat cerebellar membranes/brain sections; [35S]-GTPγS CB1-dependent G-protein assay) and Sugiura et al. 2000 (PMID 10617657; human HL-60 cells expressing endogenous CB2; intracellular Ca2+ assay with antagonist and pertussis-toxin controls).

The pilot does **not** establish direct binding for all four pairs, nor does it provide comparable potency values. AEA was described as a partial/weak partial agonist in these functional systems; 2-AG showed full-efficacy activity, with CB1 apparent potency affected by degradation during incubation. Species and assay context remain distinct (rat native CB1 tissue vs human HL-60 endogenous CB2). The evidence register now documents four rows with primary source provenance; chemical identity remains candidate-only, target mapping context-limited, and human curation pending.

Detailed report: [AEA / 2-AG primary evidence pilot](../ecs-chemical-identity-validator/aea-2ag-cnr1-cnr2-evidence-pilot-2026-12-12.md). Updated rows: ECSNET-001, ECSNET-002, ECSNET-007, ECSNET-008.


### ChEMBL / IUPHAR crosswalk extension — AEA and 2-AG

The four-edge pilot was extended with IUPHAR/BPS activity-chart crosswalks to ChEMBL molecule identifiers and species-specific targets. AEA maps to CHEMBL15848; human CNR1/CNR2 targets are CHEMBL218/P21554 and CHEMBL253/P34972. 2-AG maps to CHEMBL122972; human/rat CNR1 targets include CHEMBL218/P21554 and CHEMBL3571/P20272; human/mouse/rat CNR2 targets include CHEMBL253/P34972, CHEMBL5373/P47936 and CHEMBL2470/Q9QZN9. The 2-AG IUPHAR identity page cross-references PubChem CID 5282280 and ChEBI CHEBI:52392.

This is a target/molecule crosswalk and literature lead list, **not** individual ChEMBL activity/assay-ID reconciliation. The activity and assay ID fields remain blank pending retrieval of the underlying records. Binding and functional assays, species, and model systems are not pooled. See the [detailed pilot report](../ecs-chemical-identity-validator/aea-2ag-cnr1-cnr2-evidence-pilot-2026-12-12.md) and [updated register](../ecs-chemical-identity-validator/interaction_evidence_register.csv).


## FAAH state–genotype–lipid–imaging synthesis

New integrated review separates rs324420-associated lipid genetics from short-term cannabis abstinence PET and plasma studies. It identifies unresolved cohort overlap and explicitly blocks claims of genotype-specific PET trajectories pending larger longitudinal data. See `research/faah-rs324420/faah-state-genotype-lipid-imaging-synthesis-2026-12-12.md`.