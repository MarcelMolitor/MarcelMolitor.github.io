# MOLITOR ECS Research — coordinated roadmap
2026-11-30. Proposed prioritization, not a claim of novelty or scientific validation.

## Existing canonical project areas
- [Food Atlas](https://github.com/MarcelMolitor/ecs-food-atlas): food and plant constituents; preserve legacy research URLs until migration verified.
- [Hypotheses](../ecs-hypothesen/): public hypothesis presentation; [original research register](ecs-hypothesis-register-2026-11-30.md) and [CSV](hypotheses.csv) contain 19 exploratory hypotheses.
- [Research notes](./): research reports, literature and bioinformatics provenance.
- [Evidence atlas](../ecs-evidenzatlas/): evidence curation and audit.
- [Virtual research lab](../ecs-forschungslabor/): theoretical tools.
- [Bioinformatics](../ecs-bioinformatik/): computational structural and sequence studies.
- [Food Atlas legacy hypothesis register v0.2](https://github.com/MarcelMolitor/ecs-food-atlas/blob/main/evidence/hypotheses.v0.2.json): five additional research questions including H002a. Preserve IDs and provenance; do not conflate MOL-ECS-002 with MOL-ECS-H002.

## Priority queue
1. MOL-ECS-002: CB2/GPR55 interaction in microglia. First verify coexpression and receptor-specific functional studies; separate microglia from peripheral macrophages. Search for direct factorial comparisons and negative results. Alternative: parallel independent signaling or expression/assay artifacts. No claim of interaction without appropriate evidence.
2. MOL-ECS-004: endocannabinoid/eicosanoid flux; connect relevant H002a pilot notes without equating pathways.
3. MOL-ECS-H003: assay-dependent GPR55 pharmacology; continue existing targeted review.
4. MOL-ECS-H002 and H002a: exposure and deconjugation; unresolved.
5. Remaining hypotheses: prioritize by tractability, available data, novelty assessment and methods, not by potential clinical impact alone.

For each: scope question, verify literature and novelty, specify falsifier, extract model and uncertainty, record counterevidence, assess limitations, and seek independent review. No self-experimentation or clinical inference. Existing register entries remain unvalidated. No files deleted or relocated yet. Dedicated repository creation is unavailable through the current GitHub connector; use existing site directories as migration destinations after dependency and link audit. Preserve old URLs and history.


## New cross-model validation thread — MOL-ECS-005 (exploratory)

**Question:** Is the lysosomal/reactive microglia program preserved in ApoE4/tau pathology when TREM2 is absent, while ECS-receptor transcript changes are weak, context-dependent or below detection?

- Dataset: GEO GSE206368; mouse hippocampal PU.1+ nuclei; six samples, three mice per group as described by GEO.
- Reproducible published-table audit: [GSE206368 validation report](GSE206368_MOLITOR_ECS_VALIDATION.md); [audit script](audit_gse206368_supplementary.py); [successful Actions run](https://github.com/MarcelMolitor/MarcelMolitor.github.io/actions/runs/47724674690).
- Exploratory internal contrast overlap: 92 genes overlap between TERM-up and TE4-T2KO-up sets (shared 16,034-gene universe; one-sided Fisher p=1.13e-74). This is within-study consistency, not independent replication.
- Selected Cnr2 and Gpr18 markers did not pass FDR<0.05 in either audited contrast. This does not establish absence of receptor protein, signaling or expression in other cell states.
- The article reports 78/157 TE4-T2KO-upregulated genes overlapping predicted TFEB/CLEAR targets. Our attempt to retrieve its exact Supplementary Table 5 through the PMC OA package endpoint returned HTTP 404; the 78-gene overlap has not been independently recomputed.
- Next: obtain the exact CLEAR supplement or an accessible mirror; compare human APOE4/TREM2-variant microglia data separately; verify cell-state and donor annotations; test CNR2/FAAH/MGLL only at donor-level pseudobulk where the design supports it.

**Status:** published supplementary-table audit reproducible; cross-contrast statistics computed; human external validation and exact CLEAR-list reproduction pending. This project is not evidence that CB2 causes lysosomal activation.


## Human microglia perturbation audit — GSE219284

- New public dataset: 24 bulk RNA-seq samples from xenografted human iPSC-derived microglia, with APOE-ASO, TREM2-ASO and vehicle groups at 1 and 4 weeks (n=4 per group).
- All 24 count-matrix columns are mapped to GEO sample metadata; human GRCh38-prefixed rows are separated from mouse mm10 rows.
- Preliminary CPM summaries suggest higher GPR18, TFEB and TFE3 group means and lower CTSB group means in several ASO-vs-vehicle contrasts. These are descriptive only, with no p-values.
- Formal DESeq2 contrasts are being added; no marker is called significant until adjusted p-values and QC are reviewed.
- Report: [GSE219284 human microglia ECS audit](GSE219284_HUMAN_MICROGLIA_ECS_AUDIT.md).


## GSE219284 — DESeq2 results completed (2026-12-07)

- DESeq2 completed successfully for 22,994 genes and four contrasts (APOE-ASO/TREM2-ASO vs vehicle at 1 and 4 weeks; n=4 per group/time).
- 77 predeclared marker-by-contrast rows reached BH-adjusted p < 0.05 across the four contrasts.
- GPR18 was higher at 4 weeks in both ASO contrasts (log2FC +1.00, FDR 0.043 for APOE; +1.02, FDR 0.021 for TREM2); neither 1-week contrast was significant.
- CNR2 and GPR55 were not significant and were very low-abundance; do not infer biological absence.
- TFEB/TFE3 transcripts increased in all contrasts, but lysosomal genes showed a mixed/discordant pattern (e.g. LAMP1 up, LAMP2 and multiple V-ATPase/cathepsin genes down).
- Interpretation: delayed GPR18 association plus a mixed lysosomal/microglial-state response; no evidence of a causal GPR18-to-lysosome mechanism.
- Detailed results: GSE219284_HUMAN_MICROGLIA_ECS_AUDIT.md. Workflow artifact retains all-gene and marker-level outputs for 90 days.


## GSE243243 — early iPSC-microglia intake audit initiated (2026-12-07)

- GEO confirms 93 samples on GPL31262, Affymetrix human GO_Screen_hu Assay; wild-type donor BIONi10C iPSC-derived microglia, treated with APOE/TREM2 ASOs at 1.25 or 20 µM for 24 or 48 hours.
- GEO states this experiment was designed to characterize ASO off-target expression effects; it is complementary to GSE219284, not an independent replication because it belongs to the same study.
- Added a reproducible GEOquery intake workflow to download the processed RMA series matrix, full sample metadata and platform annotation before defining contrasts. No treatment labels or contrasts are inferred from incomplete metadata.
- Workflow: .github/workflows/gse243243-metadata-audit.yml; script: research-notes/audit_gse243243_metadata.R.
- Run 47781136997 was queued/in progress at the time of this update. Inferential analysis is intentionally blocked until sample labels, dose groups, controls and biological replicate structure are verified.


## GSE243243 early iPSC-microglia intake — completed

- Successful workflow run 47782094909; all 93 samples and 22,593 probes parsed from GPL31262 RMA matrix.
- Design verified: 24 h and 48 h; 1.25 and 20 µM; scrambled controls; APOE1/APOE13 and TREM2-171/TREM2-192 ASOs; n=3 per ASO sequence × time × dose; untreated controls n=15 (24 h) and n=18 (48 h).
- Crucial method correction: this is RMA-normalized Affymetrix microarray data, not raw RNA-seq counts. Use limma, not DESeq2.
- Gene-level analysis blocked pending validated GPL31262 probe-to-gene annotation. Direct annotation endpoint returned HTTP 404; no probe mapping has been guessed.
- Full intake report: [GSE243243_EARLY_MICROGLIA_INTAKE.md](GSE243243_EARLY_MICROGLIA_INTAKE.md).


## Independent validation candidate — GSE293037

- Separate Denali Therapeutics human iPSC-microglia study; 32 samples, balanced 4 genotypes × 2 conditions × 4 replicates.
- Genotypes: WT, GPR34 KO, TREM2 KO, GPR34/TREM2 double KO; conditions: PBS or myelin.
- Highly relevant test of whether GPR34 loss modifies the TREM2-deficient response to myelin.
- GEO metadata inventory passed; exact supplementary count-workbook URL still unresolved, so no expression analysis has yet been performed.
- Report: [GSE293037_INDEPENDENT_MICROGLIA_AUDIT.md](GSE293037_INDEPENDENT_MICROGLIA_AUDIT.md); [inventory workflow](https://github.com/MarcelMolitor/MarcelMolitor.github.io/actions/runs/47782259792).

- Published-study context: GEO reports that GPR34 loss maintains lipid homeostasis and rescues dysregulated cholesterol metabolism in TREM2-KO human iPSC-microglia, alongside reduced ERK signalling. This is the authors' reported result, not a MOLITOR discovery. Prioritize a reproducible genotype × myelin reanalysis and test whether ECS/lysosomal expression accompanies the reported metabolic rescue. Author bulk DGEList/code deposit is embargoed until 2027-01-01: https://zenodo.org/records/21499618.

- Independent human-AD counterevidence: Seiffer et al. (Acta Neuropathologica, 15 June 2026; DOI 10.1007/s00401-026-03035-0) analyzed 187,670 microglial cells and 236,002 nuclei from 84 donors; GPR34 expression varied by subtype/region but showed no consistent association with Braak stage or Thal phase. Refine the hypothesis toward context-dependent GPR34 signaling/function, not a universal AD-associated expression shift. https://link.springer.com/article/10.1007/s00401-026-03035-0
- Supplement retrieval check: the guessed GSE293037_RAW.tar GEO URL returned HTTP 404. GEO sample records describe an author XLSX with sample annotations, raw counts and CPM, but individual sample pages say supplementary data files are not provided. The authors' DGEList/code deposit (Zenodo 21499618) remains embargoed until 2027-01-01. Avoid claiming count-matrix download; revisit on release or retrieve selected raw FASTQ runs via ENA/SRA.


## Independent stimulus-response validation — GSE306820

- New separate human iPSC-microglia study (Haskell et al., Alzheimer's & Dementia 2026; PMID 41639038; DOI 10.1002/alz.71117).
- Published experiment includes myelin debris, TREM2 agonist antibody, control IgG, combined antibody + myelin, and untreated conditions; four independently cultured iMG batches are reported for bulk RNA-seq.
- Authors report ABCA1/ABCG1/PLIN2 induction and reduced SREBF2/cholesterol synthesis genes after myelin; these are published findings, not MOLITOR discoveries.
- MOLITOR question: do ECS and lysosomal markers co-vary with myelin/TREM2-driven lipid handling? Use raw counts and DESeq2 after sample/batch design validation.
- Added metadata inventory script/workflow and report: [GSE306820_STIMULI_MICROGLIA_AUDIT.md](GSE306820_STIMULI_MICROGLIA_AUDIT.md).

- GEO inventory completed: 16 samples (4 each Control-IMG, IgG-Treated-IMG, Myelin-Treated, Trem2-Treated); two published DEG summary tables listed. No raw count matrix is listed in the SOFT supplementary fields. Do not assume the paper's combined TREM2+myelin RNA-seq condition is present in this GEO subset.
- Marker audit workflow added to download the two processed DEG tables and extract ECS/lysosomal/lipid genes. This is a published-summary reanalysis, not a raw-count DESeq2 reproduction. Report updated with the sample-level correction.


## GSE306820 TREM2 agonist marker audit — completed 2026-12-07

- Successful run 47789484852; two author-provided GEO DEG tables downloaded; 57 prespecified markers extracted per contrast.
- In the TREM2 agonist vs isotype IgG contrast, six prespecified markers pass whole-table BH FDR < 0.05: CCL22 (+1.968 log2FC), TNC (+2.070), NR4A3 (+1.092), LAMP3 (+1.725), CCL1 (+1.717), LGI2 (-0.591). Positive direction agrees with the original paper's reported TREM2-antibody upregulation.
- No canonical ECS marker in the prespecified panel passes FDR < 0.05. Do not claim a canonical ECS transcriptional response from this contrast.
- LAMP3 is selectively increased; LAMP1/2, TFEB/TFE3 and other selected lysosomal markers are not FDR-significant. This is not evidence of global lysosomal activation or flux.
- In the IgG vs untreated contrast, zero of 57 selected markers pass FDR < 0.05.
- Report: [GSE306820_TREM2_MARKER_RESULTS.md](GSE306820_TREM2_MARKER_RESULTS.md). This is secondary analysis of author DEG tables, not raw-count reanalysis.


## MOL-ECS-003 — context-dependent TREM2/ECS response

- Cross-study synthesis of GSE219284 TREM2-ASO xenograft and GSE306820 acute TREM2 agonist antibody.
- GSE219284: FAAH +1.42 log2FC/FDR 0.018 at 1 week; GPR18 +1.02/FDR 0.021 at 4 weeks.
- GSE306820: no canonical ECS marker passed whole-table BH FDR < 0.05 in TREM2 agonist vs IgG; selective LAMP3 induction (+1.725 log2FC/FDR 7.24e-06) plus chemokine/ECM response.
- Hypothesis: ECS transcription under TREM2 perturbation may depend on perturbation direction, duration and model context. These studies are not matched experiments; no causal TREM2→ECS mechanism is established.
- Report: [MOL-ECS-003-CONTEXT-DEPENDENT-TREM2-ECS-RESPONSE.md](MOL-ECS-003-CONTEXT-DEPENDENT-TREM2-ECS-RESPONSE.md).


## MOL-ECS-004 — TREM2–SYK–PLCγ2–2-AG functional signaling (2026-12-07)

- New primary study: van Egmond et al., *Science Signaling* 19(966), 1 Dec 2026, DOI 10.1126/scisignal.aee6142, PMID 43118263.
- In human iPSC-microglia, TREM2 activation stimulated SYK then PLCγ2 phosphorylation and a transient 2-AG increase. Prostaglandins did not increase, even under inflammatory conditions, and were reduced in part through MAGL-mediated 2-AG degradation. The reported responses were absent in PLCG2-null cells and key features were phenocopied by PLCγ2 P522R.
- Important update to MOL-ECS-003: absence of canonical ECS mRNA differential expression does not mean ECS function is unchanged. Functional lipid signaling can change without detectable steady-state transcript changes.
- This is literature synthesis, not a MOLITOR replication. Exact kinetics, agonist conditions, raw lipidomics and supplemental data must be extracted before quantitative claims.
- Report: [MOL-ECS-004-TREM2-PLCG2-2AG-LIPID-SIGNALING.md](MOL-ECS-004-TREM2-PLCG2-2AG-LIPID-SIGNALING.md).


## MOL-ECS-005 — TREM2 agonist modality and transient 2-AG response

- Working hypothesis: agonist modality and signaling kinetics may determine whether proximal SYK/PLCγ2 activation produces a measurable 2-AG response.
- A secondary technical briefing reports a ~30-minute 2-AG increase with small-molecule SM 3969/VG-3927, but not with large-molecule LM Alector despite proximal signaling. This comparison is provisional until verified in primary full text/figures.
- Discriminating analysis: matched time course, agonist modality/concentration, pSYK/pPLCγ2, PLCG2 genotype, MAGL activity, 2-AG, arachidonic acid, PGD2 and PGE2.
- Report: [MOL-ECS-005-AGONIST-MODALITY-AND-2AG-KINETICS.md](MOL-ECS-005-AGONIST-MODALITY-AND-2AG-KINETICS.md).
