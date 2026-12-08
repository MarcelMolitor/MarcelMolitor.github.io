# GPR18 expression-level computational reproduction

2026-12-08. Original archived Python script executed against the recovered normalized and batch-corrected expression matrices and 27-sample manifest, with a preserved copy of the archived CSV for comparison. Not a new FASTQ-to-count analysis or independent biological replication.

All 15,936 gene IDs in original order and corresponding symbols match. All six numeric columns (corrected_r, lognorm_r, mean_r, rank, corrected_q, lognorm_q) match for all 15,936 rows after CSV parsing: maximum absolute error zero for each. Joint BH yields 9 corrected and 2 lognorm targets below 0.05, with Nlrc5 and Aars in both; separate BH yields 17 and 2, same intersection. The original code uses df=18 for approximate correlation t tests and joint BH. Source annotations, residual assumptions and selected anchor remain limitations.

Input SHA-256:
- GSE173337_batch_corrected.txt.gz: 7e448160c23bcb7888d8fee53e82aa879cafc0caab99b246582e33c906dd3a76
- GSE173337_norm_count.txt.gz: d179ce5e1b4924acca9a795c3c24ed14b6b863939d0ffdb16f6f6bf84e80e77e
- GSE173337_sample_manifest.csv: 9bf4073a708a4322c59fc60f062075deb68db1f50cf3811c235799575e0813dc
- MOLITOR_GPR18_global.csv: 8690dce490115517fd2b142d82ab9dc34517a966dfa9990812f24e61dd5aeaf0
- molitor_gpr18_global.py: 9f1d4e084755ce5dad3397a3f04d1601ffa18543f4b518f985895ab95009bb21

Sample manifest: 27 samples, eight genotype/stimulus cells. WT unstimulated n=6; each remaining cell n=3. WT strain C57BL/6J; CB2-/- strain B6.Cg-Cnr2tm1Zim. Genotype and strain confounded. Same experiment represented twice, not independent samples. This establishes computational reproducibility of the archived analysis, not a causal pathway, receptor function or independently validated biology. No source FASTQ alignment, new dataset analysis, Zenodo deposit or ORCID update. The input matrices and full output were not redistributed in this commit. Next: independent cohort validation with prespecified targets and biological-unit metadata.
