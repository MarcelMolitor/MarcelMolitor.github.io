# GPR55 transcript detection — Zenodo release plan

Status: preparation, not deposited; no new DOI assigned.

Provisional title: GPR55 Transcript Detection in Human Microglia: An Exploratory Reanalysis of Public Single-Cell RNA Sequencing Data

## Release scope
- English research report, abstract, methods, results, limitations, and original-study citations.
- Original derived aggregate results for GSE204702, including pilot, prospective feasibility, chemistry follow-up, rarefaction, donor and cluster sensitivity analyses.
- Reproducible analysis source, tests, pinned input identifiers, checksums, environment versions, workflow logs or compact verified summaries.
- External GSE137444 results only after count-scale, feature, cell annotation and sample mapping checks; explicitly distinguish independent replication from external comparison with unresolved overlap.
- Include null and negative findings; no receptor activity or causal chemistry claims.

## Acceptance checklist
1. Freeze exact source commit and release manifest.
2. Independently recompute published numerical summaries from archived outputs.
3. Verify all workflow outcomes and document failed runs and corrections.
4. Record original data attribution and applicable reuse terms. Do not redistribute third-party raw matrices or participant-level metadata by default.
5. Apply CC BY 4.0 to original eligible report and derived data only; preserve existing software and third-party licenses.
6. Confirm authorship and ORCID with depositor; list AI assistance transparently.
7. Deposit as report/dataset with accurate resource type and explicit non-peer-reviewed status; add DOI to GitHub and website only after successful deposition.

## Draft abstract
Rare GPR55 transcript detection in human microglia may depend on sequencing depth, chemistry, donor composition and cell-state representation. We reanalyzed 18 selected donor libraries from GSE204702. At a threshold of 1,000 RNA UMIs, GPR55 was detected in 32 of 24,673 annotated microglia barcodes. Detection differed descriptively between v2 and v3 libraries. Exploratory fixed-depth and donor/cluster sensitivity analyses preserved the direction, but donor–chemistry confounding and sparse single-UMI signals limit interpretation. The original prospective contrast was feasibility-only due to insufficient eligible donors. External validation remains pending. These findings do not establish a causal technical effect, receptor protein expression, or biological function.

## Sources
Original study DOI: 10.1038/s41593-024-01764-7.
Local brief: gpr55-research-brief.md.
External protocol: gpr55-external-validation-plan.md.
Release requires actual depositor access; this document is not a Zenodo submission.
