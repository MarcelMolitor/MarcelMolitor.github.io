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
idcol <- names(x)[1]; cols <- names(x)[-1]
if(!setequal(cols,m$sample_id)) stop("Count columns and WT manifest sample IDs do not match exactly.")
m <- m[match(cols,m$sample_id),,drop=FALSE]
rownames(m) <- m$sample_id
cts <- as.matrix(x[,cols,drop=FALSE]); storage.mode(cts)<-"numeric"
if(any(!is.finite(cts))||any(cts<0)||any(abs(cts-round(cts))>1e-8)) stop("Input must be non-negative integer raw counts.")
storage.mode(cts)<-"integer"; rownames(cts)<-make.unique(as.character(x[[idcol]]))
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
  z<-as.data.frame(results(dds,contrast=contrasts[[nm]],alpha=.05));z$gene_id<-rownames(z)
  z<-z[order(z$padj,na.last=TRUE),]
  write.csv(z,file.path(args[3],paste0(nm,".csv")),row.names=FALSE)
}
norm<-counts(dds,normalized=TRUE)
write.csv(data.frame(gene_id=rownames(norm),norm,check.names=FALSE),file.path(args[3],"WT_normalized_counts.csv"),row.names=FALSE)
capture.output(sessionInfo(),file=file.path(args[3],"sessionInfo.txt"))
writeLines(c("WT arm only; no SgshKO samples included.",
"replicate_block/group labels are retained but not modeled as paired blocks without confirmation from methods.",
"Single-target ASO effects are contrasts versus NTC; NTC versus PBS estimates control-ASO/injection context.",
"Check ASO knockdown efficiency and sample-level QC before interpreting downstream genes.",
"Script has not been run on the GEO count file in this repository update."),
file.path(args[3],"LIMITATIONS.txt"))
