# MOL-ECS-001 — ICH Figure 7E: exploratory treatment-by-time contrast

2026-12-11 | AI-assisted secondary figure-reading audit; not peer-reviewed, not a raw-data reanalysis.

## Source and scope
Primary study: [DOI 10.3389/fimmu.2017.00112](https://doi.org/10.3389/fimmu.2017.00112), [PMID 28261199](https://pubmed.ncbi.nlm.nih.gov/28261199/). Publisher PDF page 9, Figure 7E (TNF-alpha transcript). Visual figure inspected directly. Rat intracerebral hemorrhage, four groups (sham, injury + vehicle, injury + JWH133, injury + JWH133 + antagonist), with assays at 6, 12, 24 and 72 h after injury. Treatment began one hour after injury. Tissue is perihematomal, not purified microglia. Methods report n=3 per group for gene assays, while Figure 7 caption states n=6; this unresolved discrepancy prevents using an assumed biological n. No individual observations or exact numeric table obtained. The published analysis reports one-way comparisons, not a treatment-by-time interaction.

## Exploratory calculation
Post-hoc selection of TNF-alpha and 6 vs 24 h because a visibly differing vehicle-adjusted effect is apparent. Manually read the plotted group means to approximately one decimal relative expression unit: vehicle 1.2 and 1.7; JWH133 0.8 and 0.6, respectively. These coarse approximations are not author-supplied data and are recorded explicitly in [input JSON](mol-ecs-001-ich-figure7e-input.json). No digitization precision claimed beyond the stated sensitivity exercise. Define D(t)=mean(JWH133,t)-mean(vehicle,t). Difference in differences D(24)-D(6) describes time-dependent treatment effect on the figure's relative scale, not an inferential test. The ratio-of-ratios is a secondary descriptive scale check.

| Time | Vehicle (approx.) | JWH133 (approx.) | D(t) |
|---|---:|---:|---:|
| 6 h | 1.2 | 0.8 | -0.4 |
| 24 h | 1.7 | 0.6 | -1.1 |

Result: difference in differences about **-0.7** relative units; ratio of ratios 0.5294. If every visually read mean independently varies within ±e, worst-case contrast lies within delta ±4e. This deterministic bound is not a confidence interval and does not account for sampling uncertainty.

| Assumed visual-reading tolerance per mean | Contrast range |
|---:|---:|
| 0.05 | -0.90 to -0.50 |
| 0.10 | -1.10 to -0.30 |
| 0.15 | -1.30 to -0.10 |
| 0.20 | -1.50 to +0.10 |

[Reproduction Python](mol-ecs-001-ich-figure7e.py) and [output JSON](mol-ecs-001-ich-figure7e-output.json). Run from any directory: `python research-notes/mol-ecs-001-ich-figure7e.py`. Three deterministic checks passed locally; output reproduced.

## Scientific decision
This is a new local descriptive calculation, not a new biological discovery. The figure suggests a stronger treatment-associated reduction of TNF mRNA at 24 h than 6 h, and the direction persists under a hypothetical ±0.10 per-mean reading error. It does not establish statistical significance of an interaction. Injury progression and time since agonist administration co-vary; no delayed-start arms separate exposure duration from cellular/injury state. Tissue heterogeneity, pharmacological specificity, and sample size ambiguity remain. The antagonist arm provides contextual evidence but was not quantified here.

MOL-ECS-001 remains partially supported, not confirmed. Close this figure-audit work package only. Next gate: exact animal-level TNF values, randomization/sample-unit metadata and biomarker measurements across treatment-by-time groups; use an interaction model and define the independent cell-state dimension separately. No clinical inference.

## Deutsche Zusammenfassung
Die visuelle Näherungsrechnung für TNF-alpha in Abb. 7E ergibt eine Behandlungsdifferenz von etwa -0,4 bei 6 h und -1,1 bei 24 h. Die Differenz dieser Differenzen beträgt rund -0,7 relative Expressionseinheiten. Bei hypothetischem Ablesefehler ±0,10 je Mittelwert bleibt das Vorzeichen im Bereich -1,1 bis -0,3 negativ. Das ist weder ein Konfidenzintervall noch ein Interaktionstest. Krankheitsverlauf und Behandlungsdauer sind gekoppelt; die Rohdaten fehlen und die Stichprobenangaben widersprechen sich. Der Arbeitsschritt ist abgeschlossen, die Gesamthypothese bleibt teilweise gestützt und offen.
