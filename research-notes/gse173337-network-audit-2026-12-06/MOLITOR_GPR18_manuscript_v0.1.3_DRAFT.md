# GPR18-associated transcriptional patterns in public microglia RNA-seq datasets identify NLRC5 as a candidate for further study

Marcel Molitor — MOLITOR Research — 6 December 2026

DRAFT v0.1.3 — not peer reviewed; not yet approved for deposit. Proposed manuscript license: CC BY 4.0.

## Abstract

We explored GPR18-associated transcriptional variation in public mouse and human microglia RNA-seq datasets. In the discovery dataset GSE173337 (27 samples), NLRC5 and Aars were the only two of 15,936 annotated targets meeting BH q<0.05 in both preprocessing representations. In the independent mouse dataset GSE90046 (21 samples), the planned six-cell genotype-by-treatment model showed positive GPR18–Nlrc5 correlation (r=0.522) but did not pass the two-target BH threshold (q=0.076). After adjustment for raw library size and detected-gene count, the association increased (r=0.753; q=0.00372 within the two-target model; q=0.0144 across 12 model-target tests). It remained positive after one or two expression PCs were added. Aars1 was not robust. In the human dataset GSE249315 (398 samples), the initial GPR18–NLRC5 association (r=0.345) was sensitive to additional QC/global-expression adjustment. Human inference also remains provisional because 69 parsed donor prefixes have not been reconciled with 67 reported donors. These secondary analyses identify NLRC5 as a candidate for further study, not an established GPR18 target or evidence of CB2-dependent regulation.

## External mouse QC sensitivity

The uploaded GSE90046_RAW.tar archive contained 21 per-sample count tables with numeric NCBI Gene IDs. Gpr18 (110168), Nlrc5 (434341), and Aars1 (234734) mappings were checked against NCBI Gene. Nineteen blank-ID/blank-count rows were removed; 16,205 valid numeric gene IDs remained. Counts were converted to log2(CPM+1). GEO metadata define six genotype-by-treatment cells: LysMCre-C/EBPβfl/fl versus C/EBPβfl/fl, each under vehicle, LPS, or LPS+IFNγ. QC sensitivity models additionally included standardized log10 raw library total and detected-gene count. PCA sensitivity used the top 2,000 residual-variance genes after six-cell and QC adjustment, excluding Gpr18, Nlrc5, and Aars1; one or two PCs were added. Approximate partial-correlation t tests were used. BH was applied within each two-target model and across all 12 model-target tests as a sensitivity analysis.

| Model | df | GPR18–NLRC5 r | p | pairwise BH q | across-12 BH q | GPR18–AARS1 r | p |
|---|---:|---:|---:|---:|---:|---:|---:|
| Six genotype-treatment cells | 14 | 0.522 | 0.0382 | 0.0764 | 0.0764 | -0.335 | 0.2045 |
| + library size + detected genes | 12 | 0.753 | 0.00186 | 0.00372 | 0.0144 | -0.419 | 0.1357 |
| + QC + PC1 | 11 | 0.759 | 0.00263 | 0.00526 | 0.0144 | -0.085 | 0.7837 |
| + QC + PC1 + PC2 | 10 | 0.764 | 0.00383 | 0.00765 | 0.0144 | -0.133 | 0.6806 |

The planned six-cell model alone did not pass its two-target BH threshold. The positive NLRC5 association strengthened after these particular QC adjustments and remained significant under the 12-test BH sensitivity. AARS1 was not supported. The suffix-block models are exploratory because GEO does not verify repeated suffixes as paired biological units.

## Human analysis and limitations

The initial human GPR18–NLRC5 association was sensitive to additional QC/global-expression adjustment and should not be described as robust cross-species validation. Human sample metadata remain provisional because 69 parsed donor prefixes have not been reconciled with 67 reported donors. The selected LPS-versus-IFNγ contrast was sensitive to IFN-proxy adjustment.

NLRC5 is a candidate for further study, not an established GPR18 target. Correlation does not establish direct regulation, receptor causality, or CB2 dependence. GSE90046 perturbs C/EBPβ, not GPR18 or CB2. Its sample size is small (n=21); raw library size and detected-gene count are QC proxies; PCs may capture biological as well as technical variation; and PC models have only 10–11 residual degrees of freedom. The studies differ in preprocessing, perturbations, sample composition and adjustment; no pooled meta-analytic effect is estimated. Independent functional validation remains necessary.

## Data and code availability

Original data: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE173337 ; https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE90046 ; https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE249315 . The GSE90046 quality audit and reproducible script are available in the same research-notes directory. Original matrices are not redistributed. Code licensing is not yet finalized. No Zenodo DOI has been minted for this draft.
