# MOL-GPR18-002 — IFN proxy gene-ablation robustness audit

2026-12-08. Secondary arithmetic summary of archived results, not a new fit. Original hypothesis: GPR18-associated microglial variation may reflect a broader interferon/innate-immune state; a coordinated lysosomal programme is not supported by the current screen.

Source: [IFN6 gene ablation table](gse173337-network-audit-2026-12-06/MOLITOR_GPR18_IFN6_gene_ablation.csv), pinned at db6fcc4903875c86dfc02b84a5e118f54e710ee8. For each representation and adjustment, summarize six single-gene omissions relative to the complete IFN6 proxy. These are GPR18–NLRC5 partial correlations, not GPR18–IFN module correlations.

| Matrix | Adjustment | Complete proxy r | Minimum omitted-gene r | Maximum | Largest absolute deviation |
|---|---|---:|---:|---:|---:|
| corrected | proxy_only | 0.81450 | 0.80198 | 0.82179 | 0.01252 |
| corrected | +GPR65 | 0.73982 | 0.72125 | 0.75436 | 0.01857 |
| lognorm | proxy_only | 0.83914 | 0.82226 | 0.84882 | 0.01688 |
| lognorm | +GPR65 | 0.77271 | 0.75799 | 0.77881 | 0.01472 |

No single omitted proxy gene abolishes the association in these archived specifications. This does not exclude broader IFN-related confounding, demonstrate causal independence or establish a lysosomal programme. The 28 rows reuse one 27-sample experiment; no independent replication, new p-values or raw data fitting. See [prior network screen](gpr18-global-network-prioritization.md) and [genome-wide audit](gse173337-network-audit-2026-12-06/gpr18-genomewide-coexpression.md). The former describes BH separately by representation whereas the latter describes BH over 31,872 tests; reconcile provenance before quantitative reuse of genome-wide q-values. No such q-values are recalculated here.

Next: independently prespecify IFN and lysosome modules, excluding anchor and target genes, compare biological-unit associations in external cohorts. GSE319753 source-paper DEG panel reports increased Gbp2, Gbp3, Stat2, Ifi47 and decreased Ctsd, Atp6v1c1, Cd68 after Gpr18 loss in resolution macrophages; selected reported genes are not a complete gene-set test. No sample-level data obtained. Hypothesis unvalidated.
