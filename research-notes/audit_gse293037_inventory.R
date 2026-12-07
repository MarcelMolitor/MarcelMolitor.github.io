#!/usr/bin/env Rscript
out <- "data/GSE293037"
dir.create(out,recursive=TRUE,showWarnings=FALSE)
url <- "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE293nnn/GSE293037/soft/GSE293037_family.soft.gz"
dest <- file.path(out,"GSE293037_family.soft.gz")
download.file(url,dest,mode="wb",quiet=TRUE)
lines <- readLines(gzfile(dest),warn=FALSE)
samples <- list(); cur <- NULL
for (line in lines) {
  if (startsWith(line,"^SAMPLE = ")) {
    cur <- sub("^\\^SAMPLE = ","",line)
    samples[[cur]] <- list(gsm=cur,characteristics=character(),supplementary=character())
  } else if (!is.null(cur) && startsWith(line,"!Sample_title = ")) {
    samples[[cur]]$title <- sub("^!Sample_title = ","",line)
  } else if (!is.null(cur) && startsWith(line,"!Sample_characteristics_ch1")) {
    samples[[cur]]$characteristics <- c(samples[[cur]]$characteristics,sub("^[^=]+ = ","",line))
  } else if (!is.null(cur) && startsWith(line,"!Sample_supplementary_file")) {
    samples[[cur]]$supplementary <- c(samples[[cur]]$supplementary,sub("^[^=]+ = ","",line))
  } else if (!is.null(cur) && startsWith(line,"^SERIES = ")) {
    cur <- NULL
  }
}
series_supp <- sub("^[^=]+ = ","",lines[startsWith(lines,"!Series_supplementary_file")])
series_supp <- series_supp[nzchar(series_supp)]
tab <- do.call(rbind,lapply(samples,function(x) data.frame(
  gsm=x$gsm,title=if(is.null(x$title)) "" else x$title,
  characteristics=paste(x$characteristics,collapse="; "),
  supplementary=paste(x$supplementary,collapse="; "),stringsAsFactors=FALSE)))
write.csv(tab,file.path(out,"sample_supplement_inventory.csv"),row.names=FALSE)
cat("SAMPLES",nrow(tab),"\n")
cat("SERIES_SUPPLEMENTARY_URLS\n"); if(length(series_supp)) cat(series_supp,"\n") else cat("none listed in SOFT\n")
cat("SAMPLE_SUPPLEMENTARY_URLS\n")
for (u in unique(unlist(lapply(samples,function(x)x$supplementary)))) if(nzchar(u)) cat(u,"\n")
cat("SAMPLE_TABLE\n"); print(tab,row.names=FALSE)
