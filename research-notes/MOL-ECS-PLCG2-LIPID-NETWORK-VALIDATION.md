# PLCG2-dependent lipid network — validation candidates
Date: 2026-12-07. Status: literature and data availability audit, not a new experimental finding.

The 2021 primary study (https://pmc.ncbi.nlm.nih.gov/articles/PMC8522274/) reports 1811 differentially expressed features in mouse Plcg2-null microglia (892 increased, 919 decreased; fold change >1.5, adjusted p<0.01). Daglb and Dgke were reduced, Mboat7 increased; lysosomal markers Ctsd, Ctsl and Ctsk decreased while interferon-response markers increased. The authors propose redistribution of arachidonate supply toward PLA2G4A. Supplementary datasets S1 and S2 are listed as pnas.2112971118.sd01.xlsx and pnas.2112971118.sd02.xlsx. Their contents have not yet been downloaded or independently analyzed.

Independent human validation candidates:
- GSE144120: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE144120 — PLCG2/TREM2 perturbation and myelin challenge, associated Nature Neuroscience article https://www.nature.com/articles/s41593-020-0650-6.
- GSE308813: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE308813 — human iPSC microglia with PLCG2 P522R, M28L and KO; GEO lists a processed raw count CSV gzip.

Hypothesis: PLCG2 loss may change relative contributions of DAGLB/MGLL and PLA2G4A pathways to arachidonic acid metabolism alongside lysosomal and interferon transcriptional changes. Test in species-specific models; do not infer metabolic flux from mRNA. Prespecified markers: PLCG2, TREM2, DAGLB, MGLL, PLA2G4A, DGKE, MBOAT7, ABHD6, ABHD12, FAAH, CNR2, GPR18, CTSD, CTSL, CTSK, ISG15, STAT1, CXCL10. Validate sample design and batch structure before inference; compare genotype contrasts separately and report uncertainty and FDR.

The December 2026 study DOI 10.1126/scisignal.aee6142 remains relevant, but a matching Dryad deposit was not verified in the current search. Do not claim access to its raw lipidomics data or independent reproduction.
