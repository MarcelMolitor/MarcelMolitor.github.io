# MOL-ECS-002 — GSE252964 Cnr2 knockout provenance and read-specificity audit

2026-12-11 · Marcel Molitor / MOLITOR Research · AI-assisted targeted primary-source audit. Not peer reviewed.

## Documented source facts

- Moe et al., J Clin Invest 2024;134(11):e175205, [DOI 10.1172/JCI175205](https://doi.org/10.1172/JCI175205), Methods “Mice”: the floxed reporter allele encompasses exon 3 including the 3′ UTR; global knockout animals were derived by CMV-Cre crossing. This is the global recipient-KO group used for the sequencing comparison in Fig. 7A–D, distinct from the conditional microglial KO in Fig. 7E–L.
- [Supplemental methods, pp. 8–9 (PDF)](https://jci.org/articles/view/175205/sd/pdf/render/1): the WT/KO comparison used sorted viable recipient H2Kb-positive, CD45-low, CD11b-positive cells, pooled from five mice per library. The WT/KO libraries used 10x 3′ v3 chemistry; authors processed reads with Cell Ranger 7.0.1 against mouse mm10 2020-A reference.
- The sorting strategy makes donor-derived contamination a constrained alternative explanation rather than an assumed cause. It does not prove recipient origin for every RNA molecule or exclude ambient RNA, doublets, sorting leakage or mapping/reference effects.

## Archived counts (not new alignment)

From [the source result](mol-ecs-002-gse252964-codetection-results.json), QC ≥200 genes, ≤20% mitochondrial UMI:

| Pool | n | Cnr2 ≥1 UMI | Cnr2 ≥2 UMI | Gpr55 ≥1 UMI |
|---|---:|---:|---:|---:|
| WT | 3137 | 952 (30.35%) | 400 (12.75%) | 6 |
| KO | 2716 | 1001 (36.86%) | 513 (18.89%) | 8 |

Counts are barcode-level observations from two pooled libraries, not replicate-level genotype effects. The KO feature anomaly persists at ≥2 UMI. The 3′ chemistry and documented deletion mean that a Cnr2 feature count cannot be assumed to represent intact receptor transcripts. The archived analysis used gene-symbol counts from feature-barcode matrices, which contain no read alignment positions or molecular origin assignments.

## Decision and next verification

1. Verify canonical Cnr2 feature ID and annotation for mm10 2020-A, exact targeted allele boundaries, and independent published allele diagram; do not equate gene symbols with isoforms.
2. Confirm GSM8011198/1199 sample metadata and raw-sequencing accessions; retain checksums. Obtain FASTQ/BAM or the alignment files and count uniquely supported Cnr2 reads by exon, 3′ UTR, genomic coordinates, strand and MAPQ in both libraries. Distinguish spliced/retained sequence from reads aligned to the deleted region. No read-level verification yet conducted here.
3. If molecular data permit, inspect allele-informative recipient versus donor markers and ambient/doublet indicators. Sorting gate constraints should inform—not replace—these tests.
4. Do not interpret Cnr2-positive KO barcodes as functioning CB2 or estimate CB2–GPR55 interactions until provenance is resolved. Prioritize WT and independent validated protein or functional studies.

DE: Der Primärquellenabgleich stellt klar, dass eine globale Empfänger-KO-Gruppe mit 3′-Sequenzierung verwendet wurde. Die Herkunft der Cnr2-Reads bleibt ungeklärt. Kein Nachweis einer Wechselwirkung, keine Aussage über Fehlverhalten der Studienautoren. Die [Tiefengruppen-Auswertung](mol-ecs-002-gse252964-depth-leverage-2026-12-11.md) bleibt eine rein deskriptive Referenzrechnung.

Status: MOL-ECS-002 unresolved.
