# MOL-ECS-002 — Sequencing-depth leverage and exact overlap references (GSE252964)

2026-12-11 · Marcel Molitor / MOLITOR Research · AI-assisted exploratory arithmetic audit · Not peer reviewed.

## Question and provenance

Does the apparent deficit of Cnr2/Gpr55 RNA co-detection depend on the highest sequencing-depth quartile? This is an extension of the [archived GSE252964 co-detection report](mol-ecs-002-gse252964-codetection-2026-12-11.md), not a new sequencing analysis. Input: [archived margins](mol-ecs-002-gse252964-codetection-results.json); recorded source archive SHA256: `473130e21e20d1733de3e37dea43df38b7a4d14ece552ac462c962e15f4b105d`. The primary experiment used one sequenced pooled microglial library per genotype at day 14 after transplantation (five brains per pool), [GSE252964](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE252964), [DOI 10.1172/JCI175205](https://doi.org/10.1172/JCI175205). The unresolved Cnr2 feature QC flag in the KO-labelled pool remains; do not interpret its Cnr2 RNA as functional CB2.

## Method

Within a bin with n barcodes, a Cnr2-positive and b Gpr55-positive labels, the overlap reference follows the hypergeometric distribution conditional on fixed observed margins. Exact rational probability mass functions were convolved across the four depth bins, assuming independent within-bin reference randomizations, not independent biological samples. The calculation checks normalization, equality of aggregate bin margins to QC200 and exact agreement with the previously reported expectations and P(zero). Leave-one-bin-out sensitivity is descriptive and post hoc. Neither bin removal nor threshold adjustment is independent validation.

| Pool / selection | Barcodes | Observed overlap | Expected overlap | P(X≤observed), reference |
|---|---:|---:|---:|---:|
| WT QC200, unstratified | 3137 | 0 | 1.821 | 0.11395 |
| WT, four depth bins | 3137 | 0 | 2.355 | 0.04546 |
| WT, omit highest bin | 2352 | 0 | 0.857 | 0.36365 |
| KO QC200, unstratified | 2716 | 1 | 2.948 | 0.14291 |
| KO, four depth bins | 2716 | 1 | 3.710 | 0.04202 |
| KO, omit highest bin | 2037 | 1 | 0.721 | 0.86303 |

The highest-depth bin accounts for 63.6% (WT) and 80.6% (KO) of the respective stratified expected overlaps. It has no observed overlap in either pool. The sole KO co-detection occurs in the lowest depth bin and was absent at ≥2 UMI and in the core5 marker subset in the earlier analysis. In particular, P(X=0)=0.00439 for stratified KO is not the probability of observing at most the observed one co-detection; the correct conditional reference here is 0.04202. Full leave-one-bin-out distributions and all threshold sensitivities are retained in the JSON.

## Interpretation / Einordnung

The low stratified reference probabilities are strongly dependent on the highest depth bin. Omitting it does not establish a biological effect: it is a post hoc sensitivity check. These are conditional arithmetic references, not biological p-values. No between-genotype test is estimable from one library per pool; RNA detection cannot establish protein expression, same-cell receptor localization, interaction or signaling. No generalized absence or causal claims follow.

DE: Der scheinbare Doppeldetektionsmangel ist stark von der höchsten Sequenzierungstiefengruppe abhängig. Das ist eine neue Robustheitsbeobachtung zur vorhandenen Auswertung, kein neuer biologischer Nachweis. MOL-ECS-002 bleibt offen. Als nächstes ist die Herkunft und Spezifität der Cnr2-Reads im KO-Pool zu prüfen; priorisiert werden unabhängige, zellspezifische Proteindaten und faktorielle Rezeptormodulation.

## Reproduce

`python research-notes/mol-ecs-002-gse252964-depth-leverage.py`

[Code](mol-ecs-002-gse252964-depth-leverage.py) · [Results and exact-reference distributions](mol-ecs-002-gse252964-depth-leverage-results.json).
