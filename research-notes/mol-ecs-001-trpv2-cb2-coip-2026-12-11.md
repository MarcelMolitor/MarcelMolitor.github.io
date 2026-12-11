# MOL-ECS-001 — CB2–TRPV2 association under chemoattractant / CB2–TRPV2-Assoziation

2026-12-11 · Exploratory secondary analysis, not peer reviewed · Marcel Molitor / MOLITOR Research, AI-assisted (ChatGPT).

Source: Feriotti et al. 2026, [PMID 42536751](https://pubmed.ncbi.nlm.nih.gov/42536751/), [PMC13426407](https://pmc.ncbi.nlm.nih.gov/articles/PMC13426407/), Figure 6A/B. Original data: Mrsny, [Bath dataset DOI 10.15125/BATH-01690](https://doi.org/10.15125/BATH-01690), CC BY 4.0. Downloaded [main ZIP](https://researchdata.bath.ac.uk/1690/3/Bath_Main_Figs.zip), SHA256 246b731fe02a3c639c44a220d7af84b370db2bfaeaff09fbf1a4246494a942f6. Metadata identifies three replicate rows, four conditions (untreated, HxA3, EC21a, both) each with input and co-IP densitometry. Panel A: TRPV2 detection after CB2 pulldown (biological/experimental); B: reciprocal (biological/technical, ambiguous independence).

## Analysis / Analyse
For each row compute log2(co-IP/input), then both − EC21a − HxA3 + untreated. Repeat using log2(co-IP) without dividing by input as sensitivity; the input division is an exploratory normalization, not the authors' original endpoint. Row matching assumed from layout, not separately verified.

| Panel | Input normalized mean log2 interaction | Conditional 95% t interval | Co-IP-only log2 interaction | Positive rows (normalized) |
|---|---:|---|---:|---:|
| 6A | −0.358 | [−2.290, 1.574] | +0.159 | 1/3 |
| 6B | +0.518 | [−0.108, 1.143] | +0.561 | 3/3 |

Conditional intervals assume independent matched biological replicates; this is uncertain, particularly for 6B. No formal significance or equivalence claims; no pooling across reciprocal assays. Both sensitivity intervals also include zero. The 6B normalized point estimate corresponds to 1.43-fold departure from multiplicative additivity; 6A changes sign with normalization. Neither establishes robust reciprocal interaction.

## Interpretation
DE: Der Befund in Panel B motiviert eine unabhängige Prüfung, aber Panel A ist normalisierungsabhängig. Dies ist ein explorativer Gegenbefund zur Vorstellung eines einheitlich nachweisbaren Interaktionseffekts. Co-IP misst Assoziation, nicht automatisch direkte Bindung, funktionelle Aktivierung oder Rezeptortransport. Keine Dauerinteraktion: die vier Bedingungen bilden keine Zeitreihe. Die repräsentativen TIFFs aus Abb. 5/8 sind keine unabhängigen biologischen Replikate und wurden nicht quantitativ ausgewertet.

EN: The reciprocal pulldown results do not justify a general interaction claim. The experiment concerns differentiated HL-60 cells, not primary microglia. HxA3 exposure is a perturbation, not a validated physiological cellular-state factor. MOL-ECS-001 remains open; no discovery or clinical claim.

Reproduce: download ZIP above; run Python with numpy/scipy and pass ZIP path as argument. [Code](mol-ecs-001-trpv2-coip.py), [JSON results](mol-ecs-001-trpv2-coip-results.json).
