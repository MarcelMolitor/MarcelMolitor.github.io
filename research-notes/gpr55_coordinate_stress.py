#!/usr/bin/env python3
"""Synthetic Cartesian perturbation test, not physical dynamics or calibrated error."""
import json, math
from pathlib import Path
from unittest.mock import patch
import numpy as np
import audit_gpr55_y101_validation as base
from audit_gpr55_y289_geometry import TARGETS,WANTED,geometry
def extract(d,chain,mapping):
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
    return coords

ATOMS=[(119,"CA"),(288,"CA"),(288,"OH"),(289,"OH"),(289,"N"),(289,"CA"),(289,"CB"),(289,"CG")]
def descriptors(x):
    a,b,c,d,e,f,g,h=np.moveaxis(x,-2,0)
    b0=e-f; b1=g-f; b2=h-g
    u=b1/np.linalg.norm(b1,axis=-1,keepdims=True)
    v=b0-np.sum(b0*u,axis=-1,keepdims=True)*u
    w=b2-np.sum(b2*u,axis=-1,keepdims=True)*u
    angle=np.degrees(np.arctan2(np.sum(np.cross(u,v)*w,axis=-1),np.sum(v*w,axis=-1)))
    return np.stack([np.linalg.norm(a-b,axis=-1),np.linalg.norm(c-d,axis=-1),angle],axis=-1)
def classify(z):
    a,b,c=z.T
    wrap=lambda t: np.abs((t+180)%360-180)
    p=np.where(a>14,1,-1); q=np.where(b>12.5,1,-1)
    t=np.where(wrap(c-180)<=30,1,np.where(wrap(c+60)<=30,-1,0))
    combined=np.where((p==q)&((t==0)|(t==p)),p,0)
    return np.stack([p,q,t,combined],axis=-1)
def main():
    archive=json.loads(Path(__file__).with_name("gpr55-y289-geometry-result-2026-12-05.json").read_text())
    reference={r["pdb"]:r for r in archive["results"]}
    rng=np.random.default_rng(20261205)
    results=[]
    for pdb,chain in base.CHAINS.items():
        def capture(d,ch,mapping):
            coords=extract(d,ch,mapping)
            return {"coords":[coords[k] for k in ATOMS],"original":geometry(d,ch,mapping)}
        with patch.object(base,"TARGETS",TARGETS),patch.object(base,"polar_geometry",capture):
            audit=base.audit(pdb,chain)
        ref=reference[pdb]
        if audit["coordinate_sha256"]!=ref["coordinate_sha256"]:
            raise ValueError(f"{pdb}: source coordinates changed")
        v=np.asarray(audit["polar_geometry"]["coords"])
        expected=np.array([ref["polar_geometry"][k] for k in ("R119_CA_Y288_CA_A","Y288_OH_Y289_OH_A","Y289_chi1_deg")])
        observed=descriptors(v)
        delta=observed-expected
        delta[2]=(delta[2]+180)%360-180
        if not np.all(np.abs(delta)<1e-6): raise ValueError(f"{pdb}: baseline mismatch {delta}")
        truth=1 if pdb in ("9TC7","9TC8","9IYA") else -1
        scenarios=[]
        for mode in ("independent_atom","rigid_residue_translation"):
            for sd in (0,.05,.1,.25,.5,1,2):
                if mode=="independent_atom":
                    noise=rng.normal(0,sd,(10000,len(ATOMS),3))
                else:
                    noise=rng.normal(0,sd,(10000,3,3))[:,[0,1,1,2,2,2,2,2],:]
                z=descriptors(v+noise)
                if not np.isfinite(z).all(): raise ValueError("Nonfinite descriptor")
                pred=classify(z)
                counts={name:{"correct":int(np.sum(pred[:,i]==truth)),"wrong":int(np.sum(pred[:,i]==-truth)),"abstain":int(np.sum(pred[:,i]==0))} for i,name in enumerate(("backbone","sidechain","torsion","composite"))}
                scenarios.append({"mode":mode,"axis_sd_A":sd,"n":10000,"counts":counts})
        results.append({"pdb":pdb,"coordinate_sha256":audit["coordinate_sha256"],"baseline":observed.tolist(),"scenarios":scenarios})
    report={"scope":"Synthetic Cartesian stress test; not molecular dynamics, actual coordinate uncertainty or external validation","seed":20261205,"numpy_version":np.__version__,"limitations":"Independent atom jitter distorts bonds; rigid residue translations preserve internal residue geometry but distort inter-residue bonds. Neither model is physically calibrated. All nine development structures retained.","results":results}
    Path("gpr55-coordinate-stress.json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps(report))
if __name__=="__main__": main()
