"""Retrieve public ENA metadata only; no sequencing downloads."""
import csv
import io
import json
import re
import urllib.parse
import urllib.request

EXPERIMENTS = {"WT": "SRX23155795", "KO": "SRX23155796"}
FIELDS = "experiment_accession,run_accession,library_layout,read_count,fastq_ftp,fastq_bytes,fastq_md5"

def retrieve(group, accession):
    params = urllib.parse.urlencode({"accession": accession, "result": "read_run", "fields": FIELDS, "format": "tsv"})
    url = "https://www.ebi.ac.uk/ena/portal/api/filereport?" + params
    with urllib.request.urlopen(url, timeout=60) as response:
        rows = list(csv.DictReader(io.StringIO(response.read().decode("utf-8")), delimiter="\t"))
    if not rows:
        raise ValueError("No runs: " + accession)
    result = []
    for row in rows:
        if row["experiment_accession"] != accession or not re.fullmatch(r"[SED]RR[0-9]+", row["run_accession"]):
            raise ValueError("Unexpected accession")
        urls = row["fastq_ftp"].split(";")
        sizes = row["fastq_bytes"].split(";")
        md5s = row["fastq_md5"].split(";")
        if not len(urls) == len(sizes) == len(md5s):
            raise ValueError("Inconsistent FASTQ metadata")
        files = []
        for u, s, m in zip(urls, sizes, md5s):
            if not u.startswith("ftp.sra.ebi.ac.uk/") or not re.fullmatch(r"[0-9a-f]{32}", m) or int(s) <= 0:
                raise ValueError("Missing or unexpected file metadata")
            files.append({"url": "https://" + u, "bytes": int(s), "md5": m})
        result.append({"group": group, "experiment": accession, "run": row["run_accession"], "layout": row["library_layout"], "read_count": int(row["read_count"]), "files": files})
    return result

def main():
    rows = [r for group, accession in EXPERIMENTS.items() for r in retrieve(group, accession)]
    if len({r["run"] for r in rows}) != len(rows):
        raise ValueError("Duplicate run accessions")
    print(json.dumps({"records": rows, "total_fastq_bytes": sum(f["bytes"] for r in rows for f in r["files"]), "limitation": "Metadata only; barcode preservation and sequence integrity not tested."}, indent=2))

if __name__ == "__main__":
    main()
