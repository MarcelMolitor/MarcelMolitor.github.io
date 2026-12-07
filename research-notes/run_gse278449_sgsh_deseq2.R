#!/usr/bin/env Rscript
# Age-stratified analysis of the GSE278449 baseline microglia feature-count matrix.
# Matrix layout observed in GEO file: 7 feature-annotation columns followed by 22
# sample columns with names such as microglia_rna_3wk_1wt_rep1/ (N total).
# This is a feature-level count table; do not assume rows are gene symbols.
# Usage: Rscript run_gse278449_sgsh_deseq2.R counts.txt.gz manifest.csv outdir

suppressPackageStartupMessages(library(DESeq2))
args <- commandArgs(trailingOnly=TRUE)
if(length(args)!=3) stop("Usage: Rscript run_gse278449_sgsh_deseq2.R counts.txt.gz manifest.csv outdir")
counts_file<-args[1]; manifest_file<-args[2]; outdir<-args[3]
dir.create(outdir,recursive=TRUE,showWarnings=FALSE)

m<-read.csv(manifest_file,stringsAsFactors=FALSE,check.names=FALSE)
required<-c("sample_id","sample_title","matrix_prefix","genotype","age")
if(!all(required %in% names(m))) stop("Manifest requires sample_id, sample_title, matrix_prefix, genotype and age.")
if(anyDuplicated(m$sample_id)||anyDuplicated(m$matrix_prefix)) stop("Duplicate sample IDs or matrix prefixes.")
if(anyNA(m[,required])) stop("Missing manifest values.")
if(!all(m$genotype %in% c("WT","KO"))) stop("Unexpected genotype label.")
if(!all(m$age %in% c("3wk","4mo","8mo"))) stop("Unexpected age label.")

tab<-read.delim(counts_file,check.names=FALSE,stringsAsFactors=FALSE,quote="",comment.char="")
if(ncol(tab)<10) stop("Unexpected matrix shape; expected annotation columns plus sample columns.")
meta_cols<-c("Transcript/RepeatID","chr","start","end","strand","Length","Copies","Annotation/Divergence")
if(!all(meta_cols %in% names(tab))) {
 writeLines(paste("Observed columns:",paste(names(tab),collapse=" | ")),file.path(outdir,"MATRIX_SCHEMA_MISMATCH.txt"))
 stop("Expected feature annotation columns are absent; inspect MATRIX_SCHEMA_MISMATCH.txt.")
}
sample_cols<-setdiff(names(tab),meta_cols)
selected<-vapply(m$matrix_prefix,function(prefix){
 hits<-sample_cols[startsWith(sample_cols,prefix)]
 if(length(hits)!=1) return(NA_character_)
 hits
},character(1))
if(anyNA(selected)) {
 writeLines(c("Could not uniquely map manifest prefixes to matrix columns.",
              paste("Unmatched prefixes:",paste(m$matrix_prefix[is.na(selected)],collapse=", ")),
              paste("Observed sample columns:",paste(sample_cols,collapse=" | "))),
            file.path(outdir,"SAMPLE_ID_MISMATCH.txt"))
 stop("Baseline samples not uniquely found by matrix_prefix.")
}
if(length(selected)!=nrow(m)||anyDuplicated(selected)) stop("Sample mapping is not one-to-one.")
extra<-setdiff(sample_cols,selected)
if(length(sample_cols)!=22 || length(extra)!=0) {
 writeLines(c(paste("Expected exactly 22 baseline sample columns; observed",length(sample_cols)),
              paste("Unmatched columns:",paste(extra,collapse=" | "))),
            file.path(outdir,"MATRIX_SUBSET_AUDIT.txt"))
 stop("Baseline matrix does not contain exactly the 22 manifest samples.")
}
writeLines(c("Baseline samples mapped by exact GEO-derived column prefixes.",
             paste("Included:",paste(selected,collapse=" | ")),
             "No additional sample columns are present in this baseline matrix."),
           file.path(outdir,"SAMPLE_SUBSET_AUDIT.txt"))

m$matrix_column<-selected
m<-m[match(selected,m$matrix_column),,drop=FALSE]
rownames(m)<-m$sample_id
cts<-as.matrix(tab[,selected,drop=FALSE])
colnames(cts)<-m$sample_id
storage.mode(cts)<-"numeric"
if(any(!is.finite(cts))||any(cts<0)||any(abs(cts-round(cts))>1e-8)) stop("Selected values are not non-negative integer raw counts.")
storage.mode(cts)<-"integer"

