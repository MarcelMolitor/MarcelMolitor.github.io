# MOL-AGE-001 — independent review packet

2026-12-11. Review requested, not completed. No biological classifier fitted.

## Review inputs
- mol-age-001-study-protocol-2026-12-11.md
- mol-age-001-gse267529-bulk-pilot-amendment-2026-12-11.md
- mol_age_001_bulk_synthetic.py (f6e561e33775e1521c8e3d353fb36252d4fe5e3e)
- mol_age_001_paired_synthetic.py (5cd79d2e89695acb58ac466b733bd711eb787178)
- mol_age_001_input_validation.py (6be9325b85577a66179e4ce46f5d2eb9f0874db4)
- mol-age-001-real-input-audit-results-2026-12-11.json (run 48768486327)
- mol-age-001-null-calibration-results-2026-12-11.json (run 48763153430)
- mol-age-001-paired-panel-validation-results-2026-12-11.json (run 48762441789)

## Questions for a reviewer
1. Verify training-only scaling, control matching and held-out predictions; assess fold-specific rather than fixed control panels.
2. Check donor independence, sex balance, input ordering, identifier mapping and ERCC exclusion.
3. Evaluate the observed LOO sex-baseline artifact, paired holdout sensitivity and the initial false-positive null result; ten further null draws had zero passes, exact 95% CI 0–30.85%. Neither proves calibrated inference.
4. Check variance tolerance, convergence, deterministic reproducibility, eligibility and input rejection tests.
5. Assess whether experimental batch allocation is sufficient for the proposed pilot. Supplementary PDF remains unexamined; Excel index/header and Word keyword screens did not resolve provenance.
6. Recommend accept/revise/reject for each item with evidence and explicit limitations. Do not equate an exploratory bulk age classifier with a validated single-cell biological aging clock.

## Release gate
Independent review must be documented separately; this packet is not an independent review. No real-data fitting under existing unresolved provenance gate. Any exploratory exception requires a dated prospective decision and author approval. No outreach or formal publication authorized.
