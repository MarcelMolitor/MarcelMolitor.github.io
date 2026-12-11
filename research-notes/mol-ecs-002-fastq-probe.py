"""Inspect a bounded prefix of paired ENA FASTQ files without full downloads."""
import collections
import gzip
import io
import json
import urllib.request
from pathlib import Path

ROOT = Path(__file__).parent
RUNS = {"SRR27484507", "SRR27484501"}
LIMIT = 5000
MAX_BYTES = 16 * 1024 * 1024

def prefix(url):
    request = urllib.request.Request(url, headers={"Range": f"bytes=0-{MAX_BYTES-1}"})
    with urllib.request.urlopen(request, timeout=60) as response:
        payload = response.read(MAX_BYTES)
    rows = []
    with gzip.GzipFile(fileobj=io.BytesIO(payload)) as stream:
        for _ in range(LIMIT):
            h, s, p, q = (stream.readline().decode("ascii").rstrip("\r\n") for _ in range(4))
            if not h.startswith("@") or not p.startswith("+") or len(s)!=len(q) or not s:
                raise ValueError("Invalid FASTQ record")
            rows.append((h.split()[0].removesuffix("/1").removesuffix("/2"),len(s),s.count("N")))
    return rows

def main():
    manifest = json.loads((ROOT/"mol-ecs-002-sra-manifest.json").read_text())
    output=[]
    for run in manifest["records"]:
        if run["run"] not in RUNS:
            continue
        a,b = [prefix(f["url"]) for f in run["files"]]
        matching = sum(x[0]==y[0] for x,y in zip(a,b))
        if matching != LIMIT:
            raise ValueError("Paired read identifiers disagree")
        output.append({"run":run["run"],"group":run["group"],"paired_records":matching,
                       "read_lengths":[dict(collections.Counter(x[1] for x in mate)) for mate in (a,b)],
                       "reads_with_N":[sum(x[2]>0 for x in mate) for mate in (a,b)]})
    if len(output)!=2:
        raise ValueError("Missing pilot runs")
    print(json.dumps({"results":output,"limitations":"Nonrandom prefix only; no full-file MD5 verification, barcode assignment or alignment."},indent=2))

if __name__=="__main__":
    main()
