"""Extract Cnr2 annotation from the original GENCODE release, not allele breakpoints."""
import gzip
import hashlib
import json
import re
import tempfile
import urllib.request
from pathlib import Path

URL = "https://ftp.ebi.ac.uk/pub/databases/gencode/Gencode_mouse/release_M23/gencode.vM23.primary_assembly.annotation.gtf.gz"
GENE = "ENSMUSG00000062585"

def extract(path):
    rows = []
    with gzip.open(path, "rt", encoding="utf-8") as source:
        for line in source:
            if line.startswith("#"):
                continue
            fields = line.rstrip("\n").split("\t")
            if len(fields) != 9:
                raise ValueError("Invalid GTF row")
            attrs = dict(re.findall(r'(\w+) "([^"]*)"', fields[8]))
            if attrs.get("gene_id", "").split(".")[0] != GENE:
                continue
            if attrs.get("gene_name") != "Cnr2":
                raise ValueError("Gene name mismatch")
            rows.append({"chromosome": fields[0], "feature": fields[2],
                         "start_1based": int(fields[3]), "end_1based": int(fields[4]),
                         "strand": fields[6], "attributes_raw": fields[8]})
    if not any(r["feature"] == "gene" for r in rows) or not any(r["feature"] == "exon" for r in rows):
        raise ValueError("Incomplete Cnr2 annotation")
    if len({(r["chromosome"], r["strand"]) for r in rows}) != 1:
        raise ValueError("Inconsistent locus")
    return rows

def main():
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "annotation.gtf.gz"
        digest = hashlib.sha256()
        size = 0
        with urllib.request.urlopen(URL, timeout=60) as response, path.open("wb") as target:
            while chunk := response.read(1024 * 1024):
                size += len(chunk)
                if size > 200 * 1024 * 1024:
                    raise ValueError("Annotation download exceeds safety limit")
                digest.update(chunk)
                target.write(chunk)
        rows = extract(path)
    print(json.dumps({"source": URL, "sha256": digest.hexdigest(), "bytes": size,
                      "assembly": "GRCm38.p6", "gene_id": GENE, "rows": rows,
                      "limitation": "Unfiltered GENCODE M23 annotation; not the exact Cell Ranger filtered GTF, allele breakpoints or observed read alignments."}, indent=2))

if __name__ == "__main__":
    main()
