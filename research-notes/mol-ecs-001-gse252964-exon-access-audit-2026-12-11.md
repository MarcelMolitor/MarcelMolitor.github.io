# MOL-ECS-001 — Cnr2 allele and read-access audit

2026-12-11 · Exploratory data-provenance check · Marcel Molitor / MOLITOR Research · AI-assisted · Not peer reviewed.

Moe et al. [10.1172/JCI175205](https://doi.org/10.1172/JCI175205) describes constitutive deletion of exon 3 including 3′ UTR and reporter using Cre. Original construct [10.1186/s12974-018-1174-9](https://doi.org/10.1186/s12974-018-1174-9) confirms this design. Other Cnr2 alleles differ; do not transfer their residual transcript patterns to this allele. Exon numbering depends on transcript annotation.

Actual downloaded ENA manifest: https://www.ebi.ac.uk/ena/portal/api/filereport?accession=PRJNA1063329&result=read_run&fields=run_accession,experiment_accession,sample_accession,library_layout,read_count,base_count,fastq_ftp,fastq_bytes&format=tsv. Verified feature row ENSMUSG00000062585 Cnr2 Gene Expression in both GEO matrices. No exon-specific rows.

| pool | experiment | runs | ENA read_count sum | paired FASTQ bytes |
|---|---|---|---:|---:|
| WT | SRX23155795 | SRR27484505–08 | 228301594 | 14182886241 |
| KO | SRX23155796 | SRR27484501–04 | 229092423 | 14218626830 |

Four runs are technical partitions of one BioSample per pool, not biological replicates. Second files alone 18,882,204,463 bytes in total. Both paired sets 28,401,513,071 bytes (decimal GB 28.4), exceeding available local storage (~4.6 GiB). Direct HEAD against KO R2 gave HTTP 200 with declared size; bounded Range GET and subsequent ordinary GET on one run per pool returned HTTP 404. No sequence data was obtained; no exon coverage calculated. Ensembl lookup timed out; RefSeq NM_009924.5 was retrieved via NCBI EFetch, CDS transcript positions 247–1290 (1-based); this 2026 reference is not a verified match to original mm10 Cell Ranger annotation.

DE: Die Genstruktur und Laufzuordnung sind bestätigt; die Ursache der Cnr2-UMIs bleibt offen. Für die eigentliche Analyse benötigt man die exakt verwendete mm10/GTF-Version und ausgerichtete Reads, idealerweise mit Zellbarcode/UMI und Donor-/Recipient-Genotyp. Vergleiche Abdeckung innerhalb der deletierten Region, außerhalb der Region und mögliche Junctions; prüfe Mehrfachmapping, Ambient RNA und Zellherkunft. Keine funktionelle Rezeptoraussage. EN: Raw read retrieval failed in this environment despite accessible metadata. No exon-level result, no claim of erroneous knockout; one pool per genotype remains non-inferential. This closes the access audit only. 

[Python](mol-ecs-001-gse252964-exon-manifest.py) · [JSON](mol-ecs-001-gse252964-exon-manifest-results.json).
