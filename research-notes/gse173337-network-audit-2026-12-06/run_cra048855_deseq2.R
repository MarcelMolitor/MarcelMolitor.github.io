#!/usr/bin/env Rscript
# CRA048855 analysis runner. Requires verified raw integer counts + sample manifest.
# Usage:
# Rscript run_cra048855_deseq2.R counts.tsv manifest.csv results_dir
#
# counts.tsv: first column gene_id, remaining columns are sample IDs.
# manifest.csv: sample_id, genotype (WT/KO), treatment (PBS/alpha_syn).
# Optional: batch column. One row must represent one biological sample.

suppressPackageStartupMessages({
  library(DESeq2)
})

args <- commandArgs(trailingOnly = TRUE)
if (length(args) != 3) {
  stop("Usage: Rscript run_cra048855_deseq2.R counts.tsv manifest.csv results_dir")
}
counts_file <- args[[1]]
manifest_file <- args[[2]]
outdir <- args[[3]]
dir.create(outdir, recursive = TRUE, showWarnings = FALSE)

manifest <- read.csv(manifest_file, stringsAsFactors = FALSE, check.names = FALSE)
counts_df <- read.delim(counts_file, check.names = FALSE, stringsAsFactors = FALSE)

required <- c("sample_id", "genotype", "treatment")
missing_cols <- setdiff(required, names(manifest))
if (length(missing_cols)) stop("Manifest missing columns: ", paste(missing_cols, collapse=", "))
if (anyDuplicated(manifest$sample_id)) stop("Duplicate sample_id in manifest; resolve technical runs vs biological samples first.")
if (!all(c("WT", "KO") %in% unique(manifest$genotype))) stop("Both WT and KO groups are required.")
if (!all(c("PBS", "alpha_syn") %in% unique(manifest$treatment))) stop("Both PBS and alpha_syn groups are required.")
if (anyNA(manifest[, required]) || any(manifest$sample_id == "")) stop("Missing values in required manifest fields.")
if (!"gene_id" %in% names(counts_df)) stop("Counts file must contain a gene_id column.")
if (anyDuplicated(counts_df$gene_id)) stop("Duplicate gene_id rows; resolve annotation/aggregation before analysis.")

count_samples <- setdiff(names(counts_df), "gene_id")
if (!setequal(count_samples, manifest$sample_id)) {
  stop("Count columns and manifest sample_id values do not match exactly. Do not silently drop or reorder samples.")
}
manifest <- manifest[match(count_samples, manifest$sample_id), , drop=FALSE]
rownames(manifest) <- manifest$sample_id

count_mat <- as.matrix(counts_df[, count_samples, drop=FALSE])
storage.mode(count_mat) <- "numeric"
if (any(!is.finite(count_mat)) || any(count_mat < 0)) stop("Counts must be finite, non-negative raw counts.")
if (any(abs(count_mat - round(count_mat)) > 1e-8)) stop("Counts are not integers. Do not use TPM/FPKM/normalized values with DESeq2.")
storage.mode(count_mat) <- "integer"
rownames(count_mat) <- counts_df$gene_id

manifest$genotype <- factor(manifest$genotype, levels=c("WT", "KO"))
manifest$treatment <- factor(manifest$treatment, levels=c("PBS", "alpha_syn"))
manifest$group <- interaction(manifest$genotype, manifest$treatment, sep="_", drop=TRUE)
group_sizes <- as.data.frame(table(manifest$genotype, manifest$treatment))
write.csv(group_sizes, file.path(outdir, "group_sizes.csv"), row.names=FALSE)
write.csv(manifest, file.path(outdir, "verified_manifest_ordered.csv"), row.names=FALSE)

if (any(table(manifest$group) < 2)) {
  stop("At least one genotype x treatment cell has fewer than 2 biological samples; stop for design review.")
}

