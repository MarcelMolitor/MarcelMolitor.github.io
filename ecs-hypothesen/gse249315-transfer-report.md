# MOLITOR-GPR55-CB2-01 — GSE249315: feasibility and exploratory transfer result
2026-12-03. Actual secondary analysis of public human microglia transcriptomic data. Not independent replication, confirmed novelty, receptor-level result or clinical evidence.

## Source and feasibility
Snijders et al., human microglia responsome, [GSE249315](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE249315). Raw estimated count matrix (58,929 rows, 398 sample columns) and Series Matrix metadata downloaded from GEO. GENCODE v30 GTF provides exact versioned Ensembl mappings. All 398 sample titles correspond after normalizing IFNgamma/IFNy spelling. One title-treatment discrepancy (LPS versus R848) excluded from paired analysis, as was unknown region. There are 108 paired LPS/unstimulated donor-region title sets, 54 donor-title keys. Donor IDs and region labels are title-derived, not independently reconciled with official donor metadata. No individual donor measurements are published.

GPR55 positive estimated counts: 334/398; CNR2: 376/398; PTGS2: 398/398. CPM ≥1: 210, 301 and 397 respectively. These are detection summaries, not evidence of receptor protein or functional coupling. [Feasibility code](audit_gse249315.py) · [Aggregate JSON](gse249315-feasibility.json).

## Frozen exploratory transfer comparison
[Plan committed before computing this contrast](gse249315-transfer-contrast-plan.md), after some marginal LPS values were inspected and candidate selected in prior exploratory MacroMap macrophage analysis. Complete matched donor-region sets with control, LPS and R848: 33; 26 donor-title keys. Within-region log2(CPM+0.5) differences, averaged per donor; Spearman rank correlations and joint donor bootstrap.

| Statistic | Observed |
|---|---:|
| CNR2–PTGS2 response correlation, R848 | -0.0161 |
| CNR2–PTGS2 response correlation, LPS | 0.2130 |
| R848 minus LPS | -0.2291 |
| Bootstrap percentile 95% interval | [-0.7278, 0.2773] |
| Pseudocount 0.1 contrast | -0.1997 |
| Pseudocount 1.0 contrast | -0.2503 |
| Leave-one-donor-out contrast range | [-0.3585, -0.1300] |

The estimated contrast agrees directionally with the previous exploratory six-hour MacroMap result (more negative under R848 than LPS). The interval includes zero, and the individual correlation estimates are small. **No statistically clear transfer evidence.** Different cell models and estimators prevent a direct replication claim. No PGE2 release, protein, receptor perturbation or causal receptor interaction is measured.

## Reproduce
Download the following exact inputs, rename as shown, and verify SHA-256 against the feasibility/transfer JSON.
- counts.gz: https://ftp.ncbi.nlm.nih.gov/geo/series/GSE249nnn/GSE249315/suppl/GSE249315_Raw_Counts.txt.gz
- series.gz: https://ftp.ncbi.nlm.nih.gov/geo/series/GSE249nnn/GSE249315/matrix/GSE249315_series_matrix.txt.gz
- gencode30.gtf.gz: https://ftp.ebi.ac.uk/pub/databases/gencode/Gencode_human/release_30/gencode.v30.annotation.gtf.gz

```bash
python3 audit_gse249315.py /path/to/files > feasibility.json
python3 transfer_gse249315.py /path/to/files > transfer.json
```
Transfer code requires NumPy 2.3.5 and SciPy 1.17.0 (versions used here). [Transfer code](transfer_gse249315.py) · [Aggregate result JSON](gse249315-transfer-results.json).

## Next
Reconcile official donor metadata/QC and obtain independent targeted validation. Avoid retrospective endpoint substitution or claiming novelty without an adequate literature review. A credible final Zenodo release should bundle frozen code, data provenance, results including null-compatible uncertainty, and versioned limitations.

## Author QC reconciliation — follow-up 2026-12-03
The [author repository](https://github.com/RajLabMSSM/MiGASti) documents sample identity corrections (RNA/DNA mismatch and swaps), including changed donor assignment for one GFM group. Its [QC report](https://rajlabmssm.github.io/MiGASti/docs/2nd_pass/QC_cor.html) lists 50 exclusions; 1 normalized sample name overlaps the GEO count matrix. The [author metadata report](https://rajlabmssm.github.io/MiGASti/docs/2nd_pass/Metadata_cultured.html) reports 67 unique donors and 125 LPS/42 R848 samples, matching the GEO treatment metadata rather than raw title suffixes. GEO count titles encode 69 donor prefixes and include both old and corrected donor-prefix groups, so donor keys cannot be treated as fully reconciled.

A post-result conservative sensitivity excluded the entire two ambiguous donor prefixes (10 matrix samples) and all matching author QC exclusions, in addition to the original restrictions. All 33 complete region sets and 26 donor-title keys remained, and the correlation contrast and interval were unchanged (−0.2291, [−0.7278, 0.2773]). This is a same-dataset robustness check, not independent validation or a complete sample-level donor mapping. [Code](transfer_gse249315_qc.py) · [Aggregate results](gse249315-transfer-qc-results.json).

Targeted search did not identify an independent human microglia dataset with matched LPS/R848/control at six hours. [GSE255658](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE255658) and [GSE199154](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE199154) use other condition/time designs; they cannot directly replicate this contrast. No zero-excluding interval, novelty or receptor interaction claim.
