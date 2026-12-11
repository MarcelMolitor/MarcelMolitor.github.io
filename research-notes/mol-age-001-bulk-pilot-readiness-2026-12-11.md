# MOL-AGE-001 — bulk pilot readiness

2026-12-11. No real age-specific ECS expression outcomes inspected.

GSE267529: 20 individual animals, all nine genes uniquely mapped, 92 ERCC rows all zero; omit ERCC from biological library denominators. SRA and ENA metadata do not establish preparation batch allocation. GSE127542: 12 normalized biological sample columns, all nine symbols uniquely identified, 16 sequencing records including technical replicates. Independence, strain metadata anomalies, normalization and replicate aggregation still need confirmation. Do not combine counts across studies or apply raw-count CPM normalization to already normalized counts without a separately frozen transfer protocol.

Synthetic test run 48761506537: 20 held-out folds, 1000 matched panels per fold, 20 ECS and 20 sex-only fits, 20000 control fits in the main synthetic experiment. Additional constant-target failure test. Status in progress at checkpoint; no test success claimed. Before real fitting, independently review exact input gene mapping, integer counts, label/sample alignment, unique biological units, training-only matching, threshold convention, convergence handling and deterministic reproducibility. Test matching exclusion and insufficient-candidate failure explicitly. A synthetic positive control does not validate biological accuracy or establish novelty.

Decision: real-data gate remains closed pending documented provenance assessment and code review. If provenance cannot be recovered, record the uncertainty and distinguish any explicitly approved exploratory sensitivity analysis from primary validation. No changes to original endpoints or publication permission.
