# GSE137444 external enriched-matrix expression report

Workflow run 47449804713 completed successfully. Results: [machine-readable output](gse137444-expression-results.json). Original study: Mancuso et al., https://doi.org/10.1038/s41593-019-0525-x.

| Minimum total count | Eligible barcodes | GPR55 positive | CNR1 positive | CNR2 positive |
|---|---:|---:|---:|---:|
| 0 (nonzero total) | 28062 | 173 | 30 | 465 |
| 1000 | 25689 | 172 | 28 | 460 |
| 2000 | 22573 | 169 | 27 | 440 |

At threshold 1000, GPR55 pooled detection is 0.669547%, equal-prefix mean 0.554663%, positive in six of seven prefixes. RM102 contributes 96/172 positives (55.81%); omitting it leaves 76/20467 (0.37133%), descriptive post-outcome sensitivity. Of 172 positive barcodes, 169 have one count, two have two counts, one has three counts. Co-detection: P2RY12 156, TMEM119 99, AIF1 160, CNR2 5, CNR1 0. Marker co-detection alone is not cell-type annotation.

The external v2 enriched matrix exhibits higher pooled detection than the selected GSE204702 v2 annotated microglia libraries (1/11410 at threshold 1000). This is not a matched comparison: cell selection, depth, tissue, donors, processing and feature counting differ. It cautions against interpreting chemistry alone as sufficient explanation. No causal inference or significance testing. Raw UMI provenance, original cell labels and cross-cohort donor independence still require confirmation. No rarefaction performed here. Next: verify annotation mapping and count provenance, then evaluate fixed-depth sensitivity separately. No novelty or protein/function claim.
