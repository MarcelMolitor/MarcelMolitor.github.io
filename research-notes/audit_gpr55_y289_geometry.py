#!/usr/bin/env python3
"""Exploratory R119/Y288/Y289 geometry; reuse validated UniProt mapping."""
import json
import math
from pathlib import Path
from unittest.mock import patch
import audit_gpr55_y101_validation as base
from Bio.PDB.vectors import Vector, calc_dihedral

TARGETS={119:"ARG",288:"TYR",289:"TYR"}
WANTED={119:{"CA","CZ"},288:{"N","CA","CB","CG","CD1","CD2","OH"},289:{"N","CA","CB","CG","CD1","CD2","OH"}}

def geometry(d,chain,mapping):
    coords={}
    labels=set()
    keys=["auth_asym_id","label_asym_id","label_seq_id","label_comp_id","label_atom_id","pdbx_PDB_model_num","label_alt_id","occupancy","Cartn_x","Cartn_y","Cartn_z"]
    for ch,label,seq,res,atom,model,alt,occ,x,y,z in zip(*(d["_atom_site."+k] for k in keys),strict=True):
        if ch!=chain or model!="1" or not seq.isdigit(): continue
        p=mapping.get(int(seq))
        if p not in WANTED or atom not in WANTED[p]: continue
        k=(p,atom)
        xyz=tuple(map(float,(x,y,z)))
        o=float(occ)
        if res!=TARGETS[p] or alt not in (".","?") or k in coords or not math.isfinite(o) or o<=0 or not all(map(math.isfinite,xyz)):
            raise ValueError(f"Ambiguous atom {k}")
        coords[k]=xyz
        labels.add(label)
    if set(coords)!={(p,a) for p,aa in WANTED.items() for a in aa} or len(labels)!=1:
        raise ValueError("Missing or ambiguous target atoms")
    def dist(p,a,q,b): return math.dist(coords[p,a],coords[q,b])
    def torsion(p,atoms):
        t=math.degrees(calc_dihedral(*(Vector(*coords[p,a]) for a in atoms)))
        if not math.isfinite(t): raise ValueError("Invalid torsion")
        return t
    out={}
    for p in (288,289):
        out[f"R119_CA_Y{p}_CA_A"]=dist(119,"CA",p,"CA")
        out[f"R119_CZ_Y{p}_OH_A"]=dist(119,"CZ",p,"OH")
        out[f"Y{p}_chi1_deg"]=torsion(p,("N","CA","CB","CG"))
        for atom in ("CD1","CD2"):
            out[f"Y{p}_chi2_{atom}_deg"]=torsion(p,("CA","CB","CG",atom))
    out["Y288_OH_Y289_OH_A"]=dist(288,"OH",289,"OH")
    return out

if __name__=="__main__":
    rows=[]
    with patch.object(base,"TARGETS",TARGETS), patch.object(base,"polar_geometry",geometry):
        for pdb,chain in base.CHAINS.items():
            try: rows.append(base.audit(pdb,chain))
            except Exception as exc: rows.append({"pdb":pdb,"error":str(exc)})
    report={"scope":"Exploratory coordinate geometry, no functional inference; chi2 aromatic symmetry must be respected","results":rows}
    Path("gpr55-y289-geometry.json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps(report,indent=2))
    raise SystemExit(0 if all(len(r.get("residues",[]))==3 and all(s["status"]=="matched" for s in r["residues"]) for r in rows) else 1)
