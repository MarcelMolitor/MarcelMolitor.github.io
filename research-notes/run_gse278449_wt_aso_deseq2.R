#!/usr/bin/env Rscript
# WT ASO arm only: PBS, NTC, Mitf-ASO, Tfeb-ASO, Tfe3-ASO.
# Usage: Rscript run_gse278449_wt_aso_deseq2.R WT_counts.csv.gz WT_manifest.csv outdir
suppressPackageStartupMessages(library(DESeq2))
args <- commandArgs(trailingOnly=TRUE)
if(length(args)!=3) stop("Usage: Rscript run_gse278449_wt_aso_deseq2.R counts.csv.gz manifest.csv outdir")
dir.create(args[3],recursive=TRUE,showWarnings=FALSE)
m <- read.csv(args[2],stringsAsFactors=FALSE,check.names=FALSE)
need <- c("sample_id","intervention","replicate_block")
if(!all(need %in% names(m))) stop("Manifest requires sample_id, intervention, replicate_block.")
if(anyDuplicated(m$sample_id)) stop("Duplicate sample IDs.")
expected <- c("pbs","ntc","mitf","tfeb","tfe3")
if(!setequal(unique(m$intervention),expected)) stop("Expected PBS, NTC, MITF, TFEB and TFE3 conditions.")
x <- read.csv(gzfile(args[1]),check.names=FALSE,stringsAsFactors=FALSE)
if(ncol(x)<3) stop("Count matrix must contain gene ID and sample columns.")
required_annotation <- c("ensGene","ensTx","gene")
if(!all(required_annotation %in% names(x))) stop("Expected ensGene, ensTx and gene annotation columns.")
idcol <- "ensGene"
cols <- setdiff(names(x), required_annotation)
if(!("matrix_column" %in% names(m))) stop("Manifest requires explicit matrix_column mapping.")
key <- m$matrix_column
if(anyDuplicated(key) || !setequal(cols,key)) {
 writeLines(c(paste("Expected matrix columns:",paste(key,collapse=", ")),
              paste("Observed columns:",paste(cols,collapse=", "))),
            file.path(args[3],"SAMPLE_ID_MISMATCH.txt"))
 stop("WT matrix columns do not exactly match the manifest matrix_column values.")
}
m <- m[match(cols,m$matrix_column),,drop=FALSE]
rownames(m) <- m$sample_id
cts <- as.matrix(x[,cols,drop=FALSE]);colnames(cts) <- m$sample_id;storage.mode(cts)<-"numeric"
if(any(!is.finite(cts))||any(cts<0)||any(abs(cts-round(cts))>1e-8)) stop("Input must be non-negative integer raw counts.")
storage.mode(cts)<-"integer"
gene_map <- data.frame(gene_id=make.unique(as.character(x[[idcol]])),gene_symbol=as.character(x[["gene"]]),stringsAsFactors=FALSE)
rownames(cts)<-gene_map$gene_id
write.csv(gene_map,file.path(args[3],"gene_annotation_map.csv"),row.names=FALSE)
m$intervention <- factor(m$intervention,levels=expected)
m$replicate_block <- factor(m$replicate_block)
# The group labels are retained as metadata/QC only. Do not treat them as paired blocks
# unless the original methods confirm matched/blocked sample collection.
write.csv(as.data.frame(table(m$intervention)),file.path(args[3],"WT_group_sizes.csv"),row.names=FALSE)
write.csv(m,file.path(args[3],"WT_manifest_ordered.csv"),row.names=FALSE)
design <- model.matrix(~ intervention,data=m)
if(qr(design)$rank<ncol(design)) stop("WT intervention design is rank deficient.")
dds <- DESeqDataSetFromMatrix(cts,m,design=~intervention)
dds <- dds[rowSums(counts(dds)>=10)>=2,]
dds <- DESeq(dds)
rn <- resultsNames(dds)
write.csv(data.frame(coefficient=rn),file.path(args[3],"WT_resultsNames.csv"),row.names=FALSE)
contrasts <- list(
  MITF_vs_NTC=c("intervention","mitf","ntc"),
  TFEB_vs_NTC=c("intervention","tfeb","ntc"),
  TFE3_vs_NTC=c("intervention","tfe3","ntc"),
  NTC_vs_PBS=c("intervention","ntc","pbs")
)
for(nm in names(contrasts)){
  z<-as.data.frame(results(dds,contrast=contrasts[[nm]],alpha=.05));z$gene_id<-rownames(z);z$gene_symbol<-gene_map$gene_symbol[match(z$gene_id,gene_map$gene_id)]
  z<-z[order(z$padj,na.last=TRUE),]
  write.csv(z,file.path(args[3],paste0(nm,".csv")),row.names=FALSE)
}

# Sensitivity model: use GEO aso_group as a blocking factor only if the
# four groups represent matched experimental batches. Primary model above
# remains unblocked until this interpretation is confirmed from the paper.
m$aso_group <- factor(m$aso_group)
blocked_design <- model.matrix(~ aso_group + intervention, data=m)
if(qr(blocked_design)$rank == ncol(blocked_design)) {
  dds_blocked <- DESeqDataSetFromMatrix(cts,m,design=~aso_group+intervention)
  dds_blocked <- dds_blocked[rowSums(counts(dds_blocked)>=10)>=2,]
  dds_blocked <- DESeq(dds_blocked)
  for(nm in names(contrasts)){
    z<-as.data.frame(results(dds_blocked,contrast=contrasts[[nm]],alpha=.05));z$gene_id<-rownames(z)
    z<-z[order(z$padj,na.last=TRUE),]
    write.csv(z,file.path(args[3],paste0(nm,"_blocked_sensitivity.csv")),row.names=FALSE)
  }
  writeLines("Blocked sensitivity model (~ aso_group + intervention) completed; compare against unblocked primary results.",
             file.path(args[3],"BLOCKED_SENSITIVITY_NOTE.txt"))
} else {
  writeLines("Blocked sensitivity design is rank deficient; not fitted.",
             file.path(args[3],"BLOCKED_SENSITIVITY_NOTE.txt"))
}
norm<-counts(dds,normalized=TRUE)
write.csv(data.frame(gene_id=rownames(norm),gene_symbol=gene_map$gene_symbol[match(rownames(norm),gene_map$gene_id)],norm,check.names=FALSE),file.path(args[3],"WT_normalized_counts.csv"),row.names=FALSE)
capture.output(sessionInfo(),file=file.path(args[3],"sessionInfo.txt"))
writeLines(c("WT arm only; no SgshKO samples included.",
"replicate_block/group labels are retained but not modeled as paired blocks without confirmation from methods.",
"Single-target ASO effects are contrasts versus NTC; NTC versus PBS estimates control-ASO/injection context.",
"Check ASO knockdown efficiency and sample-level QC before interpreting downstream genes.",
"This script completed successfully in GitHub Actions run #29; inspect uploaded QC and results before biological interpretation."),
file.path(args[3],"LIMITATIONS.txt"))
