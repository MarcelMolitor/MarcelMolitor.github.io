#!/usr/bin/env Rscript
# Reproducible age-stratified DESeq2 analysis for GSE278449.
# Usage:
# Rscript run_gse278449_sgsh_deseq2.R GSE278449_WT_SgshKO_rnaseq_raw.txt.gz gse278449_sgsh_microglia_manifest.csv results
#
# The GEO sample manifest is based on the public sample titles.
# The script deliberately stops if matrix columns do not match these GSM IDs.
# It matches exact GEO sample titles or GSM accessions; no fuzzy matching.

suppressPackageStartupMessages(library(DESeq2))
args <- commandArgs(trailingOnly=TRUE)
if (length(args) != 3) stop("Usage: Rscript run_gse278449_sgsh_deseq2.R counts.txt[.gz] manifest.csv outdir")
counts_file <- args[1]; manifest_file <- args[2]; outdir <- args[3]
dir.create(outdir, recursive=TRUE, showWarnings=FALSE)

manifest <- read.csv(manifest_file, stringsAsFactors=FALSE, check.names=FALSE)
required <- c("sample_id","genotype","age")
if (!all(required %in% names(manifest))) stop("Manifest requires sample_id, genotype, age.")
if (anyDuplicated(manifest$sample_id)) stop("Duplicate sample IDs in manifest.")
if (anyNA(manifest[,required])) stop("Missing required manifest values.")
if (!all(manifest$genotype %in% c("WT","KO"))) stop("Unexpected genotype label.")
if (!all(manifest$age %in% c("3wk","4mo","8mo"))) stop("Unexpected age label.")

tab <- read.delim(counts_file, check.names=FALSE, stringsAsFactors=FALSE)
if (ncol(tab) < 3) stop("Expected gene ID plus multiple sample columns.")
gene_col <- names(tab)[1]
sample_cols <- names(tab)[-1]
if (!("sample_title" %in% names(manifest))) stop("Manifest requires sample_title from official GEO sample titles.")
# GEO supplementary matrices use sample titles as column names, not GSM accessions.
# Accept exact GSM IDs or exact official sample titles only.
if (all(manifest$sample_id %in% sample_cols)) {
  selected_cols <- manifest$sample_id
  manifest$matrix_column <- manifest$sample_id
} else if (all(manifest$sample_title %in% sample_cols)) {
  selected_cols <- manifest$sample_title
  manifest$matrix_column <- manifest$sample_title
} else {
  writeLines(c("Manifest IDs/titles could not be matched exactly to matrix columns.",
               paste("Expected GSM IDs:",paste(manifest$sample_id,collapse=", ")),
               paste("Expected GEO titles:",paste(manifest$sample_title,collapse=", ")),
               paste("Observed matrix columns:",paste(sample_cols,collapse=", "))),
             file.path(outdir,"SAMPLE_ID_MISMATCH.txt"))
  stop("Baseline samples not found by exact GSM or GEO-title matching.")
}
extra_matrix <- setdiff(sample_cols, selected_cols)
allowed_title_pattern <- "^(SgshKO_aso_grp[12]_(ntc|combo)_rep[1-4]|WT_aso_grp[1-4]_(pbs|ntc|mitf|tfeb|tfe3)_rep[1-4])$"
allowed_gsm <- paste0("GSM",8546797:8546832)
if (length(extra_matrix) && any(!(grepl(allowed_title_pattern,extra_matrix) | extra_matrix %in% allowed_gsm))) {
  writeLines(paste("Unexpected matrix columns:",paste(extra_matrix[!(grepl(allowed_title_pattern,extra_matrix) | extra_matrix %in% allowed_gsm)],collapse=", ")),
             file.path(outdir,"UNEXPECTED_MATRIX_COLUMNS.txt"))
  stop("Unexpected matrix columns; inspect GEO metadata.")
}
writeLines(c("Analysis subset: baseline WT/SgshKO age-series only.",
             paste("Included matrix columns:",paste(selected_cols,collapse=", ")),
             paste("Excluded intervention-arm columns:",paste(extra_matrix,collapse=", "))),
           file.path(outdir,"SAMPLE_SUBSET_AUDIT.txt"))
manifest <- manifest[match(selected_cols, ifelse(manifest$matrix_column %in% manifest$sample_id,manifest$sample_id,manifest$sample_title)),,drop=FALSE]
# Reorder manifest to match selected columns.
manifest <- manifest[match(selected_cols,manifest$matrix_column),,drop=FALSE]
rownames(manifest) <- manifest$sample_id
mat <- as.matrix(tab[,selected_cols,drop=FALSE])

manifest$group <- factor(paste(manifest$genotype,manifest$age,sep="_"),
                         levels=c("WT_3wk","KO_3wk","WT_4mo","KO_4mo","WT_8mo","KO_8mo"))
group_sizes <- as.data.frame(table(manifest$age,manifest$genotype))
write.csv(group_sizes,file.path(outdir,"group_sizes.csv"),row.names=FALSE)
write.csv(manifest,file.path(outdir,"verified_manifest_ordered.csv"),row.names=FALSE)

