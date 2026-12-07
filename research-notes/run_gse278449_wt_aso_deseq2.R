#!/usr/bin/env Rscript
# WT ASO arm: batch-adjusted DESeq2 model aligned to published methods.
# Usage: Rscript run_gse278449_wt_aso_deseq2.R WT_counts.csv.gz WT_manifest.csv outdir
suppressPackageStartupMessages(library(DESeq2))
args <- commandArgs(trailingOnly=TRUE)
if(length(args)!=3) stop("Usage: Rscript run_gse278449_wt_aso_deseq2.R counts.csv.gz manifest.csv outdir")
dir.create(args[3],recursive=TRUE,showWarnings=FALSE)
m <- read.csv(args[2],stringsAsFactors=FALSE,check.names=FALSE)
need <- c("sample_id","intervention","aso_group","matrix_column")
if(!all(need %in% names(m))) stop("Manifest requires sample_id, intervention, aso_group and matrix_column.")
if(anyDuplicated(m$sample_id)||anyDuplicated(m$matrix_column)) stop("Duplicate sample IDs or matrix columns.")
expected <- c("pbs","ntc","mitf","tfeb","tfe3")
if(!setequal(unique(m$intervention),expected)) stop("Expected PBS, NTC, MITF, TFEB and TFE3 conditions.")
x <- read.csv(gzfile(args[1]),check.names=FALSE,stringsAsFactors=FALSE)
required_annotation <- c("ensGene","ensTx","gene")
if(!all(required_annotation %in% names(x))) stop("Expected ensGene, ensTx and gene annotation columns.")
cols <- setdiff(names(x),required_annotation)
if(!setequal(cols,m$matrix_column)) {
 writeLines(c(paste("Expected:",paste(m$matrix_column,collapse=", ")),paste("Observed:",paste(cols,collapse=", "))),
            file.path(args[3],"SAMPLE_ID_MISMATCH.txt"))
 stop("WT matrix columns do not exactly match manifest matrix_column values.")
}
m <- m[match(cols,m$matrix_column),,drop=FALSE]
rownames(m) <- m$sample_id
cts <- as.matrix(x[,cols,drop=FALSE]); colnames(cts)<-m$sample_id; storage.mode(cts)<-"numeric"
if(any(!is.finite(cts))||any(cts<0)||any(abs(cts-round(cts))>1e-8)) stop("Input must be non-negative integer raw counts.")
storage.mode(cts)<-"integer"
gene_map <- data.frame(gene_id=make.unique(as.character(x$ensGene)),gene_symbol=as.character(x$gene),stringsAsFactors=FALSE)
rownames(cts)<-gene_map$gene_id
write.csv(gene_map,file.path(args[3],"gene_annotation_map.csv"),row.names=FALSE)
m$intervention <- factor(m$intervention,levels=expected)
m$aso_group <- factor(m$aso_group)
write.csv(as.data.frame(table(m$aso_group,m$intervention)),file.path(args[3],"WT_group_sizes.csv"),row.names=FALSE)
write.csv(m,file.path(args[3],"WT_manifest_ordered.csv"),row.names=FALSE)

# The paper specifies DESeq2 design = ~batch + treatment. GEO aso_group encodes
# the four experimental batches, each containing all five treatment conditions.
# Use this as the primary model, not merely as a sensitivity analysis.
dds0 <- DESeqDataSetFromMatrix(cts,m,design=~aso_group+intervention)
dds0 <- estimateSizeFactors(dds0)
norm0 <- counts(dds0,normalized=TRUE)
group_sums <- sapply(levels(m$intervention),function(g) rowSums(norm0[,m$intervention==g,drop=FALSE]))
keep <- apply(group_sums > 50,1,all)
write.csv(data.frame(gene_id=rownames(cts),keep=keep,group_sums,check.names=FALSE),
          file.path(args[3],"WT_filter_audit.csv"),row.names=FALSE)
dds <- dds0[keep,]
dds <- DESeq(dds)
rn <- resultsNames(dds)
write.csv(data.frame(coefficient=rn),file.path(args[3],"WT_resultsNames.csv"),row.names=FALSE)
contrasts <- list(
 MITF_vs_NTC=c("intervention","mitf","ntc"),
 TFEB_vs_NTC=c("intervention","tfeb","ntc"),
 TFE3_vs_NTC=c("intervention","tfe3","ntc"),
 NTC_vs_PBS=c("intervention","ntc","pbs")
)
write_result <- function(dds_obj,contrast,name,suffix=""){
 z<-as.data.frame(results(dds_obj,contrast=contrast,alpha=.05))
 z$gene_id<-rownames(z);z$gene_symbol<-gene_map$gene_symbol[match(z$gene_id,gene_map$gene_id)]
 z<-z[order(z$padj,na.last=TRUE),]
 write.csv(z,file.path(args[3],paste0(name,suffix,".csv")),row.names=FALSE)
}
for(nm in names(contrasts)) write_result(dds,contrasts[[nm]],nm)

# Unblocked comparison retained only as a model-sensitivity check.
dds_unblocked0 <- DESeqDataSetFromMatrix(cts,m,design=~intervention)
dds_unblocked0 <- estimateSizeFactors(dds_unblocked0)
norm_unblocked <- counts(dds_unblocked0,normalized=TRUE)
group_sums_unblocked <- sapply(levels(m$intervention),function(g) rowSums(norm_unblocked[,m$intervention==g,drop=FALSE]))
keep_unblocked <- apply(group_sums_unblocked > 50,1,all)
dds_unblocked <- DESeq(dds_unblocked0[keep_unblocked,])
for(nm in names(contrasts)) write_result(dds_unblocked,contrasts[[nm]],nm,"_unblocked_sensitivity")
write.csv(data.frame(gene_id=rownames(dds),gene_symbol=gene_map$gene_symbol[match(rownames(dds),gene_map$gene_id)],
 counts(dds,normalized=TRUE),check.names=FALSE),file.path(args[3],"WT_normalized_counts.csv"),row.names=FALSE)
capture.output(sessionInfo(),file=file.path(args[3],"sessionInfo.txt"))
writeLines(c("Primary model: DESeq2 design ~aso_group + intervention, matching published design ~batch + treatment.",
"Filter: retain genes with sum of normalized counts >50 in every treatment group.",
"Unblocked model is reported only as a sensitivity analysis.",
"Single-target ASO effects are contrasts versus NTC; NTC versus PBS estimates control-ASO/injection context.",
"Check ASO knockdown and sample-level QC; no direct inference about CB2 receptor activity is possible from Cnr2 mRNA alone."),
file.path(args[3],"LIMITATIONS.txt"))
