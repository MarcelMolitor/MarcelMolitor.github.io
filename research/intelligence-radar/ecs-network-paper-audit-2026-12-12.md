# ECS network-analysis paper audit — 2026-12-12

## Source

Shridhar A, Dixit SM, Torres A, Gaudino R. *Integrative network analysis reveals organizational principles of the endocannabinoid system*. Journal of Cannabis Research. 2026;8:83. Published 13 May 2026. DOI: 10.1186/s42238-026-00447-3. PMID: 42129940. Open access, CC BY 4.0.

- Article: https://link.springer.com/article/10.1186/s42238-026-00447-3
- Full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC13344038/
- Code/data repository identified by the article: https://github.com/aanyashridhar/ECS-Network

## What the study actually did

- Curated 40 ECS-associated human proteins and 40 ECS-relevant chemicals.
- Integrated protein–protein associations from STRING (reported confidence threshold 0.7) and protein–chemical associations from ChEMBL.
- The combined network contained 80 nodes and 218 edges; separate protein–protein and protein–chemical networks were also analysed.
- Graphs were unweighted and undirected. ChEMBL protein–chemical associations were not filtered by quantitative affinity/activity (Ki, Kd, EC50, IC50); each protein–chemical pair was represented as one binary association.
- Applied degree, betweenness, closeness and eigenvector centrality; Louvain community detection; and removal of selected high-centrality nodes.
- Reported CB1/CB2 as prominent nodes; GPR55, TRPV1, PPARα, COX-2, FAAH and DAGLα also ranked highly under selected metrics. Removing CB1 changed relative centrality in the remaining static graph, including increased relative prominence of CB2 and GPR55.

## Critical interpretation

This is a useful **static, curated network-topology resource**, not a dynamic or causal model of ECS physiology.

1. An undirected edge does not encode activation vs inhibition, binding direction, tissue, cell state, subcellular location, time, dose or effect size.
2. A ChEMBL association is not a standardized potency measurement; treating every protein–chemical pair as a binary edge can make weak and strong evidence appear equivalent.
3. STRING connectivity is an association layer and should not be read as proof of direct physical binding for every edge.
4. Removing a node in silico and observing changed centrality is a topological reconfiguration, not biological compensation or a measured perturbation response.
5. The fixed 40-protein/40-chemical starting set and database coverage determine what the network can discover. Results are conditional on that curation.
6. The article itself identifies directionality, signaling dynamics and tissue/context specificity as future extensions.

## Relevance to MOLITOR Research

This paper overlaps conceptually with the V7.0 Knowledge Registry and ECS Intelligence Radar, and it reinforces the value of connecting canonical and non-canonical ECS components. It does **not** establish a novel CB2–GPR55 mechanism or independently validate any MOLITOR hypothesis.

### Actionable research opportunity: context-aware ECS network v2

Build a separate, reproducible extension rather than merely repeating the published 80-node topology:

- preserve source-level provenance for every edge (database, record ID, evidence type, assay, species, tissue/cell context, date);
- distinguish direct binding, functional modulation, co-expression, pathway association and text-mined/indirect evidence;
- where supported, encode direction, sign, affinity/activity and uncertainty instead of collapsing all edges into binary undirected links;
- construct context-specific layers (e.g. microglia, neurons, peripheral immune cells) and compare their topology;
- model perturbation scenarios as explicit hypotheses, not as evidence of biological compensation;
- test sensitivity to database, threshold, node-set and edge-type choices;
- publish a comparison against the 2026 reference network with full code, frozen input versions and negative/ambiguous results.

### Candidate hypothesis for prioritization

**MOL-ECS-NET-001 (candidate):** the relative network influence of ECS receptors and lipid-metabolic enzymes changes across cell states and inflammatory contexts, and a single global ECS graph may conceal context-specific dependencies.

This is a proposal for analysis, not a result. It needs a pre-registered node/edge inclusion policy and at least two independently sourced context layers before testing.

## Decision

- Literature relevance: HIGH.
- Direct experimental evidence for MOL-ECS-001/CB2 duration dependence: NONE.
- Novelty claim: NOT JUSTIFIED.
- Follow-up: inspect the authors' public repository and supplementary tables, then design a context-aware replication/extension with a frozen evidence schema.

## Sources

- Shridhar et al. 2026, full text and methods: https://link.springer.com/article/10.1186/s42238-026-00447-3
- PubMed record: https://pubmed.ncbi.nlm.nih.gov/42129940/


## Superseding source-data audit — 2026-12-12

A subsequent direct inspection of the authors' public CSVs identified a critical chemical identity/descriptor issue. Multiple chemical labels are paired with incompatible PubChem IDs, IUPAC names and molecular formulas (including OEA, PEA, THCV, CBD, arachidonic acid, THCA and others). The combined 80-node/218-edge graph also contains seven isolated nodes across eight connected components.

See the separate [ECS-Network source-data quality audit](ecs-network-source-data-quality-audit-2026-12-12.md) for examples, PubChem cross-checks, graph component counts and a reproducible repair plan.

**This finding supersedes the earlier provisional follow-up recommendation:** the combined network is now NO-GO for chemical-node interpretation or reuse until all 40 chemical records and all 126 protein–chemical edges have been reconciled. The paper remains useful as a published static-network reference and methodological starting point, but its chemical rankings must not be used as evidence for MOLITOR Research. The protein-only PPI network is held separately pending its own provenance audit. MOL-ECS-NET-001 remains a candidate research question only.


Expanded PubChem cross-checks added: additional mismatches confirmed for Noladin, Δ8-THC, 12-HETE, 15-HETE, LTB4 and NADA. Full 40/40 reconciliation remains pending; no error percentage is asserted. See `ecs-network-source-data-quality-audit-2026-12-12.md`.
