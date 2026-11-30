"""Aggregate verified microglial raw UMI counts; no imputation or cell-level inference.
Input CSV must come from the author-compatible preprocessing pipeline, with
one row per retained microglial cell and verified donor/state annotations.
This script does not reconstruct hashing or identify genes from H5 files.
"""
import argparse
import csv
import hashlib
import json
from collections import defaultdict
from pathlib import Path

def summarize(rows, threshold=1):
    if threshold not in (1, 2):
        raise ValueError("Threshold must be 1 or 2 UMI")
    seen=set()
    groups=defaultdict(lambda: [0,0,0,0])
    for r in rows:
        cell, donor, state = (r[k].strip() for k in ("cell_id","donor_id","state"))
        if not all((cell,donor,state)) or cell in seen:
            raise ValueError("Missing or duplicate cell metadata")
        seen.add(cell)
        counts=[int(r[k]) for k in ("CNR2","GPR55")]
        if min(counts)<0:
            raise ValueError("Negative count")
        a,b=(n>=threshold for n in counts)
        groups[donor,state][2*int(a)+int(b)]+=1
    if not groups:
        raise ValueError("No eligible cells")
    out=[]
    for (donor,state), (neither,gpr55,cnr2,both) in sorted(groups.items()):
        n=neither+gpr55+cnr2+both
        out.append(dict(donor_id=donor,state=state,n=n,neither=neither,
                        gpr55_only=gpr55,cnr2_only=cnr2,both=both,
                        joint_fraction=both/n,cnr2_fraction=(cnr2+both)/n,
                        gpr55_fraction=(gpr55+both)/n))
    return out

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("input",type=Path)
    p.add_argument("output",type=Path)
    p.add_argument("--mapping-verified",action="store_true",required=True,
                   help="Confirm author-compatible cell, gene and donor mapping was audited")
    a=p.parse_args()
    with a.input.open(encoding="utf-8-sig",newline="") as f:
        rows=list(csv.DictReader(f))
    result={"scope":"Descriptive RNA detection only; not protein interaction",
            "source_sha256":hashlib.sha256(a.input.read_bytes()).hexdigest(),
            "thresholds":{str(t):summarize(rows,t) for t in (1,2)}}
    a.output.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
if __name__=="__main__":
    main()
