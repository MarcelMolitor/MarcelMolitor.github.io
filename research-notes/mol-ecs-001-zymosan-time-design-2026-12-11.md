# MOL-ECS-001 — Zymosan: genotype × inflammatory time / Genotyp × Entzündungszeit

**2026-12-11 · Exploratory methods audit / explorative Methodenprüfung · Not peer reviewed · AI-assisted (ChatGPT), Marcel Molitor / MOLITOR Research.**

## Source and scope / Quelle und Umfang

Kapellos et al. (2019), FASEB J 33:6154–6167, [DOI 10.1096/fj.201802524R](https://doi.org/10.1096/fj.201802524R), [PMID 30799631](https://pubmed.ncbi.nlm.nih.gov/30799631/). Primary article, figures 1–2 and accompanying text. This is a literature-design audit, not an extraction of individual animal data or a claim of novelty.

| Endpoint (figure) | Sampling | Reported KO versus WT pattern |
| --- | --- | --- |
| Neutrophil and CD45+ pouch counts (1A–B) | Time course | Higher at 6 and 16 h |
| Ly-6C high monocytes (1D) | Time course | Higher at 16 h |
| Ly-6C low monocytes (1C) | Time course | Higher at 48 h |
| MMP-9, CCL2, CCL4, CXCL10 (2B,C,D,H) | 2 and 6 h | Higher at 6 h |
| Blood leukocyte counts (1E–H) | Time course | No significant genotype comparison reported at measured times |

Figure 1 reports 5–11 animals/group; figure 2 reports 6–14 animals/group. Both use two-way ANOVA and Sidak comparisons. Exact time labels are taken from article prose rather than approximate axis ticks. A significant contrast at one time and not another does not establish a significant interaction. No individual-level dataset or interaction coefficient was verified in this audit.

## Structural identifiability / Identifizierbarkeit

For any one mediator in figure 2, the four observed genotype × time cells allow a contrast D=(KO6−WT6)−(KO2−WT2), provided numerical group estimates are available; uncertainty needs appropriate independent-animal or covariance information. The model matrix has rank 4/4 for intercept, genotype, challenge time, genotype × challenge time. Adding a distinct intervention-duration factor and its interactions yields rank 4/8 because duration was not manipulated. Relabeling elapsed challenge time as duration also leaves rank 4/8. A fully crossed binary CB2 perturbation × cellular state × duration design has rank 8/8. This is a structural, not power, result. Code: [design audit](mol-ecs-001-zymosan-time-design.py).

## Interpretation / Einordnung

DE: Das Experiment ist ein unabhängiger Kandidat für eine Genotyp-mal-Entzündungszeit-Analyse. Die zeitlich unterschiedlichen Rekrutierungsmuster sind mit Kontextabhängigkeit vereinbar, beweisen aber weder eine Interaktion noch eine eigenständige Wirkung der Interventionsdauer. Konstitutiver Knockout kann Entwicklungs- und Kompensationseffekte einschließen. Zelltyp ist zudem nicht dasselbe wie Zustand einer Zelle; die verschiedenen Zellzählungen sind keine unabhängigen Replikate.

EN: Distinct recruitment trajectories motivate a genotype-by-inflammatory-time analysis. Constitutive receptor deletion does not establish effects of independently varied exposure duration; cell population identity is not equivalent to within-cell state. A valid next analysis requires animal-level mediator data, separate duration manipulation, and prespecified interaction tests. No pooled significance or mechanistic confirmation claimed.

**Decision / Entscheidung:** MOL-ECS-001 remains partially supported but not confirmed; duration arm remains open. No new DOI or discovery claim.
