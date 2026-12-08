# ECS enzyme transcript detection: descriptive marginal decomposition

MOLITOR Research | 2026-12-08 | Exploratory addendum; AI-assisted; not peer-reviewed.

Question: how much of the cross-dataset difference in raw joint detection can be represented algebraically by the product of marginal detection rates versus the remaining unstratified enrichment ratio?

For each archived threshold and pair, let J = joint detection fraction and M = product of the two marginal detection fractions. Define R = J/M. Then J_followup/J_discovery = (M_followup/M_discovery) × (R_followup/R_discovery). This is an identity, not a causal decomposition. No depth or donor stratification is retained in this supplementary calculation. The original stratified analysis remains primary.

| Pair | Depth | Joint rate ratio | Marginal product ratio | Enrichment ratio |
|---|---:|---:|---:|---:|
| NAPEPLD-FAAH | 1000 | 0.0669 | 0.1342 | 0.4981 |
| DAGLB-MGLL | 1000 | 0.0846 | 0.0807 | 1.0487 |
| NAPEPLD-FAAH | 2000 | 0.0845 | 0.1722 | 0.4905 |
| DAGLB-MGLL | 2000 | 0.1050 | 0.1065 | 0.9858 |

NAPEPLD–FAAH: the follow-up joint rate is approximately 6.7–8.4% of discovery; the marginal product ratio is 0.134–0.172 and the residual unstratified enrichment ratio is 0.491–0.498. DAGLB–MGLL: the marginal product ratio is close to the joint-rate ratio and the unstratified enrichment ratio is near one. Thresholds are nested and not independent replication. These descriptive differences do not establish altered regulation, biological coupling or technical causation. Different populations, capture chemistry, count provenance, sparse detection and unresolved cohort overlap remain limitations. The source audit used separately extracted marginals, with no cell-level reconciliation.

Source: [archived marginal audit](ecs-enzyme-codetection-marginal-audit.json) at commit dbc7a294d29751d2ca7b279c97bfd9e336bc18cf. Original datasets GSE137444 and GSE204702. [Primary report](ecs-enzyme-codetection-cross-dataset-report.md). [Machine-readable results](ecs-enzyme-marginal-decomposition.json). Reproduce with `python ecs-hypothesen/ecs-enzyme-marginal-decomposition.py` from repository root. No DOI assigned; human author and rights review pending.
