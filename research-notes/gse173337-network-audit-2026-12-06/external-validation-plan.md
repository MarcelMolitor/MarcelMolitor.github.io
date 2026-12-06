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

## GSE247268 eligibility audit — 2026-12-06

**Decision: descriptive context only; not an independent replication dataset.** The associated primary study (Grabon et al., *Journal of Neuroinflammation* 21:206, 2024; DOI: 10.1186/s12974-024-03202-8) states that its single-nucleus RNA-seq material came from cortex of one P10 C57BL/6 mouse. The methods describe capture of 10,000 nuclei, 8,530 retained nuclei after QC, and Seurat-based clustering/marker annotation. Thus the deposited GSE247268 single-nucleus experiment has no independent animal-level biological replication for a genotype comparison. It is not a CB2 knockout dataset and cannot test CB2-loss effects or genotype-by-TLR interactions.

The dataset can still be useful for a narrow descriptive purpose: inspect whether Cnr2, Gpr55, Gpr18 and lysosome-related transcripts are detected in the annotated microglial nuclei, and document detection rates and cell counts. Treating thousands of nuclei as independent biological replicates would be pseudoreplication. The study's separate adult-mouse LPS experiments used independent animals and RT-qPCR, but those are not the GSE247268 snRNA-seq samples and cannot be substituted for an RNA-seq sample-level replication dataset.

The same paper provides useful biological context, not proof of our hypothesis: CB2 mRNA in microglia decreased at the acute LPS inflammatory peak and rebounded during resolution; in sorted adult microglia, GPR55 and GPR18 transcript levels were not significantly correlated with the inflammatory index. This cautions against assuming a simple monotonic GPR55 inflammatory-response relationship. It does not test CB2 knockout or lysosomal acidification.

**Next analysis if the matrix is retrieved:** annotate microglial cluster IDs from the authors' metadata; report the number of nuclei and detection fraction for each target; show normalized expression distributions descriptively; do not calculate inferential p-values for between-animal effects. If no raw or processed matrix is accessible, retain only the metadata-level conclusion above.

### Sources

- Grabon et al. (2024), full text and methods: https://doi.org/10.1186/s12974-024-03202-8
- GEO accession GSE247268: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE247268

Deutsch: GSE247268 basiert laut Originalarbeit auf Kortexgewebe eines einzelnen P10-Mausindividuums. 8.530 Zellkerne nach Qualitätsfilterung sind keine 8.530 biologischen Replikate. Der Datensatz ist daher nur für deskriptive Zelltyp- und Expressionsnachweise geeignet, nicht für einen CB2-Knockout- oder Genotyp×TLR-Vergleich. Die getrennten adulten LPS-Experimente der Publikation sind RT-qPCR-Experimente und keine unabhängigen snRNA-seq-Replikate dieses GEO-Datensatzes.

## New external triangulation candidate: CRA048855 (published 20 September 2026)

A recent independent study by Feng et al. (Molecular Biomedicine 7:180; DOI 10.1186/s43556-026-00583-5) reports raw and processed RNA-seq data deposited as GSA accession CRA048855. The study compares WT and constitutive Cnr2-knockout mice in an α-synuclein model and reports NAc bulk RNA-seq collected 2 h after fibrillar α-syn exposure. The article reports n=3 or 5 per group for the acute RNA-seq comparison and identifies genotype-associated transcriptional changes, prominently Serpina1-family genes. The study also reports separate primary-microglia and chronic AAV–α-syn experiments, including CB2R-dependent AAT-associated changes and qualitative differences in lysosome-like vesicle profiles.

**Eligibility classification: independent genotype-associated triangulation, not direct replication of the GSE173337 microglia/TLR experiment.** Strengths: a distinct research group, littermate WT/KO comparisons described in the article, multiple biological samples per group, and publicly deposited RNA-seq. Differences: bulk nucleus-accumbens tissue rather than purified microglia; α-syn challenge rather than TLR3/TLR4/TLR9 ligands; acute 2-hour endpoint rather than 16-hour culture; no matched TLR-stimulus factorial design. Thus this dataset may test whether selected lysosomal transcripts (Npc1, Npc2, Lamp1, Lamp2, Ctsb, Ctsd, Atp6v0e1/Atp6v0e2, Vps genes) show genotype-associated patterns in a different neuroinflammatory context, but cannot independently confirm a TLR-dependent microglial mechanism.