# The deposited table is feature-annotated (chr/start/end/strand/Length/Copies/
# Annotation-Divergence). Use a stable composite feature ID, preserving annotation.
feature_id<-as.character(tab[["Transcript/RepeatID"]])
feature_id<-make.unique(as.character(feature_id))
rownames(cts)<-feature_id
feature_annotation<-data.frame(feature_id=feature_id,chr=tab$chr,start=tab$start,end=tab$end,
 strand=tab$strand,Length=tab$Length,Copies=tab$Copies,
 annotation_divergence=tab[["Annotation/Divergence"]],stringsAsFactors=FALSE)
write.csv(feature_annotation,file.path(outdir,"feature_annotation.csv"),row.names=FALSE)
write.csv(m,file.path(outdir,"verified_manifest_ordered.csv"),row.names=FALSE)

m$group<-factor(paste(m$genotype,m$age,sep="_"),
 levels=c("WT_3wk","KO_3wk","WT_4mo","KO_4mo","WT_8mo","KO_8mo"))
if(any(table(m$group)==0)) stop("At least one age x genotype cell is empty.")
design_matrix<-model.matrix(~0+group,data=m)
if(qr(design_matrix)$rank<ncol(design_matrix)) stop("Design matrix is rank deficient.")
dds<-DESeqDataSetFromMatrix(countData=cts,colData=m,design=~0+group)
keep<-rowSums(counts(dds)>=10)>=2
dds<-dds[keep,]
dds<-DESeq(dds)
write.csv(data.frame(feature_id=rownames(counts(dds)),counts(dds,normalized=TRUE),check.names=FALSE),
 file.path(outdir,"normalized_feature_counts.csv"),row.names=FALSE)

write_result<-function(res,filename){
 x<-as.data.frame(res);x$feature_id<-rownames(x)
 x<-x[,c("feature_id",setdiff(names(x),"feature_id"))]
 x<-x[order(x$padj,na.last=TRUE),]
 write.csv(x,file.path(outdir,filename),row.names=FALSE)
 invisible(x)
}
contrasts<-list(
 KO_vs_WT_3wk=c("group","KO_3wk","WT_3wk"),
 KO_vs_WT_4mo=c("group","KO_4mo","WT_4mo"),
 KO_vs_WT_8mo=c("group","KO_8mo","WT_8mo")
)
for(nm in names(contrasts)) write_result(results(dds,contrast=contrasts[[nm]],alpha=.05),paste0(nm,".csv"))
rn<-resultsNames(dds)
coef_name<-function(level){
 hits<-rn[grepl(paste0("^group",level,"$"),rn)]
 if(length(hits)!=1) stop("Cannot uniquely identify coefficient for ",level)
 hits
}
wt3<-coef_name("WT_3wk");ko3<-coef_name("KO_3wk")
wt4<-coef_name("WT_4mo");ko4<-coef_name("KO_4mo")
wt8<-coef_name("WT_8mo");ko8<-coef_name("KO_8mo")
write_result(results(dds,contrast=list(c(ko4,wt3),c(wt4,ko3))),"difference_in_KO_effect_4mo_vs_3wk.csv")
write_result(results(dds,contrast=list(c(ko8,wt3),c(wt8,ko3))),"difference_in_KO_effect_8mo_vs_3wk.csv")
vsd<-vst(dds,blind=TRUE)
pca<-plotPCA(vsd,intgroup=c("genotype","age"),returnData=TRUE)
write.csv(pca,file.path(outdir,"PCA_coordinates.csv"),row.names=FALSE)
write.csv(data.frame(sample_id=colnames(dds),genotype=colData(dds)$genotype,age=colData(dds)$age,
 library_size=colSums(counts(dds,normalized=FALSE))),file.path(outdir,"sample_QC_library_sizes.csv"),row.names=FALSE)
write.csv(data.frame(results_name=rn),file.path(outdir,"DESeq2_resultsNames.csv"),row.names=FALSE)
capture.output(sessionInfo(),file=file.path(outdir,"sessionInfo.txt"))
writeLines(c("This analysis is feature-level, not a gene-symbol expression analysis.",
"Rows are identified using genomic coordinates and the deposited Annotation/Divergence field.",
"Do not interpret feature-level hits as Gpr18, Cnr2 or other named genes without a validated annotation mapping.",
"Small and unequal animal-level group sizes apply; especially 4-month groups have n=2 per genotype.",
"No causal inference about GPR18 or MITF/TFE is possible from this dataset alone."),
 file.path(outdir,"INTERPRETATION_LIMITS.txt"))
cat("Completed feature-level age-stratified DESeq2 analysis. Inspect annotation and QC before interpretation.\n")
