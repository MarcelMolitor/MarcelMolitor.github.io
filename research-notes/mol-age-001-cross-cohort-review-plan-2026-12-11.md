# MOL-AGE-001 — prospective cross-cohort review plan

2026-12-11. No biological age-specific ECS outcomes examined. Null calibration run 48763153430 in progress at status check.

## Distinct questions
1. Within-cohort prediction: does the frozen nine-gene panel outperform matched controls under the prespecified validation design?
2. Cross-cohort transfer: can a model fitted in a discovery cohort predict independent animals without fitting on their age labels?
3. Independent association replication: do prespecified gene-level age effects agree across cohorts? This is not equivalent to classifier transfer.

## Current limitations and gates
GSE267529: raw integer gene counts, 20 animals, complete panel, unresolved preparation batch. GSE127542: 12 normalized sample columns, complete panel, technical replicates in source metadata, normalization details, sex, independence and strain anomalies not resolved. Do not equate already normalized counts with raw CPM or pool the matrices. No cross-cohort classifier until compatible inputs and a frozen harmonization procedure are justified. Prefer obtaining raw gene counts with verified sample mapping; merge genuine technical replicates only at raw count level when justified by library provenance. No target-label-based scaling or tuning. Record missing metadata without inventing values.

## Review packet
Freeze discovery and independent validation roles before outcomes; document mapping and sample independence, normalization and batch provenance, original protocol and amendments, held-out prediction metrics, uncertainty, control-panel construction, negative results and limitations. A synthetic smoke test does not establish biological accuracy. If transfer is not feasible, report feasibility failure rather than substituting a favorable analysis. Any new endpoints require dated prospective amendment. No real-data fitting until existing gate is addressed; no result promotion without Marcel's approval.