use_batch <- "batch" %in% names(manifest) && length(unique(manifest$batch[!is.na(manifest$batch) & manifest$batch != ""])) > 1
if (use_batch) {
  if (anyNA(manifest$batch) || any(manifest$batch == "")) stop("Batch column exists but has missing values.")
  manifest$batch <- factor(manifest$batch)
  design_formula <- ~ batch + genotype + treatment + genotype:treatment
} else {
  design_formula <- ~ genotype + treatment + genotype:treatment
}

model_matrix <- model.matrix(design_formula, data=manifest)
write.csv(data.frame(term=colnames(model_matrix)), file.path(outdir, "design_matrix_terms.csv"), row.names=FALSE)
if (qr(model_matrix)$rank < ncol(model_matrix)) stop("Design matrix is rank-deficient; do not fit confounded effects.")

dds <- DESeqDataSetFromMatrix(countData=count_mat, colData=manifest, design=design_formula)
keep <- rowSums(counts(dds) >= 10) >= 2
dds <- dds[keep, ]
dds <- DESeq(dds)

norm <- counts(dds, normalized=TRUE)
write.csv(data.frame(gene_id=rownames(norm), norm, check.names=FALSE),
          file.path(outdir, "normalized_counts.csv"), row.names=FALSE)

# Interaction: does alpha-syn response differ between KO and WT?
rn <- resultsNames(dds)
interaction_name <- grep("genotypeKO.treatmentalpha_syn", rn, value=TRUE)
if (length(interaction_name) != 1) {
  writeLines(rn, file.path(outdir, "DESeq2_resultsNames.txt"))
  stop("Could not uniquely identify genotype x treatment interaction coefficient. Inspect resultsNames.")
}
res_interaction <- results(dds, name=interaction_name, alpha=0.05)
res_ko_alpha <- results(dds, contrast=list(c("genotype_KO_vs_WT", "genotypeKO.treatmentalpha_syn")), alpha=0.05)

write_result <- function(res, filename) {
  tab <- as.data.frame(res)
  tab$gene_id <- rownames(tab)
  tab <- tab[, c("gene_id", setdiff(names(tab), "gene_id"))]
  tab <- tab[order(tab$padj, na.last=TRUE), ]
  write.csv(tab, file.path(outdir, filename), row.names=FALSE)
  invisible(tab)
}
all_interaction <- write_result(res_interaction, "DESeq2_interaction_all_genes.csv")
all_ko_alpha <- write_result(res_ko_alpha, "DESeq2_KO_vs_WT_alpha_syn_all_genes.csv")

# Gene-symbol panels are extracted only when gene_id values are symbols.
panels <- list(
  Serpina1=c("Serpina1a","Serpina1b","Serpina1c","Serpina1d"),
  inflammasome=c("Nlrp3","Pycard","Casp1","Il1b","Il18"),
  lysosome=c("Lamp1","Lamp2","Laptm5","Ctsb","Ctsd","Ctsl","Npc1","Npc2"),
  ECS=c("Cnr2","Cnr1","Faah","Naaa","Mgll","Dagla","Daglb","Gpr55","Gpr18")
)
for (nm in names(panels)) {
  write.csv(subset(all_interaction, gene_id %in% panels[[nm]]),
            file.path(outdir, paste0("panel_", nm, "_interaction.csv")), row.names=FALSE)
  write.csv(subset(all_ko_alpha, gene_id %in% panels[[nm]]),
            file.path(outdir, paste0("panel_", nm, "_KO_vs_WT_alpha_syn.csv")), row.names=FALSE)
}

capture.output(sessionInfo(), file=file.path(outdir, "sessionInfo.txt"))
writeLines(c(
  "Analysis completed on supplied files.",
  "This script does not verify animal identity, littermate matching, or sample annotations.",
  "Those must be source-verified before interpreting results.",
  "Bulk NAc results are tissue-level, not microglia-specific."
), file.path(outdir, "INTERPRETATION_LIMITS.txt"))
cat("Completed. Review QC, group sizes, design matrix and metadata before interpreting contrasts.\n")
