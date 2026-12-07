# GSE243243 — early human iPSC-microglia intake audit

**Status:** GEO series matrix and metadata downloaded successfully; all 93 samples and 22,593 probes parsed. Probe-to-gene annotation is still pending. No limma statistics or ECS gene-level conclusions have been calculated.

## Dataset design confirmed from GEO sample metadata

- 93 human iPSC-derived microglia microarray samples, GPL31262.
- RMA-normalized expression matrix; values range from 2.2899 to 13.2015 in the downloaded series matrix.
- 24-hour and 48-hour collections.
- Four ASO sequences: APOE1, APOE13, TREM2-171 and TREM2-192.
- Scrambled ASO controls at both 1.25 and 20 µM.
- Each ASO/sequence × time × dose group has three replicate samples.
- Untreated controls: 15 replicates at 24 h and 18 replicates at 48 h.
- GEO metadata explicitly describes this series as an off-target expression analysis of APOE/TREM2 ASOs in a wild-type donor background (BIONi010-C).

## Important correction to the initial analysis plan

This is an Affymetrix microarray series with RMA-normalized expression values, **not RNA-seq raw counts**. Therefore DESeq2 must not be used. The appropriate gene-level analysis is limma on log2 RMA values after validating the GPL31262 probe-to-gene annotation and the full sample design.

The 93 samples do not form one simple set of 4 groups. They include two time points, two doses, four ASO sequences, scrambled controls and unequal untreated-control group sizes. Comparisons must be specified within matching time and dose strata. The two ASO sequences for each target should initially be analysed separately; combining them requires a justified sequence-level model.

## Download and QC

- GitHub Actions run: https://github.com/MarcelMolitor/MarcelMolitor.github.io/actions/runs/47782094909
- Artifact: `GSE243243-iPSC-microglia-intake-audit` (90-day retention)
- Files: `RMA_expression_matrix.csv`, `sample_metadata_review.csv`, `platform_annotation_status.txt`
- The direct GPL31262 annotation URL returned HTTP 404. Probe IDs are preserved; gene symbols have not been guessed or inferred.

## Prespecified ECS and lysosomal panel for the next stage

ECS: CNR1, CNR2, GPR18, GPR55, FAAH, MGLL, NAPEPLD, DAGLA, DAGLB, ABHD6, ABHD12, TRPV1–4, PPARA, PPARG.

Lysosomal/autophagy: TFEB, TFE3, MITF, CTSB, CTSD, CTSL, CTSS, CST7, LAMP1, LAMP2, GPNMB, CD63, NPC1, NPC2, ATP6V1A, ATP6V1B2, ATP6V0D1.

Inflammation/microglia: IL1B, TNF, NLRP3, P2RY12, TMEM119, CX3CR1, AIF1, CSF1R, HEXB, C1QA/B/C, APOE, TREM2, SPP1, LPL, TYROBP.

## Interpretation boundary

This experiment tests ASO-related transcriptome/off-target effects in one wild-type iPSC donor background. It does not test genetic APOE or TREM2 disease variants, and it does not establish a causal ECS–lysosome mechanism. It belongs to the same study as the later GSE219284 xenograft experiment, so these datasets are complementary time/context arms, not independent replications.
