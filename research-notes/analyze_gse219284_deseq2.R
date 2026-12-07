#!/usr/bin/env Rscript
suppressPackageStartupMessages(library(DESeq2))
args <- commandArgs(trailingOnly=TRUE)
base <- if (length(args)) args[1] else "data/GSE219284"
counts_file <- file.path(base,"human_counts_matrix.tsv")
meta_file <- file.path(base,"sample_metadata.tsv")
counts_df <- read.delim(counts_file,check.names=FALSE,stringsAsFactors=FALSE)
meta <- read.delim(meta_file,check.names=FALSE,stringsAsFactors=FALSE)
stopifnot(all(meta$sample %in% colnames(counts_df)))
genes <- toupper(counts_df$gene)
mat <- as.matrix(counts_df[,meta$sample,drop=FALSE])
storage.mode(mat) <- "integer"
# Combine duplicate gene symbols, if any, before DESeq2 modelling.
mat <- rowsum(mat,group=genes,reorder=FALSE)
mat <- mat[rowSums(mat)>=10,,drop=FALSE]
rownames(meta) <- meta$sample
marker <- c("CNR1","CNR2","GPR18","GPR55","FAAH","MGLL","NAPEPLD","DAGLA","DAGLB",
"ABHD6","ABHD12","TRPV1","TRPV2","TRPV3","TRPV4","TRPA1","PPARA","PPARG",
"MITF","TFEB","TFE3","CTSB","CTSD","CTSL","CTSS","CST7","LAMP1","LAMP2","GPNMB",
"CD63","NPC1","NPC2","ATP6V1A","ATP6V1B2","ATP6V0D1",
"P2RY12","TMEM119","CX3CR1","AIF1","CSF1R","HEXB","C1QA","C1QB","C1QC","APOE","TREM2","SPP1","LPL","TYROBP")
all_out <- list()
for (tm in c("1w","4w")) {
  keep <- meta$time==tm
  m <- droplevels(meta[keep,])
  m$treatment <- factor(m$treatment,levels=c("vehicle","apoe","trem2"))
  x <- mat[,m$sample,drop=FALSE]
  dds <- DESeqDataSetFromMatrix(countData=x,colData=m,design=~treatment)
  dds <- DESeq(dds,quiet=TRUE)
  for (tr in c("apoe","trem2")) {
    res <- results(dds,contrast=c("treatment",tr,"vehicle"),alpha=0.05)
    tab <- as.data.frame(res)
    tab$gene <- rownames(tab)
    tab$treatment <- toupper(tr)
    tab$time <- tm
    tab$marker_panel <- tab$gene %in% marker
    tab <- tab[,c("gene","treatment","time","baseMean","log2FoldChange","lfcSE","stat","pvalue","padj","marker_panel")]
    all_out[[paste(tr,tm,sep="_")]] <- tab
    marker_rows <- tab[tab$marker_panel,,drop=FALSE]
    write.csv(marker_rows,file.path(base,paste0("DESeq2_",toupper(tr),"_",tm,"_markers.csv")),row.names=FALSE)
    cat("DESEQ2_MARKERS",tr,tm,jsonlite::toJSON(marker_rows,auto_unbox=TRUE,na="null"),"\n")
  }
}
out <- do.call(rbind,all_out)
write.csv(out,file.path(base,"DESeq2_all_genes_all_contrasts.csv"),row.names=FALSE)
writeLines(capture.output(sessionInfo()),file.path(base,"DESeq2_sessionInfo.txt"))
cat("DESEQ2_SUMMARY",jsonlite::toJSON(list(genes_tested=length(unique(out$gene)),contrasts=unique(paste(out$treatment,out$time)),FDR05_markers=sum(out$marker_panel & !is.na(out$padj) & out$padj<0.05)),auto_unbox=TRUE),"\n")
