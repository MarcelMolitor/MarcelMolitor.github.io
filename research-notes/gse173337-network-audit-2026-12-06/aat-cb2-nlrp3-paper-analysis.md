# Literature analysis: AAT–CB2R–Ca2+/calpain–NLRP3 axis

**MOLITOR Research · 6 December 2026**  
**Evidence type:** critical analysis of Feng et al. (2026), not a new independent reanalysis of their count matrix.

## Verified source

Feng L, Lo H, Weng W, et al. *α1-Antitrypsin attenuates microglial NLR family pyrin domain containing 3 inflammasome activation via cannabinoid receptor 2 signaling to ameliorate α-synucleinopathy-related behavioral deficits.* Molecular Biomedicine 7, 180 (published 20 September 2026). DOI: 10.1186/s43556-026-00583-5; PMID: 42763829; PMCID: PMC13590469.

Article: https://link.springer.com/article/10.1186/s43556-026-00583-5  
GSA data: https://ngdc.cncb.ac.cn/gsa/s/Ew20X8gd (accession CRA048855)

## What the paper actually reports

1. **Acute NAc transcriptomics:** fibrillar α-syn or PBS was administered to CB2R+/+ and constitutive Cnr2−/− littermates; NAc was collected 2 hours later. The article reports n=3 or 5 per group and 121 DEGs in α-syn-treated KO versus WT at |log2FC| ≥1 and FDR ≤0.05. Serpina1a/b/c/d were prominent upregulated transcripts in the KO group. This is bulk NAc tissue, not purified microglia RNA-seq.
2. **Primary microglia:** separate experiments show α-syn-associated AAT immunoreactivity increased, and JWH133 attenuated it in WT but not Cnr2−/− microglia.
3. **AAT–CB2R association:** docking, reciprocal Co-IP and SPR were reported. SPR yielded an apparent KD of 7.41×10−7 M for the assay setup. This supports association under those assay conditions; it does not alone establish physiological receptor binding, a binding site, or agonism.
4. **Inflammatory endpoints:** AAT attenuated ATP-evoked Ca2+ responses, calpain-1 activity, N-terminal GSK-3β cleavage, and NLRP3/caspase-1-related cytokine outputs in WT primary microglia; effects were substantially diminished in Cnr2-deficient cells. Calpeptin reproduced selected effects.
5. **Important boundary:** the paper examines organelle ultrastructure in vivo but does not establish a transcriptional V-ATPase/lysosomal-acidification mechanism. Do not equate NLRP3/caspase-1 effects with proof of altered lysosomal pH, cathepsin maturation, or autophagic flux.

## Relevance to MOLITOR's GSE173337 work

This paper offers an orthogonal biological comparison to our GSE173337 exploratory analysis. It is not a direct replication: the challenge is α-syn rather than TLR3/TLR4/TLR9 agonists; the acute RNA-seq tissue is NAc bulk tissue rather than purified microglia; the collection time is 2 hours rather than the in-vitro microglial stimulation design. Importantly, the article reports littermate WT/KO comparisons, which is a stronger control of genetic background than the strain-confounded GSE173337 WT-versus-KO manifest.

The strongest transcript-level bridge is **Serpina1/AAT**, not ATP6V0E2. AAT provides a plausible link between CB2-associated inflammatory regulation and the Ca2+/calpain/NLRP3 axis. A possible connection to lysosomal biology remains a hypothesis requiring direct testing.

## Updated hypothesis (MOL-ECS-002)

In activated microglia, CNR2-associated signaling may modulate an AAT/Serpina1 response and downstream ATP–Ca2+–calpain–GSK-3β–NLRP3 signaling. The magnitude and direction may depend on the inflammatory trigger and time point. This may intersect with lysosomal stress or trafficking, but no direct AAT→V-ATPase or AAT→lysosomal-acidification effect is established.

### Predictions that can be falsified

- Cnr2 genotype and AAT/JWH133 treatment alter Serpina1-family expression or AAT protein in a stimulus- and time-dependent manner.
- AAT's effects on Ca2+/calpain/NLRP3 endpoints are reduced by Cnr2 loss, as reported in the paper.
- If the axis intersects with lysosomal function, changes in lysosomal pH, cathepsin maturation/activity, galectin-3 puncta, or autophagic flux should be measurable independently of transcript abundance.
- The link to the earlier GSE173337 lysosomal candidates must be tested using a properly matched genotype/background design; the existing GSE173337 dataset cannot isolate Cnr2 deletion from strain background.

## Next data-analysis steps

1. Retrieve the GSA CRA048855 sample sheet and raw/processed counts via the article's data link; map sample IDs to genotype and PBS/α-syn treatment.
2. Verify biological sample units, littermate matching, sample exclusions, sequencing batches, and exact n for each cell before modeling.
3. Fit a negative-binomial model with genotype, treatment, and genotype×treatment interaction if the sample design supports it. Do not infer sample sizes from the article's figure legend alone.
4. Prespecify Serpina1a/b/c/d, Nlrp3, Pycard, Casp1, Il1b, Il18, calpain genes, and a lysosome panel (Lamp1/2, Ctsb/d, Npc1/2, selected Atp6v subunits). Control FDR within explicitly defined families and report effect sizes/CI.
5. Treat NAc bulk RNA-seq as tissue-level evidence. Do not claim microglia-specific expression from bulk tissue.
6. Compare directions to GSE173337 only as cross-context triangulation, not as a pooled meta-analysis or exact replication.

## Limitations and caution

- The paper's RNA-seq is NAc bulk tissue, with small group sizes (reported n=3 or 5).
- The acute 2-hour transcriptional response and chronic AAV–α-syn experiments are distinct paradigms; the authors explicitly use the acute screen to nominate Serpina1/AAT, not to infer a temporal progression to the chronic model.
- Constitutive global knockout does not identify microglia-specific Cnr2 function.
- AAT immunoreactivity colocalization does not establish exclusive microglial synthesis.
- Co-IP, docking and SPR do not establish the physiological binding mode or receptor activation mechanism.
- The paper's functional findings are not evidence of a direct AAT–V-ATPase interaction or lysosomal pH change.
- The public data matrix has not yet been downloaded and reanalyzed by MOLITOR; no new numerical results from CRA048855 are claimed.

## Short conclusion

Feng et al. provide a promising mechanistic bridge: Cnr2 deficiency is associated with stronger Serpina1/AAT responses after α-syn challenge, while AAT attenuates Ca2+/calpain/NLRP3-related outcomes in a CB2-associated manner. For MOLITOR, this elevates AAT/Serpina1 and NLRP3/calpain above speculative V-ATPase links as the next mechanistic branch to test. The lysosomal connection remains open and must be measured directly.
