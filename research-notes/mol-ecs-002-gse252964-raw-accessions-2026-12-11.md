# MOL-ECS-002 — GSE252964 raw sequencing accession audit

2026-12-11 · MOLITOR Research · AI-assisted metadata verification, not peer reviewed.

## Verified accession mapping

Source: [GSE252964](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE252964), BioProject PRJNA1063329.

| Library | GEO sample | SRA experiment |
|---|---|---|
| WT microglia | [GSM8011198](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM8011198) | SRX23155795 |
| CB2 receptor KO microglia | [GSM8011199](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM8011199) | SRX23155796 |

GEO indicates raw data available via SRA. The WT sample records Cell Ranger 7.0.1 and mm10. SRX identifiers designate experiments, not downloadable run accessions.

## Next reproducible verification

Resolve all SRR accessions per SRX with SRA Run Selector or ENA metadata; record library layout, read lengths, file sizes and checksums before downloading. Confirm that cell barcode and UMI reads are retained. Obtain the exact mm10 reference annotation and independently verify targeted Cnr2 allele coordinates. Compare uniquely supported alignments to retained versus deleted regions; preserve molecular barcode information and report ambiguous reads separately.

No FASTQ, BAM, SRR mapping or alignment was verified in this step. No biological interaction or intact CB2 expression is established. The pooled libraries do not provide independent genotype replication.

DE: Die Zuordnung von GEO-Proben zu SRA-Experimenten ist dokumentiert. Die Rohdatenanalyse und die Prüfung der Herkunft des KO-Signals stehen noch aus.

Related: [KO provenance audit](mol-ecs-002-gse252964-ko-provenance-2026-12-11.md).
