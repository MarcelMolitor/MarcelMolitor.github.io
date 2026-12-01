# MOL-ECS-001-VALID-03 — Published figure extraction pilot
2026-12-01 · AI-assisted visual extraction; not raw data, not peer reviewed.

Source: [2025 primary study](https://link.springer.com/article/10.1007/s00018-025-05961-w), published 22 November 2025, PMID 41275039, Fig. 2 A/B. Figure image inspected directly at [publisher](https://media.springernature.com/lw685/springer-static/image/art:10.1007%2Fs00018-025-05961-w/MediaObjects/18_2025_5961_Fig2_HTML.png). [CSV](cb2-valid03-fig2-approx.csv) records approximate visual marker readings (rounded to whole percentage points, not calibrated digitization). Baseline 100 assigned by normalization. Six times 0, .5, 1, 2, 4, 6 h; vehicle and agonist for both assays. Figure caption reports mean ± SEM, three independent experiments. No SEM or replicate values extracted; no statistical inference from these approximations. The text's approximate anchors differ slightly from visual readings.

## Critical normalization correction
Panel A is percent basal; panel B is percent vehicle (vehicle curve fixed at 100). Thus MODEL-23 prediction for panel B must be 100 * S_agonist(t)/S_vehicle(t), not 100*S_agonist(t)/S(0). Do not treat panel B vehicle as independent absolute surface abundance or subtract raw A from B as an absolute compartment count. Panel C is a derived contrast; do not treat it as independent data. Need original normalization details and replicate covariance. Earlier VALID-02/MODEL-23 comparisons were qualitative and do not establish matched observation scales.

## Next analysis
Fit only identifiable effective parameters to approximate A and B using the correct observation map; report unweighted sensitivity to visual extraction rather than inferential confidence intervals. Check against independent total-receptor or synthesis-inhibition data. The paper also discusses newly synthesized receptors and secretory pathway inhibition, so conserved-pool MODEL-23 is only a competing reduced explanation. No raw-data file obtained, no quantitative fit performed in this report.

Deutsch: Sechs Zeitpunkte aus Abbildung 2 visuell angenähert; keine Rohdaten. Unterschiedliche Bezugsgrößen der Messmethoden ausdrücklich dokumentiert.
