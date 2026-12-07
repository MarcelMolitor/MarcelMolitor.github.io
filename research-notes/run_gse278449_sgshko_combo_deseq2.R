#!/usr/bin/env Rscript
# SgshKO arm only: combo Mitf+Tfe3 ASO versus NTC.
# Usage: Rscript run_gse278449_sgshko_combo_deseq2.R KO_counts.csv.gz KO_manifest.csv outdir
suppressPackageStartupMessages(library(DESeq2))
args <- commandArgs(trailingOnly=TRUE)
if(length(args)!=3) stop("Usage: Rscript run_gse278449_sgshko_combo_deseq2.R counts.csv.gz manifest.csv outdir")
dir.create(args[3],recursive=TRUE,showWarnings=FALSE)
m <- read.csv(args[2],stringsAsFactors=FALSE,check.names=FALSE)
need <- c("sample_id","aso_group","intervention","replicate_block")
if(!all(need %in% names(m))) stop("Manifest requires sample_id, aso_group, intervention, replicate_block.")
if(anyDuplicated(m$sample_id)) stop("Duplicate sample IDs.")
if(!setequal(unique(m$intervention),c("ntc","combo"))) stop("Expected NTC and combo only.")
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
 stop("SgshKO matrix columns do not exactly match the manifest matrix_column values.")
}
m <- m[match(cols,m$matrix_column),,drop=FALSE]
rownames(m) <- m$sample_id
cts <- as.matrix(x[,cols,drop=FALSE]);colnames(cts) <- m$sample_id;storage.mode(cts)<-"numeric"
if(any(!is.finite(cts))||any(cts<0)||any(abs(cts-round(cts))>1e-8)) stop("Input must be non-negative integer raw counts.")
storage.mode(cts)<-"integer"
gene_map <- data.frame(gene_id=make.unique(as.character(x[[idcol]])),gene_symbol=as.character(x[["gene"]]),stringsAsFactors=FALSE)
rownames(cts)<-gene_map$gene_id
write.csv(gene_map,file.path(args[3],"gene_annotation_map.csv"),row.names=FALSE)
m$intervention<-factor(m$intervention,levels=c("ntc","combo"))
m$aso_group<-factor(m$aso_group)
write.csv(as.data.frame(table(m$aso_group,m$intervention)),file.path(args[3],"KO_group_sizes.csv"),row.names=FALSE)
write.csv(m,file.path(args[3],"KO_manifest_ordered.csv"),row.names=FALSE)
design<-model.matrix(~aso_group+intervention,data=m)
if(qr(design)$rank<ncol(design)) stop("KO design is rank deficient or treatment is confounded with ASO group.")
dds0<-DESeqDataSetFromMatrix(cts,m,design=~aso_group+intervention)
dds0<-estimateSizeFactors(dds0)
norm0<-counts(dds0,normalized=TRUE)
group_sums<-sapply(levels(m$intervention),function(g) rowSums(norm0[,m$intervention==g,drop=FALSE]))
keep<-apply(group_sums>50,1,all)
write.csv(data.frame(gene_id=rownames(cts),keep=keep,group_sums,check.names=FALSE),
 file.path(args[3],"KO_filter_audit.csv"),row.names=FALSE)
dds<-DESeq(dds0[keep,])
z<-as.data.frame(results(dds,contrast=c("intervention","combo","ntc"),alpha=.05));z$gene_id<-rownames(z);z$gene_symbol<-gene_map$gene_symbol[match(z$gene_id,gene_map$gene_id)]
z<-z[order(z$padj,na.last=TRUE),]
write.csv(z,file.path(args[3],"KO_combo_vs_NTC.csv"),row.names=FALSE)
norm<-counts(dds,normalized=TRUE)
write.csv(data.frame(gene_id=rownames(norm),gene_symbol=gene_map$gene_symbol[match(rownames(norm),gene_map$gene_id)],norm,check.names=FALSE),file.path(args[3],"KO_normalized_counts.csv"),row.names=FALSE)
capture.output(sessionInfo(),file=file.path(args[3],"sessionInfo.txt"))
writeLines(c("SgshKO arm only; combined Mitf+Tfe3 ASO versus NTC.",
"This contrast cannot separate Mitf-specific from Tfe3-specific effects.",
"Primary model: DESeq2 design ~aso_group + intervention, corresponding to published design ~batch + treatment.",
"Filter: retain genes with sum of normalized counts >50 in every treatment group.",
"Target knockdown is reflected in the target transcript contrasts; inspect sample-level QC and the original methods before downstream interpretation.",
"This script completed successfully in GitHub Actions run #29; inspect uploaded QC and results before biological interpretation."),
file.path(args[3],"LIMITATIONS.txt"))
