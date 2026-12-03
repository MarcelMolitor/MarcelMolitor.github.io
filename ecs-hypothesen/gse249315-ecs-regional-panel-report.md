# Regional 2-AG-associated transcript panel in primary human microglia
2026-12-03 · MOLITOR Research · post hoc exploratory secondary analysis.

Source [GSE249315](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE249315), [Snijders et al. 2025](https://doi.org/10.1016/j.bbi.2025.106095). Reuse 62 common matched LPS/IFNy/control region sets, 38 donor-title keys, from [MGLL joint analysis](gse249315-mgll-joint-report.md). Extend to DAGLA, DAGLB, ABHD6, ABHD12 using unique stable Ensembl IDs crosschecked against GSE255658 annotation. Sum supplied count rows for CPM; per donor average matched log2(CPM+0.5) differences over regions, then median across donor-title keys. Regional summaries report only n>=5. Enzymes participate in 2-AG-associated metabolism but are not exclusive to this lipid.

| Gene | LPS vs control | IFN vs control | LPS vs IFN | Positive LPS vs IFN /38 |
|---|---:|---:|---:|---:|
| MGLL | +0.200 | -0.182 | +0.338 | 31 |
| DAGLA | -0.246 | -0.149 | +0.131 | 24 |
| DAGLB | -0.734 | -0.211 | -0.417 | 10 |
| ABHD6 | -1.304 | -0.525 | -0.562 | 11 |
| ABHD12 | -0.357 | -0.096 | -0.239 | 11 |

Direct LPS vs IFN median by region:

| Gene | CC | GFM | GTS | SVZ | THA |
|---|---:|---:|---:|---:|---:|
| MGLL | +0.024 | +0.239 | +0.288 | +0.573 | +0.365 |
| DAGLA | +0.068 | +0.064 | +0.266 | +0.250 | +0.128 |
| DAGLB | -0.195 | -0.391 | -0.253 | -0.583 | -0.805 |
| ABHD6 | -0.536 | -0.428 | +0.114 | -0.770 | -1.140 |
| ABHD12 | -0.295 | -0.238 | -0.150 | -0.194 | -0.098 |

MGLL differs directionally from DAGLB and ABHD12 in each of the five reported regional medians. This is a candidate for further stimulus-dependent transcriptional remodeling studies, not a test of co-regulation, regional interaction, enzyme activity, net 2-AG or lipid flux. Group medians cannot establish same-cell or same-donor joint patterns; region samples overlap in donor title keys. Metadata mapping incomplete, post hoc panel, same study, no statistical inference or novelty claim.

[Code](gse249315_ecs_regional_panel.py) · [Results](gse249315-ecs-regional-panel-results.json). Same count and metadata inputs as joint MGLL report. Run `python3 gse249315_ecs_regional_panel.py /path/to/files`. Own report and derived aggregates CC BY 4.0; third-party data and code not relicensed.
