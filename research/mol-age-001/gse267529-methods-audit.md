# GSE267529 — source methods audit

Date: 2026-12-11. Sources: https://pmc.ncbi.nlm.nih.gov/articles/PMC11155174/ (Kang et al., 2024, DOI 10.1186/s12974-024-03130-7, Bulk RNA sequencing and pathway analyses); https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE267529.

Verified: 20 mice, five per age/sex group; isolated hippocampal microglia, bulk RNA-seq, 4 and 25 months. SMART-Seq V4 and Nextera XT, NovaSeq 6000, single-end 75 bp, mm10, STAR 2.7.7a. Published analysis used R 3.6.3, DESeq2 1.26.0, minimum six counts across samples and FDR <0.05. Authors report sex-stratified old-vs-young comparisons and provide additional file 1 tables c–h. These tables could benchmark our future reanalysis but are derived from the same cohort, not an independent replication of it. Target-gene values were not inspected.

Open: precise gene annotation release, count quantification details, individual RIN and batch/lane covariates, full sample-level metadata, external gene identifier verification and applicable analysis approval. Do not equate reported sequencing depth with assigned gene counts. Do not assume missing batch information means no batch effect. No inferential analysis authorized by this audit. Preserve previously specified nine-gene panel, primary Abhd6 comparison and exploratory extensions. Original method is a benchmark, not an automatic amendment to prospective protocol.
