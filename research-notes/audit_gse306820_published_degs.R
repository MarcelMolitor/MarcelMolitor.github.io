#!/usr/bin/env Rscript
out <- "data/GSE306820"
dir.create(out,recursive=TRUE,showWarnings=FALSE)
urls <- c(
  "GSE306820_IgG_vs_Control_DEGs.csv.gz"="https://ftp.ncbi.nlm.nih.gov/geo/series/GSE306nnn/GSE306820/suppl/GSE306820_IgG_vs_Control_DEGs.csv.gz",
  "GSE306820_IgG_vs_Trem2_DEGs.csv.gz"="https://ftp.ncbi.nlm.nih.gov/geo/series/GSE306nnn/GSE306820/suppl/GSE306820_IgG_vs_Trem2_DEGs.csv.gz"
)
genes <- c("CNR1","CNR2","GPR18","GPR55","FAAH","MGLL","NAPEPLD","DAGLA","DAGLB","ABHD6","ABHD12","TRPV1","TRPV2","TRPV3","TRPV4","PPARA","PPARG","TFEB","TFE3","MITF","CTSB","CTSD","CTSL","CTSS","LAMP1","LAMP2","GPNMB","NPC1","NPC2","ATP6V1A","ATP6V1B2","ATP6V0D1","ABCA1","ABCG1","PLIN2","SREBF2","HMGCR","MVK","MSMO1","FDFT1","LDLR","MYLIP","CD36","IL1B","TNF","NLRP3","CXCL10","TMEM119","P2RY12","TREM2")
summary <- list()
for(n in names(urls)) {
  dest <- file.path(out,n)
  download.file(urls[[n]],dest,mode="wb",quiet=TRUE)
  dat <- read.csv(gzfile(dest),check.names=FALSE,stringsAsFactors=FALSE,row.names=1)
  write.csv(dat,file.path(out,sub("\\.gz$","",n)),row.names=FALSE)
  nm <- names(dat)
  gene_col <- which(tolower(nm) %in% c("gene","gene_name","symbol","genesymbol","external_gene_name"))
  if(length(gene_col)==0) gene_col <- which(grepl("gene|symbol",tolower(nm)))[1]
  if(length(gene_col)==0 || is.na(gene_col)) {
    cat("NO_GENE_COLUMN",n,"COLUMNS",paste(nm,collapse="|"),"\n")
    next
  }
  keep <- toupper(as.character(dat[[gene_col[1]]])) %in% genes
  m <- dat[keep,,drop=FALSE]
  m$source_file <- n
  summary[[n]] <- m
  cat("FILE",n,"ROWS",nrow(dat),"COLS",paste(nm,collapse="|"),"MARKERS",nrow(m),"\n")
  print(m,row.names=FALSE)
}
if(length(summary)) write.csv(do.call(rbind,summary),file.path(out,"ecs_lysosome_marker_DEG_audit.csv"),row.names=FALSE)
