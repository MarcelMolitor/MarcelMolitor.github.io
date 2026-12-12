# FAAH state–genotype–lipid–imaging synthesis — 2026-12-12

## Executive conclusion
The available human evidence supports two distinct observations:
1. rs324420 is a functional FAAH variant associated in multiple cohorts with altered circulating N-acylethanolamine profiles (the broader genetic/lipid evidence is summarized in the cross-cohort report).
2. Cannabis-use state is associated with altered FAAH-related PET binding and circulating NAEs in small human studies.

The evidence does **not** yet establish a unified causal chain from rs324420 genotype → brain FAAH PET trajectory → circulating AEA/OEA/other NAEs → cannabis withdrawal or relapse. The studies differ in population, measurement, timing and design; participant overlap between some Toronto/CAMH studies has not been ruled out.

## Cross-domain evidence matrix

| Evidence domain | Study / sample | Measurement and finding | What it supports | What it does not establish |
|---|---|---|---|---|
| Human PET, early abstinence | Jacobson et al., 2021; 13 cannabis users and 16 controls in genotype-matched primary comparison | [11C]CURB λk3 was approximately 12% lower in cannabis users; rs324420 included as covariate; genotype also affected tracer binding | Lower FAAH-tracer binding in cannabis users during early abstinence in a small cohort | Direct enzyme activity; genotype-specific cannabis effect; long-term trajectory |
| Plasma lipidomics | Boachie et al., 2023; 11 CUD and 54 controls | Overnight-abstinent CUD group had AEA, OEA and DHEA 31–40% higher; 2-AG 55% higher but p=0.13; rs324420 had no significant effect on measured plasma lipids | A small-sample peripheral NAE state difference; genotype measured | Genotype-driven lipid differences in this sample; brain FAAH activity; longitudinal change |
| Human longitudinal PET | Poluga et al., 2026; 17 enrolled, 14 completed | [11C]CURB λk3 increased ~10% from overnight abstinence to ~3–7 days; time × abstinence-duration interaction significant; rs324420 included as covariate | Preliminary time-dependent change in FAAH-related PET binding during early abstinence | Genotype × time interaction; direct enzyme catalytic activity; parallel NAE changes |
| Genetic/metabolomic cohorts | McGurk et al. 2021; JHS 2023; HCHS/SOL/ARIC 2020; Cheng et al. 2025; CRIC 2022 | Multiple rs324420 associations with circulating NAEs / lipid traits, with cohort- and analyte-specific effect estimates | Functional-genetic association with peripheral lipid traits across different cohorts | Direct comparability to CUD abstinence studies; common effect across all analytes or populations |

## Critical methodological distinctions

### PET is not plasma lipidomics
[11C]CURB λk3 is a kinetic PET binding parameter reflecting available FAAH tracer-binding sites under the model. It is not interchangeable with FAAH catalytic activity, FAAH protein concentration, or plasma AEA/OEA/DHEA concentrations. The 2026 paper itself describes the measure as FAAH binding and notes the interpretation as a level estimate.

### Genotype is not a demonstrated moderator of abstinence response
In Poluga et al. 2026, rs324420 was included as a covariate because it affects tracer quantification. The reported significant interaction is time × days of abstinence, not genotype × time. Only 14 completers were available (AA=2, AC=9, CC=3); this sample is not suitable for stable genotype-stratified trajectory inference.

### Plasma genotype result is null in a small CUD sample
Boachie et al. 2023 found no significant genotype effect on plasma endocannabinoids/NAEs. This does not refute larger population lipid-GWAS findings: the CUD group included only 11 participants, and the study was not a large genotype-powered association analysis.

### Independence / cohort overlap is unresolved
The 2023 plasma study and 2026 PET study share several investigators and the same Toronto/CAMH research environment. The 2026 paper cites the 2023 plasma study as prior evidence. The available public metadata reviewed here do not establish whether participants overlap. Therefore, do not count these studies as independent participant-level replication until recruitment dates, protocol IDs or participant-level cohort provenance are checked.

The 2021 PET paper is described as a younger, separate replication cohort relative to an earlier adult PET study, but participant overlap between the 2021, 2023 and 2026 datasets has not been formally reconciled in this review.

## Integrated model — hypothesis only
A testable model is that rs324420 contributes to baseline inter-individual variation in FAAH stability/availability and peripheral NAE traits, while cannabis exposure and abstinence duration contribute to state-dependent changes in FAAH-related brain PET binding and peripheral lipid profiles. These influences may interact, but this interaction remains untested.

Do not label the model as discovered, validated or causal.

## Priority experiments / analyses
1. **Cohort provenance audit:** establish overlap among the 2021 PET, 2023 plasma and 2026 PET samples using study IDs, recruitment windows, protocol numbers and author confirmation where necessary.
2. **Genotype × time analysis:** in a larger longitudinal PET cohort, pre-specify rs324420 dosage (0/1/2 A alleles) × time and genotype × abstinence-duration terms; report genotype-specific estimates and confidence intervals, not only p-values.
3. **Paired central/peripheral measurement:** collect PET and plasma at matched timepoints; measure AEA, OEA, PEA, DHEA and 2-AG using validated LC-MS/MS with pre-analytical controls.
4. **Longer time course:** overnight, days 3–7, weeks 2–4 and later follow-up, with verified abstinence and suitable comparison group.
5. **Confounder control:** record THC exposure/potency, nicotine, alcohol, medications, sleep, stress, withdrawal severity, sex, BMI and relevant metabolic variables.
6. **Power and multiplicity:** perform prospective power calculations for genotype interaction; pre-register primary PET ROI and lipid outcomes; control multiplicity.

## Evidence decision
- **GO:** add 2021 PET, 2023 plasma and 2026 longitudinal PET as separate evidence domains in the FAAH evidence map.
- **GO:** formulate MOL-FAAH-003 as a hypothesis about state-dependent FAAH regulation and rs324420.
- **NO-GO:** claim that rs324420 modifies abstinence-related PET changes.
- **NO-GO:** treat PET binding as direct FAAH catalytic activity or infer brain NAE concentrations from plasma.
- **NO-GO:** count 2023 plasma and 2026 PET as independent participant-level replications before overlap is resolved.

## Primary sources
- Poluga C et al. 2026. DOI: https://doi.org/10.1038/s41386-026-02438-7 ; PMID: 42106478 ; PMC: https://pmc.ncbi.nlm.nih.gov/articles/PMC13598130/
- Boachie N et al. 2023. DOI: https://doi.org/10.3390/brainsci13101375 ; PMID: 37891745 ; PMC: https://pmc.ncbi.nlm.nih.gov/articles/PMC10605789/
- Jacobson MR et al. 2021. DOI: https://doi.org/10.1111/adb.12872 ; PMID: 31960544 ; PMC: https://pmc.ncbi.nlm.nih.gov/articles/PMC7944390/
- Existing cross-cohort genetic/lipid evidence: `faah-rs324420-cross-cohort-lipid-evidence-2026-12-12.md`
