# MOL-ECS-002 — AAT/CB2-associated lysosomal-function validation protocol

**Date:** 6 December 2026  
**Status:** proposed study design; not performed; no experimental outcomes claimed.

## Rationale

Feng et al. (2026) report that AAT treatment is associated with less pronounced alterations in lysosome-like vesicle profiles in representative TEM images from α-syn pathology mice with intact Cnr2, but not comparably in Cnr2-deficient mice. The authors explicitly state that the ultrastructural observations are static, representative, qualitative and lack quantitative or functional assessment. This motivates a direct test of lysosomal function; it does not establish that AAT restores lysosomal function or acts through V-ATPase.

## Primary question

Does AAT alter lysosomal function in α-syn-stimulated primary microglia, and is the effect dependent on CNR2?

## Core design

Use primary microglia from genetically matched WT and Cnr2−/− littermates. Randomize independent animals across culture/preparation batches and treatment groups. The animal/litter is the biological unit; wells, fields, cells and technical replicates are nested observations, not independent animals.

Suggested factorial factors:
- Genotype: WT vs Cnr2−/−.
- Challenge: vehicle vs α-syn fibrils.
- Treatment: vehicle vs AAT.
- Optional mechanistic comparator: CB2 agonist JWH133 and antagonist AM630, in prespecified arms only.

Include all necessary single-agent and vehicle controls. Verify α-syn preparation quality and endotoxin contamination; document AAT source, purity, lot, concentration, exposure duration and endotoxin status. Randomize plate position and imaging order; blind image quantification. Determine biological sample size by prospective power analysis using pilot variance and a prespecified minimally relevant effect. Do not select n based on technical well count.

## Readouts

### Primary functional endpoint
- Calibrated lysosomal lumen pH using a ratiometric or otherwise calibrated probe, with ionophore-based calibration and controls for probe loading and cell viability.

### Key secondary endpoints
- Cathepsin D maturation (pro-/mature forms) and cathepsin B/D enzymatic activity.
- Autophagic flux using LC3-II and p62/SQSTM1 with and without a validated lysosomal-blockade control; a single static LC3 or p62 measurement is not flux.
- Lysosomal membrane permeabilization/damage using galectin-3 puncta or another validated orthogonal assay.
- Quantitative lysosome morphology/number and size, with prespecified segmentation rules.
- V-ATPase subunit abundance/localization as mechanistic secondary readouts, not a surrogate for acidification.

### Inflammatory pathway readouts
- ATP-evoked Ca2+ response, calpain activity, N-terminal GSK-3β cleavage.
- NLRP3, cleaved caspase-1, mature IL-1β and IL-18; distinguish pro-protein abundance from cleavage/activation.

## Analysis plan

Fit a factorial model with genotype, α-syn challenge, AAT treatment and prespecified interactions. Include batch/litter as random or blocking effects where the design supports them. The primary contrast is the genotype × AAT interaction under α-syn challenge for lysosomal pH. Use one prespecified primary endpoint; control false discovery rate across clearly defined secondary endpoint families. Report effect sizes, confidence intervals, raw distributions and missingness. Keep animal-level summaries for inference; use hierarchical/mixed models for nested cell or field data.

A genotype-dependent AAT effect is not by itself proof of direct AAT binding to CB2R. Receptor-specific attribution requires orthogonal evidence (Cnr2 genetic loss/rescue and pharmacological controls) and controls for off-target effects. Do not label AAT a CB2R agonist based solely on cAMP changes.

## Decision criteria

- **Supports lysosomal functional modulation:** reproducible change in calibrated lysosomal pH or a prespecified functional endpoint, with orthogonal supporting readouts and valid controls.
- **Supports CNR2 dependence:** a prespecified genotype × treatment interaction plus appropriate rescue/pharmacological evidence.
- **Does not support function:** TEM morphology changes without functional readout, transcript changes alone, or V-ATPase abundance alone.
- **Inconclusive:** inadequate power, failed probe calibration, batch confounding, viability differences, or inconsistent orthogonal endpoints.

## Relationship to existing datasets

- GSE173337: hypothesis-generating TLR stimulus-associated transcript patterns; genotype/background confounding prevents clean Cnr2 causal attribution.
- CRA048855: independent NAc bulk RNA-seq after α-syn exposure; useful for transcript-level triangulation if sample metadata/counts are retrieved, but not a microglia-specific lysosomal-function assay.
- Feng et al. (2026): provides the AAT/CB2-associated inflammatory and qualitative TEM rationale; does not provide direct lysosomal pH, cathepsin maturation or autophagic-flux evidence.

## Sources

- Feng et al. (2026), https://doi.org/10.1186/s43556-026-00583-5
- Full-text Results, Fig. 5c and limitations: https://link.springer.com/article/10.1186/s43556-026-00583-5
- GSA CRA048855: https://ngdc.cncb.ac.cn/gsa/s/Ew20X8gd

## Kurzfassung

Die neue Studie enthält tatsächlich TEM-Aufnahmen lysosomenähnlicher Vesikel. Diese sind jedoch nur qualitativ und nicht funktionell ausgewertet. MOL-ECS-002 wird deshalb präzisiert: Wir testen, ob AAT unter α-Syn-Belastung die lysosomale Funktion beeinflusst und ob CNR2 dafür erforderlich ist. Primärer Endpunkt wäre kalibrierter lysosomaler pH; Cathepsin-Reifung/-Aktivität, Autophagiefluss und Membranschädigung wären orthogonale sekundäre Endpunkte. Das Protokoll ist ein Vorschlag, kein bereits durchgeführtes Experiment.
