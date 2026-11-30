# MOL-ECS-002 — matched-region replication plan
2026-11-30. Candidate selection before inspecting additional target counts. Source: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE204702 ; study https://pmc.ncbi.nlm.nih.gov/articles/PMC12094270/ .
| GEO | sequencing ID | published donor label | region |
|---|---|---|---|
| GSM6186049 | PM039 | ALS1 | SC |
| GSM6186053 | PM043 | ALS2 | SC |
| GSM6186057 | PM048 | ALS3 | SC |
| GSM6186059 | PM052 | ALS5 | SC |
Selection rationale: match pilot disease label and tissue region, avoid multiple regions from same donor. Not a healthy control comparison. Before expression extraction verify actual supplementary filenames, unique sample-to-donor mapping in Table S1, nonhashed status, raw matrix feature IDs, author-compatible QC, unique annotation IDs and positional compatibility. If any gate fails, report exclusion rather than silently substitute. Positional mapping remains provisional without independent identity verification. Report separate per-sample counts for >=1 and >=2 UMI, marker controls and depth; no pooled cell-level significance or receptor interaction inference. No new expression results yet.
