"""Exploratory exact motif scan; not evidence of functional conservation."""
import argparse
import hashlib
import json
import re
from pathlib import Path
from bio001 import TARGETS, read_fasta

PATTERNS = {"DRY_like": "[DE]RY", "CWxP": "CW.P", "NPxxY": "NP..Y"}

def scan(sequence):
    return {name: [{"start":m.start()+1,"end":m.start()+len(m.group(1)), "sequence":m.group(1)} for m in re.finditer("(?=("+pattern+"))",sequence)] for name,pattern in PATTERNS.items()}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("cache", type=Path)
    args=p.parse_args()
    records={}
    for name, accession in TARGETS.items():
        raw=(args.cache/(accession+".fasta")).read_bytes()
        seq=read_fasta(raw.decode("utf-8"),accession)
        records[name]={"accession":accession,"sha256":hashlib.sha256(raw).hexdigest(),"length":len(seq),"hits":scan(seq)}
    print(json.dumps({"protocol":"BIO-003-v1","patterns":PATTERNS,"proteins":records,"limitations":"Exact pattern matches only. No positional homology, functional conservation, evolutionary inference or absence of function established. Validate against topology and curated GPCR generic numbering."},indent=2))

if __name__=="__main__":
    main()
