# MOL-ECS-001-VALID-01 — Experimental evidence and model limitations
2026-12-01 · AI-assisted targeted evidence comparison, not systematic review or quantitative validation.

Compare [PREDICT-01](MOL-ECS-001-PREDICT-01.md) and [MODEL-01](MOL-ECS-001-MODEL-01.md) with primary experimental literature retrieved on 2026-12-01. PubMed abstracts and indexed article excerpts screened; PMC full-text access blocked during follow-up. No raw measurements extracted.

| Primary source | Experimental observation | Implication for model |
|---|---|---|
| Grimsey et al. 2011, [PMID 21640764](https://pubmed.ncbi.nlm.nih.gov/21640764/), DOI 10.1016/j.bbamcr.2011.05.010 | Recombinant CB2 in HEK293 cells: endocytosis and recycling; Rab5 and Rab11 perturbations affect distinct trafficking steps. Recovery observed after competitive displacement by inverse agonist. | Qualitative support for separate trafficking rates, not numerical rates or passive washout. Constitutive internalization contradicts a literal zero-basal-internalization interpretation. |
| Chen et al. 2014, [PMID 25023974](https://pubmed.ncbi.nlm.nih.gov/25023974/), DOI 10.2174/1874467207666140714115824 | Tagged human CB2: time/concentration-dependent internalization and return to surface after agonist removal; clathrin and beta-arrestin-2 involvement. | Qualitative recovery support; no validation of a single exponential or predicted 24 h values. |
| Nogueras-Ortiz et al. 2017, [PMID 28954865](https://pubmed.ncbi.nlm.nih.gov/28954865/), [PMC5683765](https://pmc.ncbi.nlm.nih.gov/articles/PMC5683765/) | Recombinant human CB2: internalization required for agonist-induced ERK1/2 phosphorylation in tested system; endosomal arrestin-associated signaling. | Surface-only activity A=uR is inadequate as a universal CB2 signaling description. This does not invalidate every possible endpoint-specific Y. |
| 2025, [PMID 41275039](https://pubmed.ncbi.nlm.nih.gov/41275039/), DOI 10.1007/s00018-025-05961-w | Experimental work on anterograde trafficking and ligand-dependent maturation/surface expression of a mutant receptor. | Fixed receptor pool may miss biosynthesis and trafficking; mutant findings cannot establish native immune-cell kinetics. |

## Model revision proposed, not validated
Distinguish surface and intracellular signaling. Candidate A=u_s R + alpha*u_e*(1-R) under conserved normalized receptor pool; alpha is an endpoint-specific relative gain, u_s and u_e are distinct hypothetical engagement variables. Original surface-only model recovered at alpha=0. This is not a fitted model; endosomal receptor availability need not equal 1-R in real cells. Add basal trafficking or synthesis only where measurement supports it. Need simultaneous compartment-resolved receptor and pathway data, verified engagement and independent biological units.

## Evidence status
Qualitative support for trafficking and recovery; evidence against universal surface-only signaling. No quantitative fit, no empirical parameter estimates, no confirmation of the central state-by-duration interaction. The retrieved studies largely use engineered cells; generalization to native immune cells is unresolved. Next obtain numerical time-series data with assay metadata, compare surface-only and compartment models, and retain negative results. No human clinical inference.

Deutsch: Experimentelle Literatur stützt Internalisierung und Recycling qualitativ. Intrazelluläre CB2-Signalgebung begrenzt das bisherige Modell. Keine quantitative oder biologische Gesamtvalidierung.
