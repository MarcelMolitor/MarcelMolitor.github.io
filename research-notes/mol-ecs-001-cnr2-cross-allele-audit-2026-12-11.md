# MOL-ECS-001 — cross-allele Cnr2 feature audit / Allelübergreifende Cnr2-Prüfung

2026-12-11 · Exploratory descriptive QC audit · Marcel Molitor / MOLITOR Research · AI-assisted · Not peer reviewed.

Independent source [GSE173337](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE173337), [10.1002/glia.24089](https://doi.org/10.1002/glia.24089). Actual downloads: [normalized counts](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE173nnn/GSE173337/suppl/GSE173337_norm_count.txt.gz) SHA256 d179ce5e1b4924acca9a795c3c24ed14b6b863939d0ffdb16f6f6bf84e80e77e; [SOFT metadata](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE173nnn/GSE173337/soft/GSE173337_family.soft.gz) SHA256 1ce19ab648965591127394465702ec15dbe402b28623be8c71054f09ef35aa56. Match sample titles by numeric ID to count columns, group by metadata genotype and agent. Unique feature ENSMUSG00000062585.11. 

| Stimulus | WT n | KO n | WT mean normalized count | KO mean | KO/WT |
|---|---:|---:|---:|---:|---:|
| None | 6 | 3 | 207.925 | 394.120 | 1.90 |
| LPS/IFNg | 3 | 3 | 20.325 | 226.649 | 11.15 |
| CpG | 3 | 3 | 6.297 | 302.489 | 48.04 |
| Poly I:C | 3 | 3 | 11.017 | 369.626 | 33.55 |

Restrict unstimulated WT to 3012–3014: mean 213.659; ratio 1.845. Stimulated WT mean strongly lower and CpG includes one zero; ratios should not be treated as direct functional effect sizes. No p-values. Sample strain is confounded with genotype, one transcriptomic sampling time. 

Allele distinction: metadata GSE173337 B6.Cg-Cnr2tm1Zim, [MGI:2181023](https://www.informatics.jax.org/allele/MGI%3A2181023) describes deletion of 341 nucleotides at the 3′ end of the exon and neomycin cassette substitution. GSE252964 describes exon-3 deletion including UTR/reporter, distinct allele, pooled 3′ single-cell system, KO/WT CPM ratio 1.42. Normalized counts and CPM not pooled or compared quantitatively across studies. Retained sequence is plausible for tm1Zim, but exon mapping not performed. Gene-level abundance cannot determine intact protein or functional receptor for either allele.

DE: Gen-Level-Cnr2-Signal im als KO bezeichneten Material ist in zwei unabhängigen Studien nachweisbar, jedoch mit unterschiedlichen Allelen und Messdesigns. Dies ist kein Nachweis derselben Ursache, kein Fehlernachweis für die Studien und keine unabhängige Validierung der Hypothese. EN: This finding is a cross-study QC observation. Do not assume functional receptor, mislabeling or a unified mechanism. Exon/allele-level verification remains open; no duration interaction.
[Python](mol-ecs-001-cnr2-cross-allele.py) · [JSON](mol-ecs-001-cnr2-cross-allele-results.json).
