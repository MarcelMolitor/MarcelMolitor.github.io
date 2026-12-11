# MOL-ECS-002: genome-wide alignment pilot

Date: 2026-12-11

## Inputs
GSE252964; WT SRR27484507 and KO SRR27484501.
The NCBI prefix probe verified 5000 spots per run with 28 nt R1 and 91 nt R2.
Source: https://github.com/MarcelMolitor/MarcelMolitor.github.io/actions/runs/48741111553

## Method
Use HISAT2 with the official UCSC mm10 linear genome index:
https://genome-idx.s3.amazonaws.com/hisat/mm10_genome.tar.gz
Documentation: https://daehwankimlab.github.io/hisat2/manual/

Record index SHA256, tool versions, reference sequence dictionary, available RAM and disk space. Use only a free standard runner; abort if resources are inadequate.
Start with 100000 spots per run, extracted with fastq-dump -X 100000 --split-files. This is a nonrandom technical prefix, not an independent replicate.
Align R2 as single-end cDNA, using splice-aware mapping and retaining multiple reported alignments (not -k 1).
Keep R1 linked by spot identifier, store raw CB/UMI as CR/UR; do not manufacture corrected CB/UB tags.
Sort and index BAM with samtools. Use existing locus audit for primary NH=1 MAPQ>=30 alignments. Report mapping statistics and raw barcode evidence separately.
Verify reference chr4 length and annotated interval coordinates; record strand and CIGAR. Evaluate CDS, terminal exon and post-stop UTR separately.
Do not interpret the absence of reads in a small prefix as evidence of absent expression.

## Interpretation gates
No claim of Cell Ranger reproduction, biological interaction, receptor function, or allele-specific expression.
Barcode matching must be independently checked. Corrected cell assignments and actual knockout breakpoints remain unresolved.
Two pooled libraries are not biological replicates.
The workflow is not yet executed; no new biological results are claimed.
