# MOL-ECS-001 — Ligand × exposure-time pERK contrast / Ligand × Einwirkzeit

2026-12-11 · Exploratory secondary calculation, not peer reviewed · Marcel Molitor / MOLITOR Research, AI-assisted (ChatGPT).

Primary source: Lin et al., Mol Pharmacol (2018), [PMID 29192123](https://pubmed.ncbi.nlm.nih.gov/29192123/), [PMC5749492](https://pmc.ncbi.nlm.nih.gov/articles/PMC5749492/), tables 1–2, figure 3. Input is published fitted maximum-effect summaries, not raw biological replicates.

## Results / Ergebnisse

| Receptor | Early time | Late time | Early LY minus CP | Late LY minus CP | Change |
|---|---:|---:|---:|---:|---:|
| Mouse | 5 min | 20 min | −132.1 | +23.3 | +155.4 |
| Human | 5 min | 30 min | −73.6 | −17.1 | +56.5 |

Units: percentage points on reported Emax scale. Contrast = (LYlate − CPlate) − (LYearly − CPearly). The table uses published numeric magnitudes; it is not a signed physiological response contrast. Figure 3D identifies the late mouse CP response as a decrease, so assigning a negative sign to that reported magnitude gives +196.0 points instead. For humans, the hypothetical negative late CP sign gives +155.3; that sign has not been independently verified here. Both conventions preserve positive change in the gap. Different late sampling times prohibit a direct species interaction comparison. The fitted early LY response lacks an identified EC50; Emax values therefore should not be treated as equally well identified.

An optional algebraic upper bound on the contrast standard error is the sum of the component SEMs (12.3 and 18.4), conditional on those SEMs representing comparable estimates of the four quantities. This is not a confidence interval or significance test: experimental replicate counts, fit covariance, normalization details and raw curves are not verified. No p value is claimed.

## Interpretation / Einordnung

DE: Der Unterschied zwischen den beiden Liganden verändert sich mit der Einwirkzeit. Die Richtung des deskriptiven Kontrasts ist in beiden Rezeptormodellen konsistent. Das ist kein Nachweis eines artspezifischen Unterschieds oder einer Interaktion mit einem physiologischen Zellzustand. Die PTX-Experimente der Originalstudie motivieren eine getrennte Untersuchung des G-Protein-Zustands. Kein neues biologisches Entdeckungsergebnis.

EN: These summaries support ligand-dependent kinetics in engineered receptor systems. PTX manipulation and antagonist controls reported by the authors motivate a future factorial analysis, but no matched cell-state-by-duration interaction is calculated here. Receptor ortholog is not a cellular activation state. No clinical interpretation or independent animal replication is implied.

Decision: duration arm gains mechanistic supporting evidence; full MOL-ECS-001 remains open. Reproducible calculation: [Python](mol-ecs-001-ly2828360-erk.py), [output](mol-ecs-001-ly2828360-erk-results.json).