**Data status:** accession CRA048855 and public access are stated in the article. The NGDC data portal could not be inspected in this round; sample-level metadata, exact group sizes for each RNA-seq contrast, count matrix format, and raw-file availability have not yet been independently verified. Do not extract numeric expression results from article figures or claim that this dataset has been reanalyzed. Next action: retrieve CRA048855 metadata and processed count matrix, map sample IDs to genotype/treatment, verify animal-level replication and littermate status, then run a prespecified DESeq2 model for genotype, α-syn treatment, and their interaction. Analyze NAc bulk tissue separately from primary microglia. Report gene-level effect sizes and FDR for the predefined lysosomal panel, and clearly label the tissue/context distinction.

### Source
- Feng et al. (2026), DOI: https://doi.org/10.1186/s43556-026-00583-5
- Data availability: GSA CRA048855, https://ngdc.cncb.ac.cn/gsa/browse/CRA048855

Deutsch: CRA048855 ist ein neuer, unabhängiger Datensatz für eine vorsichtige externe Einordnung: WT- und Cnr2-Knockout-Mäuse, α-Synuclein-Modell, RNA-Seq aus Nucleus accumbens. Er ist wegen Bulk-Gewebe, anderem Stimulus und anderem Zeitpunkt keine direkte Replikation des Mikroglia-TLR-Experiments. Die Roh-/Zähldaten und Probenmetadaten müssen vor jeder eigenen Auswertung noch geprüft werden.

## CRA048855 retrieval workflow — metadata first

The GSA short data link (https://ngdc.cncb.ac.cn/gsa/s/Ew20X8gd) was not directly inspectable through the browser in this review. This is an access limitation of the current review, not evidence that the data are unavailable. A documented public retrieval route is the iSeq tool (Chao et al., Bioinformatics 2024; https://github.com/BioOmics/iSeq). Its documentation states that for GSA accessions it retrieves run metadata via GSA getRunInfo and supplements project-level Sample/Experiment/Run sheets via exportExcelFile. The documented metadata-only option is `-m`; the project workbook is named `CRA*.metadata.xlsx`. The iSeq project changelog notes a 2026-10-13 v2.0.0 update for GSA bucket detection and download-link reconstruction, so use a current release (at least v2.0.0), not an older cached script.

### Safe first pass (Windows 11)

1. Use WSL2 or another supported Bash environment for iSeq; do not assume the Bash script runs natively in PowerShell.
2. Install/update iSeq from the official repository and verify the installed version is at least 2.0.0.
3. Run metadata-only retrieval first: `iseq -i CRA048855 -m`.
4. Inspect the resulting run CSV and project XLSX (Sample, Experiment, Run sheets). Join run → experiment → sample identifiers and extract genotype, treatment, tissue, library layout, run accession, and biological replicate identifiers.
5. Reconcile all sample counts against the article and supplementary methods. Distinguish biological samples from sequencing lanes/runs; multiple runs for one sample are technical, not biological, replicates.
6. Only after metadata audit, inspect file sizes and checksums; then decide whether to download raw FASTQ or use a verified processed count matrix if one is supplied.

Do not start a full FASTQ download before the sample sheet, total data volume, and available disk space are known. Do not invent sample assignments from figure labels. Preserve downloaded metadata, tool version, retrieval date, checksums, and exact commands in the analysis archive.

### Retrieval status

- Browser access to the GSA short link: not inspectable in this review.
- iSeq-based metadata retrieval: documented route identified; **not yet executed**.
- Sample-level replication and count matrix: still unverified.
- MOLITOR expression reanalysis: not performed.

### Retrieval references

- iSeq official repository and GSA metadata/download documentation: https://github.com/BioOmics/iSeq
- Chao et al. (2024), iSeq: https://doi.org/10.1093/bioinformatics/btae641
- GSA CRA048855 data link: https://ngdc.cncb.ac.cn/gsa/s/Ew20X8gd

## MOLITOR metadata audit helper added

A small inventory script is now committed at `audit_cra_metadata.py`. After obtaining the two iSeq metadata files, run:

```bash
python audit_cra_metadata.py CRA048855.metadata.csv CRA048855.metadata.xlsx
```

It inventories workbook sheets, headers, identifier duplication, and likely grouping fields, then writes a text report and CSV inventory. It deliberately does not infer animal-level n from run rows or perform expression statistics. This is a quality-control aid, not a substitute for checking the publication and the actual Sample → Experiment → Run relationships.

Repository file: https://github.com/MarcelMolitor/MarcelMolitor.github.io/blob/main/research-notes/gse173337-network-audit-2026-12-06/audit_cra_metadata.py

**Execution status:** script committed, not yet run because the CRA048855 metadata files are not present in the current workspace. No metadata or count data are claimed as downloaded.
