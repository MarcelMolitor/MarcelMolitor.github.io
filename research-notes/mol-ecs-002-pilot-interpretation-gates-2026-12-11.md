# MOL-ECS-002: pilot interpretation gates
2026-12-11. Written before the outputs of runs 48741896422 and 48742041449 were inspected.

## Barcode comparison
Report exact forward match fraction and non-ACGT UMI fraction per run. Summarize the four technical runs per library with min, max and unweighted mean. Compare ranges and retain the original two-run comparison separately. A difference consistent across technical runs is a library-associated technical observation, not a genotype effect. No inferential p-values treating reads or lanes as independent biological replicates. The historical whitelist checksum is pinned but its identity with the original Cell Ranger reference remains unverified. Prefixes are nonrandom.

## Alignment
Record reference checksum, versions, number of reads, overall mapping percentage, unique high-MAPQ Cnr2 records and region-specific counts. Normalize descriptive read counts by input reads and by mapped reads if available. Do not equate NH=1 among reported alignments with definitive genome uniqueness. HISAT2 pilot is not Cell Ranger reproduction. Region counts may overlap; do not sum them. Missing CB/UB tags are unavailable molecular counts, not zero expression. Inspect CDS and post-stop UTR evidence separately. A zero count in a small prefix is inconclusive.

## Escalation
If high-quality KO Cnr2 reads are observed, retrieve their CIGAR, strand, coordinates, raw R1 barcode and UMI via matching spot identifier, gene overlap and alternative alignment evidence. Verify against original filtered annotation and knockout allele breakpoints before claiming retained transcript. If no informative reads are observed, evaluate expected coverage and increase sampling in bounded stages only after checking resource limits. Do not declare biological interaction or novel discovery on the basis of either pilot.

## Publication
Archive exact logs and structured results with run URLs. Publish limitations alongside measurements. No Zenodo release or validation status change from pilot alone.
