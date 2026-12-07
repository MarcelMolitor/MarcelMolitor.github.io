#!/usr/bin/env Rscript
out <- "data/GSE293037"
dir.create(out,recursive=TRUE,showWarnings=FALSE)
url <- "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE293nnn/GSE293037/suppl/GSE293037_RAW.tar"
dest <- file.path(out,"GSE293037_RAW.tar")
status <- try(download.file(url,dest,mode="wb",quiet=TRUE),silent=TRUE)
if(inherits(status,"try-error") || !file.exists(dest) || file.info(dest)$size==0) {
  writeLines(paste("RAW archive download failed:",as.character(status)),file.path(out,"download_status.txt"))
  quit(status=0)
}
listing <- utils::untar(dest,list=TRUE)
writeLines(listing,file.path(out,"archive_file_listing.txt"))
cat("RAW_ARCHIVE_BYTES",file.info(dest)$size,"\n")
cat("ARCHIVE_FILES",length(listing),"\n")
cat(paste(listing,collapse="\n"),"\n")
utils::untar(dest,exdir=file.path(out,"extracted"))
