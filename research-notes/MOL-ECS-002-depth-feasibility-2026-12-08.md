# MOL-ECS-002 — conditional co-detection feasibility across nested depth selections

2026-12-08. Exploratory secondary arithmetic audit of archived sample-level counts; not peer reviewed.

Source: [harmonized result](MOL-ECS-002-HARMONIZED-RESULT-01.md), pinned revision 73ac2533abeed2a3ddbfd8cb23d69717febda3a3. The previous [detection limits note](MOL-ECS-002-DETECTION-LIMITS-01.md) already computed the QC reference. This extension independently recalculates that reference and applies the same formula to the nested 2000–6000 UMI subset. CNR2 is the gene encoding CB2. The two subsets are not independent experiments.

For each sample with n selected barcodes and a CNR2-positive and b GPR55-positive labels, conditional uniform random allocation of b labels gives E(overlap)=ab/n and P(zero)=product(i=0..b-1)(1-a/(n-i)). Both source margins equal the single-positive counts because observed overlap is zero. Products across samples assume independent reference permutations, not independent biological replicates.

| Selection | Barcodes | Samples with both margins nonzero | Expected overlap | P(zero) | P(at least one) |
|---|---:|---:|---:|---:|---:|
| Fixed QC marker OR | 9786 | 2/8 | 0.023954 | 0.976265 | 0.023735 |
| Nested depth subset | 5613 | 2/8 | 0.017370 | 0.982726 | 0.017274 |

## Sample-level contribution

| Sample | QC expected overlap | Depth expected overlap |
|---|---:|---:|
| PM039 | 0.000000 | 0.000000 |
| PM043 | 0.017937 | 0.009132 |
| PM048 | 0.000000 | 0.000000 |
| MA004 | 0.000000 | 0.000000 |
| PM052 | 0.006017 | 0.008237 |
| SC004 | 0.000000 | 0.000000 |
| SC005B | 0.000000 | 0.000000 |
| SC010 | 0.000000 | 0.000000 |

## Interpretation

Only samples with both observed margins positive contribute to the fixed-margin expectation. The depth restriction does not resolve the near-zero expected overlap. Zero observed double-positive barcodes are therefore unsurprising under this specific reference, and neither support nor refute functional receptor interaction. Unknown dropout, ambient RNA, cell-state heterogeneity, marker-based cell selection, and donor mapping remain unresolved. No disease comparison, causal inference or biological sample size calculation follows. Do not equate transcript detection with protein proximity or signaling. Next prioritize validated cell-specific protein evidence and factorial receptor perturbation over further filtering of these sparse counts.
