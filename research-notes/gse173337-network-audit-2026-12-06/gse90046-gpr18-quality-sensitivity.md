# GSE90046 external mouse validation: raw-count QC sensitivity

**Date:** 2026-12-06  
**Status:** exploratory secondary analysis; not a confirmatory replication.

## Source and design verification

The two uploaded archives `GSE90046_RAW.tar` and `GSE90046_RAW (1).tar` have identical MD5 checksums. The archive contains 21 per-sample gzipped count tables. GEO identifies this study as primary mouse microglia from C57BL/6 mice with myeloid C/EBPβ deletion (LysMCre-C/EBPβfl/fl) or floxed controls, treated for 6 h with vehicle, LPS, or LPS+IFNγ. The official sample descriptions identify A as LPS+IFNγ, C as vehicle, and L as LPS; suffixes 32/34/39/43 are KO and 33/35/44 are WT. This gives six genotype-by-treatment cells (4 KO or 3 WT samples per treatment).

The GEO records also say one 75 cm² flask was used per treatment condition. Repeated numeric suffixes across A/C/L look like a possible shared culture/block label, but GEO does not explicitly establish biological pairing. Therefore the six-cell model is primary; suffix-block models are reported only as exploratory sensitivity analyses.

Original count tables contain 16,205 valid numeric NCBI Gene IDs; 19 extra rows across the archive have blank IDs and blank counts and were dropped. No duplicated numeric Gene IDs were found within individual files. The two duplicate uploaded tar archives are byte-identical. NCBI Gene mappings verified: Gpr18 110168, Nlrc5 434341, Aars1 234734.

## Raw-count QC

- 21/21 samples have nonzero counts for all three target genes.
- Raw library totals: 2.12–5.13 million counts per sample.
- Detected genes (count > 0): 13,765–15,283 per sample.
- Expression: log2(CPM+1), with CPM denominators from raw library totals.

## Model results

The primary design residualizes expression against the six genotype-by-treatment cells. QC-adjusted models add standardized log10(raw library total) and detected-gene count. PCA sensitivity uses the top 2,000 residual-variance genes after six-cell and QC adjustment, excluding Gpr18, Nlrc5 and Aars1; the first one or two PCs are then added. Approximate partial-correlation t tests are used. BH q values are reported within each two-target model and across all 12 tests as a sensitivity analysis.

| Model | df | GPR18–NLRC5 r | p | pairwise BH q | across-12 BH q | GPR18–AARS1 r | p | pairwise BH q |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Six genotype-treatment cells | 14 | 0.522 | 0.0382 | 0.0764 | 0.0764 | -0.335 | 0.2045 | 0.2045 |
| + library size + detected genes | 12 | 0.753 | 0.00186 | 0.00372 | 0.0144 | -0.419 | 0.1357 | 0.1357 |
| + QC + PC1 | 11 | 0.759 | 0.00263 | 0.00526 | 0.0144 | -0.085 | 0.7837 | 0.7837 |
| + QC + PC1 + PC2 | 10 | 0.764 | 0.00383 | 0.00765 | 0.0144 | -0.133 | 0.6806 | 0.6806 |

The NLRC5 association strengthens after these particular QC adjustments and remains significant under the 12-test BH sensitivity. The AARS1 negative direction is not statistically supported and is unstable under PC adjustment. Leave-one-sample-out correlations in the six-cell+QC model ranged 0.607–0.811 for NLRC5 and -0.700–0.069 for AARS1.

### Exploratory suffix-block models

| Model | df | NLRC5 r | p | pairwise BH q | across-12 BH q | AARS1 r | p |
|---|---:|---:|---:|---:|---:|---:|---:|
| Suffix + treatment | 11 | 0.630 | 0.0210 | 0.0421 | 0.0505 | -0.386 | 0.1926 |
| Suffix + treatment + QC | 9 | 0.778 | 0.00479 | 0.00958 | 0.0144 | -0.355 | 0.2845 |

These models must not be interpreted as paired/repeated-measures analyses until the suffix labels are biologically verified.

## Interpretation and limitations

This independent mouse dataset supports a positive, group-adjusted GPR18–NLRC5 coexpression signal under the specific six-cell and QC models tested. It does **not** establish that GPR18 regulates NLRC5, nor does it validate CB2 dependence. The experiment perturbs C/EBPβ, not GPR18 or CB2.

The sample size is small (n=21); p values use approximate partial-r t reference distributions and are model-sensitive. Library size and detected-gene count are QC proxies, and the PCs may capture genuine biological variation as well as technical variation. The PC models have only 10–11 residual degrees of freedom. The suffix/block interpretation remains unverified. This analysis is a sensitivity analysis within one external dataset, not a new independent experiment.

## Sources

- GEO GSE90046: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE90046
- GEO sample GSM2396050 (official genotype/treatment metadata): https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM2396050
- GSE90046 publication: https://pmc.ncbi.nlm.nih.gov/articles/PMC5356255/
- NCBI Gene Gpr18 110168: https://www.ncbi.nlm.nih.gov/gene/110168
- NCBI Gene Nlrc5 434341: https://www.ncbi.nlm.nih.gov/gene/434341
- NCBI Gene Aars1 234734: https://www.ncbi.nlm.nih.gov/gene/234734

## Reproducibility files

The associated MOLITOR analysis outputs include the full 12-row model table, sample-level QC metrics, and target-expression/residual table. The reproducible Python script reads the original GEO tar archive directly.
