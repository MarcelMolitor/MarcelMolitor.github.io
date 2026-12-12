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
