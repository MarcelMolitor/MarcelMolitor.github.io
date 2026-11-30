#!/usr/bin/env python3
"""Check proposed SIFTS correspondences against actual coordinates and UniProt.
No automatic approval of biological equivalence or activation-state labels.
"""
import argparse
import csv
import json
import hashlib
from pathlib import Path
from Bio.PDB import MMCIFParser
from Bio.SeqUtils import seq1

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--a",required=True)
    p.add_argument("--b",required=True)
    p.add_argument("--chain-a",required=True)
    p.add_argument("--chain-b",required=True)
    p.add_argument("--mapping",required=True)
    p.add_argument("--uniprot-json",required=True)
    p.add_argument("--output",default="bio009-review.json")
    args=p.parse_args()
    ref=json.loads(Path(args.uniprot_json).read_text())
    seq=ref["sequence"]["value"]
    if ref["primaryAccession"]!="Q9Y2T6" or ref["organism"]["taxonId"]!=9606 or len(seq)!=319:
        raise ValueError("Unexpected canonical reference")
    parser=MMCIFParser(QUIET=True,auth_chains=True,auth_residues=True)
    chains=[parser.get_structure(label,path)[0][chain] for label,path,chain in
            [("A",args.a,args.chain_a),("B",args.b,args.chain_b)]]
    accepted,excluded=[],[]
    seen=set()
    with open(args.mapping,encoding="utf-8-sig",newline="") as f:
        for row in csv.DictReader(f):
            pos=int(row["uniprot_position"])
            if not 1<=pos<=len(seq) or pos in seen:
                raise ValueError("Invalid or duplicate canonical position")
            seen.add(pos)
            reasons=[]
            for prefix,chain in zip(("a","b"),chains):
                key=(" ",int(row[prefix+"_resseq"]),row[prefix+"_icode"].strip() or " ")
                if key not in chain:
                    reasons.append(prefix+": missing residue")
                    continue
                residue=chain[key]
                if seq1(residue.resname)!=seq[pos-1]:
                    reasons.append(prefix+": sequence mismatch")
                if "CA" not in residue or residue.is_disordered():
                    reasons.append(prefix+": missing or disordered coordinates")
            record={"position":pos,"expected":seq[pos-1],"mapping":row}
            if reasons:
                excluded.append({**record,"reasons":reasons})
            else:
                accepted.append(record)
    inputs={k:hashlib.sha256(Path(v).read_bytes()).hexdigest() for k,v in
            {"a":args.a,"b":args.b,"mapping":args.mapping,"uniprot":args.uniprot_json}.items()}
    report={"analysis_id":"MOL-ECS-BIO-009","status":"automated screening only; human mapping approval required",
            "inputs_sha256":inputs,"chains":[args.chain_a,args.chain_b],
            "accepted":accepted,"excluded":excluded,"canonical_coverage":len(accepted)/len(seq),
            "limitations":"Sequence agreement and coordinate availability alone do not establish structural equivalence. No RMSD calculated."}
    Path(args.output).write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    print(f"{len(accepted)} eligible positions; {len(excluded)} excluded; manual review required.")
    if len(accepted)<3:
        raise SystemExit("Insufficient eligible positions")

if __name__=="__main__":
    main()
