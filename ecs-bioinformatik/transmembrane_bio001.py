"""Compare ordinal transmembrane regions, using archived UniProt annotations."""
import argparse
import hashlib
import itertools
import json
from pathlib import Path
from urllib.request import urlopen
from bio001 import TARGETS, read_fasta, global_alignment

def regions(data, accession, sequence):
    if data["primaryAccession"] != accession or data["organism"]["taxonId"] != 9606:
        raise ValueError("Unexpected accession or organism")
    if not data["entryType"].startswith("UniProtKB reviewed"):
        raise ValueError("Expected reviewed entry")
    if data["sequence"]["value"] != sequence:
        raise ValueError("FASTA and annotation sequence differ")
    spans = []
    for feature in data.get("features", []):
        if feature["type"] != "Transmembrane":
            continue
        loc = feature["location"]
        if any(loc[k].get("modifier", "EXACT") != "EXACT" for k in ("start", "end")):
            raise ValueError("Uncertain transmembrane boundary")
        a,b = loc["start"]["value"], loc["end"]["value"]
        if not 1 <= a <= b <= len(sequence):
            raise ValueError("Invalid transmembrane boundary")
        spans.append((a,b))
    spans.sort()
    if len(spans) != 7 or any(x[1] >= y[0] for x,y in zip(spans, spans[1:])):
        raise ValueError("Expected seven nonoverlapping transmembrane regions")
    return [{"start":a,"end":b,"sequence":sequence[a-1:b]} for a,b in spans]

def analyze(root, fetch=False):
    proteins = {}
    for name, acc in TARGETS.items():
        sequence = read_fasta((root / (acc + ".fasta")).read_text(encoding="utf-8"), acc)
        path = root / (acc + ".json")
        url = f"https://rest.uniprot.org/uniprotkb/{acc}.json"
        if fetch:
            with urlopen(url, timeout=30) as response:
                raw = response.read()
            regions(json.loads(raw), acc, sequence)
            path.write_bytes(raw)
        raw = path.read_bytes()
        proteins[name] = {"accession":acc,"source":url,"annotation_sha256":hashlib.sha256(raw).hexdigest(),"regions":regions(json.loads(raw),acc,sequence)}
    pairs = {}
    for a,b in itertools.combinations(TARGETS,2):
        pairs[a+"/"+b] = [{"region":i,"alignment":global_alignment(x["sequence"],y["sequence"])} for i,(x,y) in enumerate(zip(proteins[a]["regions"],proteins[b]["regions"]),1)]
    return {"protocol":"BIO-001-TM-v1","proteins":proteins,"pairs":pairs,"limitations":"Ordinal annotation-based comparison, not structural alignment or proof of positional homology. Annotation boundaries and scoring affect results."}

if __name__ == "__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("cache", type=Path)
    p.add_argument("--fetch", action="store_true")
    args=p.parse_args()
    print(json.dumps(analyze(args.cache,args.fetch),indent=2))
