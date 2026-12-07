#!/usr/bin/env Rscript
out <- "data/GSE306820"
dir.create(out,recursive=TRUE,showWarnings=FALSE)
urls <- c(
  "GSE306820_IgG_vs_Control_DEGs.csv.gz"="https://ftp.ncbi.nlm.nih.gov/geo/series/GSE306nnn/GSE306820/suppl/GSE306820_IgG_vs_Control_DEGs.csv.gz",
  "GSE306820_IgG_vs_Trem2_DEGs.csv.gz"="https://ftp.ncbi.nlm.nih.gov/geo/series/GSE306nnn/GSE306820/suppl/GSE306820_IgG_vs_Trem2_DEGs.csv.gz"
)
genes <- c("CNR1","CNR2","GPR18","GPR55","FAAH","MGLL","NAPEPLD","DAGLA","DAGLB","ABHD6","ABHD12","TRPV1","TRPV2","TRPV3","TRPV4","PPARA","PPARG","TFEB","TFE3","MITF","CTSB","CTSD","CTSL","CTSS","LAMP1","LAMP2","LAMP3","GPNMB","NPC1","NPC2","ATP6V1A","ATP6V1B2","ATP6V0D1","ABCA1","ABCG1","PLIN2","SREBF2","HMGCR","MVK","MSMO1","FDFT1","LDLR","MYLIP","CD36","IL1B","TNF","NLRP3","CXCL10","TMEM119","P2RY12","TREM2","TNC","NR4A3","LGI2","CCL1","CCL8","CCL22","MMP10")
all_results <- list()
for(n in names(urls)) {
  dest <- file.path(out,n)
  download.file(urls[[n]],dest,mode="wb",quiet=TRUE)
  dat <- read.csv(gzfile(dest),check.names=FALSE,stringsAsFactors=FALSE,row.names=1)
  gene_ids <- rownames(dat)
  if(!all(c("baseMean","log2FoldChange","pvalue","padj") %in% names(dat))) stop("Unexpected DEG columns in ",n)
  keep <- toupper(gene_ids) %in% genes
  m <- data.frame(
    gene_id=gene_ids[keep],
    baseMean=dat$baseMean[keep],
    log2FoldChange=dat$log2FoldChange[keep],
    pvalue=dat$pvalue[keep],
    padj=dat$padj[keep],
    source_file=n,
    stringsAsFactors=FALSE
  )
  all_results[[n]] <- m
  write.csv(m,file.path(out,paste0(sub("\\.csv\\.gz$","",n),"_markers.csv")),row.names=FALSE)
  cat("FILE",n,"TOTAL_GENES",nrow(dat),"MARKERS",nrow(m),"FDR_LT_005",sum(m$padj<0.05,na.rm=TRUE),"\n")
  print(m,row.names=FALSE)
}
result <- do.call(rbind,all_results)
write.csv(result,file.path(out,"ecs_lysosome_marker_DEG_audit.csv"),row.names=FALSE)
writeLines(c(
  paste("Total marker rows:",nrow(result)),
  paste("Unique genes:",length(unique(result$gene_id))),
  paste("FDR < 0.05:",sum(result$padj<0.05,na.rm=TRUE)),
  "Source: published GEO DEG summary tables; not a raw-count reanalysis."
),file.path(out,"audit_summary.txt"))
