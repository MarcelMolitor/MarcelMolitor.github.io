#!/usr/bin/env Rscript
suppressPackageStartupMessages(library(GEOquery))
suppressPackageStartupMessages(library(Biobase))
out <- "data/GSE243243"
dir.create(out, recursive=TRUE, showWarnings=FALSE)
g <- getGEO("GSE243243", GSEMatrix=TRUE, getGPL=TRUE)
if (length(g) != 1) stop("Expected exactly one platform matrix; inspect GEO platform structure.")
es <- g[[1]]
expr <- exprs(es)
ph <- pData(es)
fd <- fData(es)
write.csv(ph, file.path(out,"sample_metadata_full.csv"), row.names=TRUE)
write.csv(fd, file.path(out,"platform_annotation.csv"), row.names=TRUE)
write.csv(expr, file.path(out,"RMA_expression_matrix.csv"))
# Retain a compact, transparent metadata table without guessing treatment labels.
cols <- intersect(c("title","geo_accession","source_name_ch1","characteristics_ch1",
                    "characteristics_ch1.1","characteristics_ch1.2","characteristics_ch1.3",
                    "treatment_protocol_ch1","growth_protocol_ch1","description"), names(ph))
meta <- ph[,cols,drop=FALSE]
meta$sample_id <- rownames(ph)
meta <- meta[,c("sample_id",setdiff(names(meta),"sample_id")),drop=FALSE]
write.csv(meta,file.path(out,"sample_metadata_review.csv"),row.names=FALSE)
cat("GSE243243_AUDIT platform=",annotation(es)," samples=",ncol(expr)," probes=",nrow(expr)," metadata_columns=",paste(names(ph),collapse=" | "),"\n",sep="")
cat("SAMPLE_METADATA_REVIEW\n")
print(meta,row.names=FALSE)
cat("EXPRESSION_RANGE ",paste(range(expr,na.rm=TRUE),collapse=" .. "),"\n")
cat("PLATFORM_FIELDS ",paste(names(fd),collapse=" | "),"\n")
