# MOL-ECS-001-VALID-07 — Primary immune-cell pathway timing and model limitations
2026-12-01 · AI-assisted targeted literature comparison, not systematic or peer reviewed.

Sources reopened via indexed full text or abstracts on 2026-12-01. No raw-data extraction or empirical fit.

| Source | System / endpoint | Reported timing |
|---|---|---|
| [CB2 signals via G-alpha-s in human primary leukocytes](https://doi.org/10.1021/acsptsci.9b00049), Fig. 2A | Human PBMC, HU308, forskolin-normalized net cAMP | Inhibition delayed at least 10 min; at 30 min cAMP 60.3 ± 2.8% of forskolin-stimulated level; returns to that level by 60 min. |
| Same study Fig. 3A | Human PBMC, HU308, pERK | Transient peak around 3 min; significant differences from time-matched vehicle at 2–4 min. Three independent donors, technical triplicates. |
| [ERK phosphorylation as CB2 biomarker](https://pmc.ncbi.nlm.nih.gov/articles/PMC6226583/), Fig. 2e/f | Human/mouse peripheral blood B cells, CP55,940 | Peak 5–10 min, response declines after approximately 30 min. Representative plots, not pooled raw data. |
| [Nogueras-Ortiz et al. 2017](https://pubmed.ncbi.nlm.nih.gov/28954865/) | Recombinant human CB2, ERK, internalization perturbation | Internalization-dependent ERK response in tested system. PMC follow-up blocked; no new numerical extraction. |
| [FRET cAMP dynamics](https://www.mdpi.com/1422-0067/21/21/7880) | Recombinant CB2 HEK293, single-cell biosensor | Heterogeneous responder, constitutive activity and nonresponder phenotypes; candidate traces, not native immune-cell data. |

## Model challenge
MODEL-27 uses arbitrary pathway decay and constant effective gains. At t=0 its initial derivative is p+1.5q, positive for both illustrative pathways; it has no explicit opposing Gs/Gi cAMP branches or adaptive signal shutoff. Evaluate MODEL-27 at observed peak times only as an illustrative shape check, not a quantitative fit. The observed early transient pERK and delayed net cAMP inhibition followed by recovery motivate pathway-specific activation/adaptation states and a signed cAMP observation model. The PBMC study reports opposing Gi and Gs contributions and G-beta-gamma involvement in pERK; this cannot be reduced to a universal endosomal-only mechanism. Differences across ligand, cell type and assay prohibit pooling curves into a single parameter fit without explicit model and calibration.

## Next data and design gates
Prioritize Fig. 2A and Fig. 3A of DOI 10.1021/acsptsci.9b00049; obtain numerical time series, normalization, donor-level pairing and errors. Candidate early sampling 0,2,3,4,5,10,20,30,35,60 min motivated by reported windows, not optimized or prescribed laboratory protocol. Keep long trafficking measurements separate. Compare adaptive vs sustained-drive models and signed opposing cAMP branches; require held-out biological units. No quantitative pathway fit or biological validation.

Deutsch: Primärdaten zeigen schnelle, vorübergehende ERK-Aktivierung und verzögerte, reversible Netto-cAMP-Hemmung. Die bisherigen hypothetischen Signalmodelle müssen hinsichtlich ihrer Dynamik erweitert werden.
