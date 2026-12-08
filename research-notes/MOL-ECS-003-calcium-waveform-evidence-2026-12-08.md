# MOL-ECS-003 — Calcium waveform, NFAT and inflammatory responses

2026-12-08. Targeted primary-literature screen and proposed computational/experimental comparison. Not a systematic review, original biological finding or preregistration. Original hypothesis is the calcium dynamics entry in dataset.json, not the later TREM2 working note that reused MOL-ECS-003.

## Evidence bridge

- [PMID 9126747](https://pubmed.ncbi.nlm.nih.gov/9126747/): B lymphocytes. Calcium amplitude and duration differentially affect transcriptional regulators. Limitation: Not ECS-specific or microglia.
- [PMID 18263732](https://pubmed.ncbi.nlm.nih.gov/18263732/): DRG neurons and GPR55-expressing HEK293 cells. GPR55 stimulation can elevate intracellular calcium. Limitation: Not direct microglial evidence.
- [PMID 18757503](https://pubmed.ncbi.nlm.nih.gov/18757503/): HEK293 cells expressing recombinant human GPR55. LPI-associated RhoA/calcium signaling and NFAT activation. Limitation: Engineered expression system; not native microglia.
- [PMID 20631193](https://pubmed.ncbi.nlm.nih.gov/20631193/): Primary murine microglia. NFAT inhibition attenuated LPS-associated TNF-alpha and MCP-1 secretion. Limitation: Not a receptor-specific ECS waveform experiment.
- [PMID 26224862](https://pubmed.ncbi.nlm.nih.gov/26224862/): Microglia under prolonged LPS stimulation. Mitochondrial NFAT1 import reported independent of calcium/calcineurin. Limitation: Different compartment and prolonged stimulus; alternative mechanism.
- [PMC4909256](https://pmc.ncbi.nlm.nih.gov/articles/PMC4909256/): Optogenetic calcium waveform experiment. Calcium load is an alternative to frequency-only interpretation. Limitation: Full text access blocked in this session; search metadata only; not a microglial ECS experiment.

Bibliographic and abstract/search-result screening only. No raw calcium traces or matched cytokine measurements obtained. The optogenetic paper's full-text endpoint returned a browser challenge. No claim of independent validation of a GPR55–NFAT–cytokine mechanism in native microglia.

## Proposed discriminating analysis

Primary question: does calcium waveform information improve prediction of later NFAT nuclear localization and cytokine secretion beyond calcium load and peak amplitude, in a receptor-specific context?

- Define baseline-corrected calcium AUC, peak, duration above a prespecified threshold, pulse frequency and duty cycle; distinguish nuclear and cytosolic signals and NFAT isoforms.
- Compare a load/peak-only model with an extended waveform model on held-out donor or animal units. Do not split correlated cells from one biological unit across training and test. Freeze waveform extraction and outcome windows before validation.
- Require paired calcium traces and later NFAT/cytokine measurements; transcriptomics alone is not adequate for testing waveform causation. Select native microglia with verified receptor expression and matched receptor perturbation controls. Consider P2X7, TLR signaling and calcium-independent NFAT as alternative routes.
- Primary endpoints: nuclear NFAT response and separately measured TNF-alpha/CCL2. Compare receptor-specific perturbation with matched controls and distinguish NF-kappaB responses. No experiment was performed.
- Challenge: no reproducible improvement over load/peak-only model, or waveform association disappears under receptor-specific controls. Define a smallest meaningful improvement and uncertainty criterion before testing; low precision is inconclusive, not falsification.

## Status

Unvalidated. No suitable matched raw dataset was verified in this round. Next locate paired live-cell traces and downstream outcomes, or develop a clearly labelled synthetic identifiability test before biological analysis.
