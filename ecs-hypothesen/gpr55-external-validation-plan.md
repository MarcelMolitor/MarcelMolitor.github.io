# GPR55 external validation plan

Post-discovery exploratory follow-up; no external expression outcomes inspected here.

## Candidates
- Sankowski et al. 2019, DOI 10.1038/s41593-019-0532-y, GEO GSE135437. https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE135437 . Public 24.6 MB TAR of TSV files. GSM4008975 and GSM4008979 describe transcript estimates converted from UMIs via binomial statistics. Do not treat these as raw UMI counts or apply hypergeometric rarefaction to them. Candidate for cross-platform detection only, pending original cell annotation and donor mapping. Code: https://github.com/rsankowski/sankowski-et-al-microglia .
- Patel et al. 2022, DOI 10.1111/acel.13606, https://pubmed.ncbi.nlm.nih.gov/35388616/ . Uses 10x v2 and v3; verify access to integer count matrices, per-library chemistry, donor IDs and original cell labels before analysis. Exclude reused Olah cells from independent cohort.
- Human microglial state dynamics in AD progression, https://compbio.mit.edu/microglia_states/ . Single-nucleus data, 194k profiles across 443 subjects, chemistry metadata reported. Separate assay-specific replication; do not pool with whole-cell data. Check overlap with discovery cohort.

## Gates
Verify donor/cohort independence (unknown overlap is not confirmed independence), assay, data scale, gene identifier mapping, cell annotation provenance, donor and chemistry identifiers. Archive checksums and manifest before inspecting target outcomes. Primary descriptive endpoint: donor-level GPR55 detection fraction among annotated microglia; CNR1/CNR2 secondary. For genuine integer raw UMI counts only, use fixed 1000 and 2000 UMI rarefaction and equal donor weighting; for converted transcript estimates report assay-specific detection without raw UMI rarefaction. Report all eligible donors and missing genes, never conflate zero with missing. For chemistry contrast require at least three eligible independent donors per chemistry, otherwise feasibility only. No causal inference; matched donor chemistry libraries preferred. Do not assume donor independence or access until checked.
