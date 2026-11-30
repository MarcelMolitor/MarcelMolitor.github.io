#!/usr/bin/env python3
"""BIO-009: C-alpha superposition of explicitly matched residues.
Requires numpy and biopython. No automatic claim of structural homology.
Mapping CSV: a_resseq,a_icode,b_resseq,b_icode (blank insertion codes allowed).
"""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import numpy as np
from Bio.PDB import MMCIFParser

def fit(a, b):
    a, b = np.asarray(a, dtype=float), np.asarray(b, dtype=float)
    if a.shape != b.shape or a.ndim != 2 or a.shape[1] != 3 or len(a)<3:
        raise ValueError("At least three paired coordinates required")
    if not np.isfinite(a).all() or not np.isfinite(b).all():
        raise ValueError("Nonfinite coordinates")
    ac, bc = a.mean(0), b.mean(0)
    x, y = a-ac, b-bc
    if min(np.linalg.matrix_rank(x), np.linalg.matrix_rank(y)) < 2:
        raise ValueError("Collinear coordinates")
    u, _, vt = np.linalg.svd(y.T @ x)
    correction = np.eye(3)
    correction[-1,-1] = -1 if np.linalg.det(u @ vt)<0 else 1
    rotation = u @ correction @ vt
    translation = ac-bc @ rotation
    distances = np.linalg.norm(b @ rotation + translation-a, axis=1)
    return rotation, translation, distances

def self_test():
    a=np.array([[0,0,0],[1,0,0],[0,2,0],[0,0,3]],float)
    b=a @ np.array([[0,-1,0],[1,0,0],[0,0,1]])+np.array([3,5,7])
    r,t,d=fit(a,b)
    assert np.max(d)<1e-10
    assert np.isclose(np.linalg.det(r),1)
    assert np.allclose(b@r+t,a)

def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--self-test",action="store_true")
    p.add_argument("--a"); p.add_argument("--b")
    p.add_argument("--chain-a"); p.add_argument("--chain-b")
    p.add_argument("--mapping")
    p.add_argument("--output",default="bio009-results.json")
    args=p.parse_args()
    self_test()
    if args.self_test:
        print("Synthetic rigid-transform test passed.")
        return
    if not all([args.a,args.b,args.chain_a,args.chain_b,args.mapping]):
        p.error("Both mmCIF paths, author chain IDs and residue mapping required")
    parser=MMCIFParser(QUIET=True,auth_chains=True,auth_residues=True)
    sa=parser.get_structure("A",args.a)[0][args.chain_a]
    sb=parser.get_structure("B",args.b)[0][args.chain_b]
    aa,bb,rows=[],[],[]
    seen_a,seen_b=set(),set()
    with open(args.mapping, newline="",encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            ka=(" ",int(row["a_resseq"]),row["a_icode"].strip() or " ")
            kb=(" ",int(row["b_resseq"]),row["b_icode"].strip() or " ")
            if ka in seen_a or kb in seen_b:
                raise ValueError("Duplicate residue correspondence")
            seen_a.add(ka);seen_b.add(kb)
            ra,rb=sa[ka],sb[kb]
            if ra.is_disordered() or rb.is_disordered():
                raise ValueError("Disordered residue/atom: resolve alternate conformations explicitly")
            aa.append(ra["CA"].coord);bb.append(rb["CA"].coord)
            rows.append({**row,"a_resname":ra.resname,"b_resname":rb.resname})
    r,t,d=fit(aa,bb)
    report={"analysis_id":"MOL-ECS-BIO-009","method":"Unweighted Kabsch proper rotation; explicitly mapped C-alpha atoms; model index 0; no outlier rejection",
        "inputs":{"a_sha256":sha(args.a),"b_sha256":sha(args.b),"mapping_sha256":sha(args.mapping),"chain_a":args.chain_a,"chain_b":args.chain_b},
        "matched_atoms":len(d),"rmsd_angstrom":float(np.sqrt(np.mean(d*d))),
        "rotation_b_to_a":r.tolist(),"translation_b_to_a":t.tolist(),
        "pairs":[{**row,"distance_angstrom":float(dist)} for row,dist in zip(rows,d)],
        "limitations":"Mapping must be independently curated; RMSD depends on coverage, conformation, construct and matched positions. No binding or functional inference."}
    Path(args.output).write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")

if __name__=="__main__":
    main()
