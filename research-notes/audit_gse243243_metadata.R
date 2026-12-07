#!/usr/bin/env Rscript
out <- "data/GSE243243"
dir.create(out,recursive=TRUE,showWarnings=FALSE)
base <- "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE243nnn/GSE243243"
matrix_url <- paste0(base,"/matrix/GSE243243_series_matrix.txt.gz")
platform_url <- "https://ftp.ncbi.nlm.nih.gov/geo/platforms/GPL31nnn/GPL31262/annot/GPL31262.annot.gz"
matrix_gz <- file.path(out,"GSE243243_series_matrix.txt.gz")
platform_gz <- file.path(out,"GPL31262.annot.gz")
download.file(matrix_url,matrix_gz,mode="wb",quiet=TRUE)
download.file(platform_url,platform_gz,mode="wb",quiet=TRUE)
lines <- readLines(gzfile(matrix_gz),warn=FALSE)
get_meta <- function(prefix) {
  z <- lines[startsWith(lines,prefix)]
  if (!length(z)) return(character())
  vapply(z,function(line) { x <- strsplit(line,"\\t",fixed=TRUE)[[1]]; gsub('^"|"
}
titles <- get_meta("!Sample_title")
gsm <- get_meta("!Sample_geo_accession")
if(length(titles)!=93 || length(gsm)!=93) stop("Expected 93 sample titles and GSM accessions; got ",length(titles)," / ",length(gsm))
char_lines <- lines[startsWith(lines,"!Sample_characteristics_ch1")]
characteristics <- lapply(seq_along(gsm),function(i) {
  vals <- vapply(char_lines,function(z) {
    fields <- strsplit(z,"\\t",fixed=FALSE)[[1]]
    if(length(fields)>=i+1) gsub('^"|"$','',fields[i+1]) else ""
  },character(1))
  paste(vals[nzchar(vals)],collapse="; ")
})
begin <- grep("^!series_matrix_table_begin",lines)
end <- grep("^!series_matrix_table_end",lines)
if(length(begin)!=1 || length(end)!=1 || end<=begin) stop("Series matrix table boundaries not found uniquely")
tab <- read.delim(textConnection(paste(lines[(begin+1):(end-1)],collapse="\\n")),check.names=FALSE,quote='"',comment.char="",stringsAsFactors=FALSE)
if(ncol(tab)!=94) stop("Expected probe ID + 93 samples, found ",ncol(tab)," columns")
meta <- data.frame(sample_id=gsm,title=titles,characteristics=unlist(characteristics),stringsAsFactors=FALSE)
write.csv(meta,file.path(out,"sample_metadata_review.csv"),row.names=FALSE)
write.csv(tab,file.path(out,"RMA_expression_matrix.csv"),row.names=FALSE)
# Platform annotation is retained intact; probe-to-gene mapping is reviewed separately.
annot <- read.delim(gzfile(platform_gz),check.names=FALSE,comment.char="#",stringsAsFactors=FALSE)
write.csv(annot,file.path(out,"platform_annotation.csv"),row.names=FALSE)
cat("GSE243243_AUDIT samples=",ncol(tab)-1," probes=",nrow(tab)," annotation_rows=",nrow(annot)," annotation_columns=",paste(names(annot),collapse=" | "),"\\n",sep="")
cat("SAMPLE_METADATA_REVIEW\\n"); print(meta,row.names=FALSE)
cat("EXPRESSION_RANGE ",paste(range(as.matrix(tab[,-1]),na.rm=TRUE),collapse=" .. "),"\\n")
,'',paste(x[-1],collapse="\\t")) },character(1))
}
titles <- get_meta("!Sample_title")
gsm <- get_meta("!Sample_geo_accession")
if(length(titles)!=93 || length(gsm)!=93) stop("Expected 93 sample titles and GSM accessions; got ",length(titles)," / ",length(gsm))
char_lines <- lines[startsWith(lines,"!Sample_characteristics_ch1")]
characteristics <- lapply(seq_along(gsm),function(i) {
  vals <- vapply(char_lines,function(z) {
    fields <- strsplit(z,"\\t",fixed=FALSE)[[1]]
    if(length(fields)>=i+1) gsub('^"|"$','',fields[i+1]) else ""
  },character(1))
  paste(vals[nzchar(vals)],collapse="; ")
})
begin <- grep("^!series_matrix_table_begin",lines)
end <- grep("^!series_matrix_table_end",lines)
if(length(begin)!=1 || length(end)!=1 || end<=begin) stop("Series matrix table boundaries not found uniquely")
tab <- read.delim(text=paste(lines[(begin+1):(end-1)],collapse="\\n"),check.names=FALSE,quote='"',comment.char="",stringsAsFactors=FALSE)
if(ncol(tab)!=94) stop("Expected probe ID + 93 samples, found ",ncol(tab)," columns")
meta <- data.frame(sample_id=gsm,title=titles,characteristics=unlist(characteristics),stringsAsFactors=FALSE)
write.csv(meta,file.path(out,"sample_metadata_review.csv"),row.names=FALSE)
write.csv(tab,file.path(out,"RMA_expression_matrix.csv"),row.names=FALSE)
# Platform annotation is retained intact; probe-to-gene mapping is reviewed separately.
annot <- read.delim(gzfile(platform_gz),check.names=FALSE,comment.char="#",stringsAsFactors=FALSE)
write.csv(annot,file.path(out,"platform_annotation.csv"),row.names=FALSE)
cat("GSE243243_AUDIT samples=",ncol(tab)-1," probes=",nrow(tab)," annotation_rows=",nrow(annot)," annotation_columns=",paste(names(annot),collapse=" | "),"\\n",sep="")
cat("SAMPLE_METADATA_REVIEW\\n"); print(meta,row.names=FALSE)
cat("EXPRESSION_RANGE ",paste(range(as.matrix(tab[,-1]),na.rm=TRUE),collapse=" .. "),"\\n")
