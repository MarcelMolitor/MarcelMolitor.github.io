# Zenodo release candidate — metadata and provenance audit

Status: draft, not deposited or assigned a DOI. 2026-12-06.

Proposed title: Reproducible exploratory analysis of CB2 genotype-by-stimulus transcriptional contrasts in murine microglia (GSE173337)
Creator: Marcel Molitor; ORCID 0009-0001-4573-3131.
Version: 0.1.0 draft. Language: English, with German summary. Resource type: dataset with analysis scripts and technical report.
Proposed license: CC BY 4.0 for original report and eligible derived tables only. Original GEO matrices are not redistributed in the proposed package. Code licensing must be explicitly confirmed before release.
Keywords: endocannabinoid system, CNR2, CB2, microglia, transcriptomics, TLR3, TLR9, reproducibility.
Source: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE173337 ; https://www.ncbi.nlm.nih.gov/bioproject/PRJNA725205 ; https://doi.org/10.1002/glia.24089
Design cross-check: original publication reports primary neonatal murine microglia, 16 h stimulation, control WT n=6 and KO n=3, LPS/IFN-gamma, Poly(I:C), CpG each WT n=3 and KO n=3. Total 27. The primary contrast uses the 12 CpG and Poly(I:C) samples. Individual sample identifiers and biological independence are not fully audited in this round.
Rights source: https://www.ncbi.nlm.nih.gov/geo/info/disclaimer.html . GEO does not impose distribution restrictions but third-party rights may apply; link to originals rather than bundle them.

Proposed abstract: This exploratory secondary analysis compares CB2 genotype-associated expression differences between CpG and Poly(I:C) stimulation using two processed representations of GSE173337. Prior local end-to-end reruns reported 23,995 entries and 259 entries meeting nominal BH q<0.05 in both representations. No redox panel gene met both thresholds. Both representations derive from the same experiment; this is computational reproducibility, not independent replication. The contrast is computed from processed data with approximate Welch-type inference, not raw-count differential expression. Biological independence, batch handling, and study-wide post-selection remain limitations. No clinical or causal claims.

Release checklist: verify individual GEO sample IDs and group assignments; check complete code and output archive; clarify software license and attribution; include AI-assisted analysis/documentation disclosure; validate metadata and checksums; obtain explicit release approval; deposit only if authorized access available; verify DOI before ORCID or social announcements.

## Local release candidate package
Created and tested on 2026-12-06: MOLITOR_GSE173337_release_v0.1.0_DRAFT.zip (11 files, 1,711,953 bytes). SHA256: 588d59a587eced510a3286a62b64abe58cf9c8af775893b3ee3b05e38d6eca63. Includes two scripts, two derived CSV tables, two execution logs, README, pinned dependency versions, draft metadata, input hashes and package manifest. Original matrices excluded. Both scripts rerun successfully; both output tables agree with prior outputs at rtol=1e-10, atol=1e-12. Genome-wide table 23,995 rows; 259 meet both q thresholds; 177 lognorm q values missing due to nonfinite tests. ZIP integrity test passed. Scope limited to genome-wide contrast and redox follow-up, not the entire network research program. Local package only, not uploaded to GitHub or Zenodo. Individual sample accession mapping, biological independence, rights and code license, author review and explicit release approval remain pending. AI-assisted analysis/code/documentation disclosed in package README.
