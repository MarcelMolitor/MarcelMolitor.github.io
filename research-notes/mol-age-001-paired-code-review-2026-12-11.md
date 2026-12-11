# MOL-AGE-001 — static code review
2026-12-11. Reviewed research-notes/mol_age_001_paired_synthetic.py, introduced in 5cd79d2e89695acb58ac466b733bd711eb787178. This is a self-review, not independent review.

Confirmed by inspection: per-sample library normalization; training-only scaling, variance filtering and matching; nine excluded target genes; nearest 100 candidates with identifier tie-break; no duplicates within a control panel; complete held-out index partition; fixed seed per fold; balanced accuracy and AUROC; descriptive exceedance, not a formal p-value. Control panel membership differs across folds, so the comparator is an adaptive panel procedure, not 1000 fixed gene sets.

Remaining issues: count integer status and binary labels must be validated before coercion; sex length and encoding, donor identity and column mapping need explicit checks in a future real-data loader. Empty folds and single-class training must be rejected explicitly. Variance checks need a numerical tolerance sensitivity audit; no silent change of eligibility criteria. Test invariance to held-out expression changes at the level of training-only matching pools. Check deterministic repeated predictions, insufficient candidate failure and panel exclusion. Convergence warnings must fail the real-data entrypoint. No changes to running null simulation or original analysis criteria.

Real-data gate remains closed: preparation batch and independent cohort provenance unresolved. No biological outcomes inspected. Independent review still required.
