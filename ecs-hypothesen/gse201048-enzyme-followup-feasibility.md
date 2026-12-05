# GSE201048 enzyme co-detection feasibility

Candidate third dataset, not yet validated. Public GEO record: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE201048 . Study reports 85,780 single cells in epileptic brain tissue using CITE-seq; not a microglia-only denominator. Existing matrix schema audit run 47449212944 records 11 samples GSM6049632–GSM6049642, six patient prefixes P1–P6, Cell Ranger 4.1.1, Hg19 and 33 MTX/TSV archive members. GEO metadata describes a processed RDS with raw counts and clustering information; actual RDS accessibility and contents remain unverified.

## Gates before endpoint extraction
1. Locate processed RDS, verify checksum, RNA raw count assay and unique feature mapping; exclude ADT from RNA totals.
2. Verify author-provided microglia identities and unambiguous barcode-to-sample mapping; compare against original MTX matrices. Do not select cells based on target genes.
3. Map repeated tissue samples to patient prefixes; avoid treating 11 samples as 11 independent donors. Verify study overlap with earlier cohorts where possible.
4. Freeze primary NAPEPLD–FAAH and secondary DAGLB–MGLL, original RNA depth >=1000, coarse pair-excluded bins [0,1000,2000,4000,8000,16000], fine and >=2000 sensitivity. Within-sample conditional expectation; aggregate patient-level contributions and leave-one-patient-out. Report sparse support and missing features explicitly.
5. If annotations or count provenance cannot be verified, stop before interpreting co-detection. No biological activity or significance inference.

No new expression endpoints extracted in this feasibility step. Cohort independence unresolved. Existing audit: gpr55-external-matrix-schema-results.json.
