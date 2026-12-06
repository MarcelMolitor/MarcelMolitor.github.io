# External validation plan — 2026-12-06

Status: candidate datasets identified; no external expression analysis completed.

- [GSE252964](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE252964): single-cell RNA-seq of sorted microglia from WT versus CB2R-null GVHD recipients. Highest priority for genotype comparison, but disease context differs from GSE173337.
- [GSE60903](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE60903): CB2-associated neuroinflammation study involving an Alzheimer mouse model; confirm expression sample design and platform before analysis.
- [GSE247268](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE247268): single-nucleus RNA-seq associated with CB2 expression mapping; supplementary context, not yet established as a knockout replication dataset.

Eligibility: verify independent biological replicate IDs, genotype, tissue and cell type, treatment, batch, age/sex where available, and gene detection. For single-cell data aggregate counts by independent biological sample and microglial population; never treat individual cells as independent animals. If donor-level replication or Gpr55 detection is inadequate, restrict to descriptive results. Primary target Atp6v0e2; secondary Rab7, Ctsd, Ctsz. Evaluate WT–KO correlation differences with uncertainty, controlling for Gpr65 only when sample size permits. Record exclusions and null results. Distinct disease contexts constitute external triangulation rather than exact replication.

Source access: GEO search records identified the studies; direct full accession page retrieval for GSE252964 and GSE60903 was blocked by browser verification. No sample-level matrices were inspected in this round. No external validation claim.

Deutsch: Externe Kandidatendatensätze identifiziert. Biologische Replikate, Metadaten und Genexpression müssen vor einer statistischen Auswertung überprüft werden.

## Eligibility audit — 2026-12-06 (verified GEO records and primary paper)

### GSE252964: not eligible for inferential replication

GEO lists four samples overall, including exactly one sorted microglia WT library (GSM8011198) and one sorted microglia CB2R-null library (GSM8011199). The primary paper reports that the sorted microglia were pooled from five brains per group before sequencing (n=5 mice/group pooled into one sample per genotype). Thus the biological replicate count available for a sample-level WT-versus-knockout comparison is one pooled library per genotype, not five independent replicates. Cell-level differential tests would be pseudoreplication if cells were treated as independent animals. The dataset may be used for descriptive cell-state or gene-detection inspection only; it cannot provide inferential validation of genotype-associated Atp6v0e2/Gpr55/Gpr65 effects.

### GSE60903: not eligible for CB2-genotype replication

GEO lists nine primary-microglia microarray samples: three IL-4, three LPS/IFNγ and three unstimulated samples. The listed sample design contains no CB2+/+ versus CB2−/− genotype contrast. Although the paper title concerns CB2 deficiency in an Alzheimer mouse model, this particular nine-sample expression series is a stimulation experiment and cannot validate a CB2-knockout effect. It may be relevant only for descriptive stimulus-response context, subject to platform probe mapping and access to processed values.

### Decision and next steps

Neither GSE252964 nor GSE60903 is an eligible independent, inferential replication dataset for the current genotype-associated coexpression claim. GSE252964 is the closer biological context but is limited to one pooled sample per genotype; GSE60903 has stimulus groups but no genotype contrast in the GEO sample set. GSE247268 remains unverified and must not be described as a replication candidate until its sample-level genotype and biological replicate structure are inspected. Continue searching for a dataset with independent animal-level WT and Cnr2/CB2-null microglia samples, ideally across matched TLR-stimulus conditions. If no eligible dataset exists, report the replication gap transparently rather than relaxing the replicate requirement.

### Sources

- GEO GSE252964 series and sample records: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE252964
- GEO GSE60903 series: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE60903
- Moe et al. / primary GVHD microglia paper, including pooled-brain design and scRNA-seq methods: https://pmc.ncbi.nlm.nih.gov/articles/PMC11142740/
- GEO sample GSM8011198 (WT microglia) and GSM8011199 (CB2R-null microglia): https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM8011198 and https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM8011199

Deutsch: Die Metadatenprüfung zeigt, dass GSE252964 nur je eine gepoolte Bibliothek für WT und CB2R-Knockout enthält; GSE60903 enthält neun Stimulationsproben ohne ausgewiesenen CB2-Genotypvergleich. Keiner der beiden Datensätze ist daher eine unabhängige inferenzstatistische Replikation. GSE247268 bleibt ungeprüft. Die biologische Replikation muss mit geeigneten unabhängigen Tierproben gesucht werden.
