# MOLITOR ECS Microglia release candidate — reproducibility check
2026-12-03

The 1.0.0 release candidate contains 46 exact Git source files plus README, metadata draft, source manifest and SHA256SUMS. All 46 Git blob hashes matched. All JSON parsed and all 14 Python scripts passed syntax parsing. The archive passed ZIP integrity validation.

A new local rerun compared 13 scripts against their archived JSON with exact structure and values (floating-point tolerance 1e-11 relative, 1e-12 absolute). All 13 matched:
- gse178846_model_screen.py
- gse139192_environment_screen.py
- gse133432_environment_screen.py
- microglia_transplant_robustness.py
- microglia_normalization_screen.py
- gse139193_single_cell_screen.py
- gse139193_marker_screen.py
- gse133433_single_cell_screen.py
- codetection_reference.py
- transfer_gse249315.py
- transfer_gse249315_qc.py
- gse221013_time_profile.py
- gse255658_detection.py

The remaining audit_gse249315.py was successfully run in the original analysis but could not be rerun in this release check: its exact GENCODE v30 annotation download returned HTTP 503. No substitute annotation was used. The original audit output and its input hashes are retained.

This check establishes repeatability of the 13 executions on the same original inputs and method in the current environment, not independent scientific validation, novelty, or clinical evidence. The Zenodo package remains a candidate, no DOI has been assigned. Licensing requires author selection.
