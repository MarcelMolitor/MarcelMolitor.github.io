# MOL-ECS-001 — Arrestin-dependent timing / Arrestinabhängige Zeitverläufe

2026-12-11 · Exploratory methods note, not peer reviewed · Marcel Molitor / MOLITOR Research · AI-assisted (ChatGPT).

Source: Nogueras-Ortiz et al. (2017), [DOI 10.1091/mbc.E17-03-0198](https://doi.org/10.1091/mbc.E17-03-0198), PMID 28954865, figures 2–4. Human CB2 expressed in HEK293 cells. The study reports an early reduction of pERK after beta-arrestin-1 knockdown, but no detected reduction at 15 min. Beta-arrestin-2 knockdown and PTX did not significantly alter the reported time course. This is a mechanistic perturbation, not an immune-cell activation state; absence of significance is not equivalence.

## Secondary sensitivity calculation / Sekundäre Sensitivitätsrechnung

Figure 2D approximate graphical-summary values, not independently digitized (direct PDF screenshot blocked): control and knockdown at 5 min ~1.5 and ~1.0; at 15 min both ~1.5–1.6 (midpoint 1.55). The nominal difference-of-differences (control5 minus KD5) minus (control15 minus KD15) is 0.5 normalized pERK/ERK units.

| Assumed independent bounded reading error per value | Worst-case contrast range |
|---:|---:|
| ±0.05 | 0.30 to 0.70 |
| ±0.10 | 0.10 to 0.90 |
| ±0.125 | 0 to 1.0 |
| ±0.15 | −0.10 to 1.10 |
| ±0.20 | −0.30 to 1.30 |

All 16 extreme combinations were enumerated per tolerance. These are deterministic sensitivity bounds, not confidence intervals. The break-even reading error is 0.125 normalized units; no validated measurement error or inferential p-value is available. The study reports n=6 for the knockdown assay; no individual data or covariance was retrieved. A significant early comparison and a nonsignificant later comparison do not establish a significant interaction.

## Mechanistic countercheck / Mechanistischer Gegencheck

Lin et al. (2018), [PMID 29192123](https://pubmed.ncbi.nlm.nih.gov/29192123/), figure 3, report early PTX-sensitive signaling with CP55940 and delayed PTX-sensitive signaling with LY2828360. The 2-AG result from Nogueras-Ortiz cannot be generalized to all CB2 ligands. Differences in assay, receptor species and model restrict causal comparisons; PTX insensitivity alone cannot establish beta-arrestin dependence.

DE: Die Daten motivieren einen zeitabhängigen Wechsel der Signalweg-Beteiligung. ARRB1 und ARRB2 müssen getrennt betrachtet werden. Eine kausale Dreifachinteraktion zwischen CB2, physiologischem Zellzustand und Expositionsdauer wurde nicht nachgewiesen. EN: Time-dependent pathway involvement is plausible, but the full biological hypothesis remains partially supported, not confirmed. No novelty claim.

Code: [Python](mol-ecs-001-arrestin-time-audit.py); [results](mol-ecs-001-arrestin-time-audit-results.json).
