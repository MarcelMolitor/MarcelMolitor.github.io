# MOL-ECS-001 — Count-normalization sensitivity / Normalisierungssensitivität

2026-12-11 · Exploratory reanalysis · Marcel Molitor / MOLITOR Research · AI-assisted (ChatGPT) · Not peer reviewed.

Source: Lingegowda et al., DOI [10.7554/eLife.96523](https://doi.org/10.7554/eLife.96523), [source workbook](https://cdn.elifesciences.org/articles/96523/elife-96523-data1-v1.xlsx), SHA256 1f3be4e9fa15a7f2a311836acb5038b020f06ea56d2e321d0d32b727f20c53b1. Same 19 samples and 21 genes as prior TPM analysis; not independent replication. 19,176 gene rows, 15,253 positive in every sample for median ratio size factors; 28,209 noninteger cells in the published read_count columns, no nonfinite/negative rows. Therefore do not treat these as verified raw integer counts or fit a negative-binomial count model. Use descriptive log2(normalized value +0.5), same four-group Welch-type contrast and BH correction as previous note. Size factors 0.819–1.202. Library-size normalization uses summed published values.

| Metric | TPM prior | Median ratio | Library size |
|---|---:|---:|---:|
| Nominal p<.05 | 1/21 | 6/21 | 1/21 |
| BH q<.05 | 0/21 | 0/21 | 0/21 |
| Direction agreement with TPM | 21 | 21 | 21 |
| CTSD interaction | −0.604 | −0.692 | −0.604 |
| NPC2 interaction | −0.486 | −0.573 | −0.485 |
| GPR18 interaction | −0.542 | −1.069 | −0.986 |
| TNF interaction | −0.667 | −0.803 | −0.714 |
| LAMP1 interaction | −0.307 | −0.395 | −0.306 |

Median-ratio CTSD p=.0298, q=.1332; NPC2 p=.0311, q=.1332. All three methods yield no multiplicity-corrected result. Nominal thresholds are normalization-sensitive. The direction agreement is within the same dataset and cannot establish replication. Inference assumes independent sample units; animal-to-lesion mapping remains unverified. Single day 7, no duration test. 
DE: Das negative Gesamtergebnis hält unter drei Normalisierungen stand. CTSD bleibt negativ in diesem Gewebekontext, im Gegensatz zum früheren explorativen Mikroglia-Kontrast. Kein Nachweis einer statistisch gesicherten Umkehr oder eines universellen Mechanismus.
EN: Context transportability checkpoint complete; full cell-state and exposure-duration hypothesis not validated. No discovery claim.
[Code](mol-ecs-001-endometriosis-count-sensitivity.py) · [JSON](mol-ecs-001-endometriosis-count-sensitivity-results.json).
