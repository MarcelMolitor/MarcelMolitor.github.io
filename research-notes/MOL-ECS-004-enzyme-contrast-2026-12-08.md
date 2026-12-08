# MOL-ECS-004 — paired enzyme transcript contrast: scope audit

2026-12-08 · Exploratory secondary arithmetic analysis, not peer-reviewed.

Original register hypothesis: endocannabinoid and eicosanoid flux jointly predicts inflammatory outcomes. This audit does not test flux or inflammation prediction directly. Source: [archived marginal decomposition](../ecs-hypothesen/ecs-enzyme-marginal-decomposition.json), pinned at 181c6e40f9e80cbc084bf88d8abb46812e3d51eb.

We compare the change in unstratified joint detection enrichment of NAPEPLD–FAAH against DAGLB–MGLL across GSE137444 and GSE204702. Natural logarithms express the archived multiplicative identity as an additive one. The relative enrichment-change ratio is (follow-up/discovery enrichment for NAPEPLD–FAAH)/(follow-up/discovery enrichment for DAGLB–MGLL). This is a descriptive contrast, not a control-adjusted effect or inferential difference-in-differences.

| Depth | NAPEPLD–FAAH log joint ratio | log marginal ratio | log enrichment ratio | DAGLB–MGLL log joint ratio | log marginal ratio | log enrichment ratio | Relative enrichment-change ratio |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1000 | -2.7051 | -2.0082 | -0.6969 | -2.4699 | -2.5174 | 0.0475 | 0.4750 |
| 2000 | -2.4712 | -1.7590 | -0.7122 | -2.2536 | -2.2393 | -0.0143 | 0.4976 |

Both enzyme pairs have strongly reduced joint detection across datasets; the additional unstratified enrichment decrease is more apparent for NAPEPLD–FAAH. The relative enrichment-change ratio is approximately one half at both nested thresholds. These thresholds share barcodes and cannot be treated as independent replication. Different populations, assay chemistry, marginal extraction and lack of donor-level reconciliation prevent biological attribution. DAGLB–MGLL is a comparison pair, not a validated negative control. No gene-expression or lipid-flux causal claim is supported.

## Next step for the original hypothesis

Obtain time-aligned lipidomics and a separate inflammatory endpoint, with sample-level metadata and biological replicate identifiers. Compare baseline, endocannabinoid-only, eicosanoid-only and combined models in grouped validation; assess incremental held-out performance and uncertainty. Concentration alone is not flux; flux inference requires turnover measurements or an explicitly identified kinetic model. The existing [TREM2 evidence note](MOL-ECS-004-TREM2-PLCG2-2AG-LIPID-SIGNALING.md) is a literature lead, not a new verification or source of raw data in this round. No predictive model was fitted.