# Each of the six age/genotype cells must be represented.
if (any(table(manifest$group)==0)) stop("At least one age x genotype cell is empty.")
design_matrix <- model.matrix(~0+group,data=manifest)
if (qr(design_matrix)$rank < ncol(design_matrix)) stop("Design matrix is rank deficient.")
dds <- DESeqDataSetFromMatrix(countData=mat,colData=manifest,design=~0+group)
keep <- rowSums(counts(dds)>=10)>=2
dds <- dds[keep,]
dds <- DESeq(dds)

write.csv(data.frame(gene_id=rownames(counts(dds)),counts(dds,normalized=TRUE),check.names=FALSE),
          file.path(outdir,"normalized_counts.csv"),row.names=FALSE)

write_result <- function(res, filename) {
  x <- as.data.frame(res); x$gene_id <- rownames(x)
  x <- x[,c("gene_id",setdiff(names(x),"gene_id"))]
  x <- x[order(x$padj,na.last=TRUE),]
  write.csv(x,file.path(outdir,filename),row.names=FALSE)
  invisible(x)
}
contrasts <- list(
  KO_vs_WT_3wk=c("group","KO_3wk","WT_3wk"),
  KO_vs_WT_4mo=c("group","KO_4mo","WT_4mo"),
  KO_vs_WT_8mo=c("group","KO_8mo","WT_8mo")
)
for (nm in names(contrasts)) {
  write_result(results(dds,contrast=contrasts[[nm]],alpha=0.05),paste0(nm,".csv"))
}
# Difference in genotype effect between ages:
# (KO-WT at later age) - (KO-WT at 3 weeks).
rn <- resultsNames(dds)
coef_name <- function(level) {
  hits <- rn[grepl(paste0("^group", level, "$"), rn)]
  if (length(hits) != 1) stop("Cannot uniquely identify coefficient for ", level,
                              ". Available coefficients: ", paste(rn, collapse=", "))
  hits
}
wt3 <- coef_name("WT_3wk"); ko3 <- coef_name("KO_3wk")
wt4 <- coef_name("WT_4mo"); ko4 <- coef_name("KO_4mo")
wt8 <- coef_name("WT_8mo"); ko8 <- coef_name("KO_8mo")
write_result(results(dds,contrast=list(c(ko4,wt3),c(wt4,ko3))),
             "difference_in_KO_effect_4mo_vs_3wk.csv")
write_result(results(dds,contrast=list(c(ko8,wt3),c(wt8,ko3))),
             "difference_in_KO_effect_8mo_vs_3wk.csv")

# Basic sample-level QC exports.
vsd <- vst(dds, blind=TRUE)
pca <- plotPCA(vsd, intgroup=c("genotype","age"), returnData=TRUE)
write.csv(pca,file.path(outdir,"PCA_coordinates.csv"),row.names=FALSE)
qc <- data.frame(sample_id=colnames(dds),
                 genotype=colData(dds)$genotype,
                 age=colData(dds)$age,
                 library_size=colSums(counts(dds,normalized=FALSE)))
write.csv(qc,file.path(outdir,"sample_QC_library_sizes.csv"),row.names=FALSE)
write.csv(data.frame(results_name=rn),file.path(outdir,"DESeq2_resultsNames.csv"),row.names=FALSE)

panels <- list(
  MITF_TFE=c("Mitf","Tfeb","Tfe3","Mcoln1","Atp6v1a","Ctsb","Ctsd","Apoe"),
  lysosome=c("Cst7","Lgals3","Cd68","Clec7a","Lamp1","Lamp2","Npc1","Npc2","Clcn7"),
  ECS_GPR=c("Gpr18","Cnr2","Cnr1","Faah","Mgll","Gpr55","Gpr65"),
  inflammation=c("Nlrc5","Stat1","Isg15","Il1b","Tlr2","Nod2","Ifitm1","Rnf213")
)
for (nm in names(panels)) {
  for (contrast_name in names(contrasts)) {
    f <- file.path(outdir,paste0(contrast_name,".csv"))
    x <- read.csv(f,stringsAsFactors=FALSE)
    write.csv(x[x$gene_id %in% panels[[nm]],,drop=FALSE],
              file.path(outdir,paste0("panel_",nm,"_",contrast_name,".csv")),row.names=FALSE)
  }
}
capture.output(sessionInfo(),file=file.path(outdir,"sessionInfo.txt"))
writeLines(c(
  "This script analyzes the supplied GSE278449 temporal microglia matrix.",
  "Confirm count-file provenance, gene annotation, and biological sample identity before interpreting results.",
  "Age groups have small and unequal biological n; especially 4-month groups have n=2 per genotype.",
  "No causal inference about GPR18 or MITF/TFE is possible from this dataset alone.",
  "The script was not executed as part of the repository update."
),file.path(outdir,"INTERPRETATION_LIMITS.txt"))
cat("Completed. Review QC, group sizes, sample provenance and all contrasts before interpretation.\n")
