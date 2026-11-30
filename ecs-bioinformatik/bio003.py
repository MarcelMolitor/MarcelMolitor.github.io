"""Exploratory exact motif scan; not evidence of functional conservation."""
import argparse
import hashlib
import json
import re
from pathlib import Path
from bio001 import TARGETS, read_fasta
from transmembrane_bio001 import regions

PATTERNS = {"DRY_like": "[DE]RY", "CWxP": "CW.P", "NPxxY": "NP..Y"}

def scan(sequence):
    return {name: [{"start":m.start()+1,"end":m.start()+len(m.group(1)), "sequence":m.group(1)} for m in re.finditer("(?=("+pattern+"))",sequence)] for name,pattern in PATTERNS.items()}

def annotate(hits, spans):
    """Report overlap, not GPCR generic numbering."""
    output = {}
    for name, rows in hits.items():
        output[name] = []
        for hit in rows:
            overlap = [i for i, span in enumerate(spans, 1)
                       if hit["start"] <= span["end"] and hit["end"] >= span["start"]]
            contained = [i for i, span in enumerate(spans, 1)
                         if span["start"] <= hit["start"] and hit["end"] <= span["end"]]
            output[name].append(dict(hit, overlapping_tm=overlap, contained_tm=contained))
    return output

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("cache", type=Path)
    args=p.parse_args()
    records={}
    for name, accession in TARGETS.items():
        raw=(args.cache/(accession+".fasta")).read_bytes()
        seq=read_fasta(raw.decode("utf-8"),accession)
        annotation=(args.cache/(accession+".json")).read_bytes()
        spans=regions(json.loads(annotation), accession, seq)
        records[name]={"accession":accession,"sha256":hashlib.sha256(raw).hexdigest(),"annotation_sha256":hashlib.sha256(annotation).hexdigest(),"length":len(seq),"hits":annotate(scan(seq), spans)}
    print(json.dumps({"protocol":"BIO-003-v2","patterns":PATTERNS,"proteins":records,"limitations":"Exact pattern matches only. No positional homology, functional conservation, evolutionary inference or absence of function established. Overlap with annotated helices is reported; curated GPCR generic numbering and functional validation remain pending."},indent=2))

if __name__=="__main__":
    main()
