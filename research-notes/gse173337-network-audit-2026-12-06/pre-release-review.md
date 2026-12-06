# Pre-release scientific review and proposed abstract

2026-12-06. Draft for author review; no DOI assigned.

## Literature context
The source study (Glia 70, 71–88, 2022; https://doi.org/10.1002/glia.24089; PMID 34499767) reports CB2 involvement in TLR-mediated microglial activation. A subsequent pharmacological study (https://doi.org/10.1038/s41598-023-37702-z, 2023) reports no effect of pharmacological CB2 blockade on the investigated LPS/IFN-gamma activation. Genetic deletion and pharmacological blockade are distinct interventions; the latter study does not directly replicate our CpG versus Poly(I:C) contrast. No novelty or causal claim is warranted.

## Proposed Zenodo description
This research dataset provides an exploratory, reproducible secondary analysis of processed murine microglial RNA-seq data from GEO GSE173337. It estimates the difference between CB2-knockout and wild-type expression contrasts under CpG and Poly(I:C) stimulation using twelve samples, three per genotype/stimulus cell. Approximate Welch-type tests and Benjamini–Hochberg correction are applied separately to two processed representations of the same experiment. The previously reproduced outputs contain 23,995 entries, of which 259 meet q<0.05 in both representations. None of sixteen selected mitochondrial redox transcripts meets both thresholds. The draft includes analysis code, derived tables, sample metadata verification, dependency versions and checksums; original expression matrices are referenced rather than redistributed. These are exploratory computational results, not independent biological replication, evidence of pathway activation, or clinical findings. Biological independence, potential strain confounding, processing effects, and post-selection remain limitations. AI assisted analysis, code and documentation; author review is required.

## Release gates
Sample-label verification and local computational reproduction were previously documented. Individual animal/culture independence remains unresolved. The user previously selected CC BY 4.0 for eligible own research reports and data; software licensing, third-party rights, and approval of this specific release remain pending. No new calculation or independent replication performed in this review. Do not assign or advertise a DOI until deposit is confirmed.
