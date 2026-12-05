#!/usr/bin/env python3
"""Fixed-backbone idealized Thr129 rotamer scan; geometry only, not stability."""
import io,json,hashlib
from pathlib import Path
from urllib.request import urlopen
import numpy as np
from Bio.PDB import MMCIFParser
from Bio.PDB.vectors import calc_dihedral, Vector

def unit(v):
    return v/np.linalg.norm(v)

def place(a,b,c,length,angle,torsion):
    # Construct D from A,B,C; verify sign convention against Biopython below.
    u=unit(c-b); n=unit(np.cross(b-a,u)); v=np.cross(n,u)
    theta,phi=np.radians([angle,torsion])
    return c+length*(-np.cos(theta)*u+np.sin(theta)*(np.cos(phi)*v+np.sin(phi)*n))

def dihedral(a,b,c,d):
    return float(np.degrees(calc_dihedral(*(Vector(*p) for p in (a,b,c,d)))))

def wrap(a): return (a+180)%360-180

def main():
    archive=json.loads(Path(__file__).with_name("faah-p129-structure-result-2026-12-05.json").read_text())
    output=[]
    for src in archive["results"]:
        with urlopen(src["url"],timeout=90) as r: raw=r.read()
        if hashlib.sha256(raw).hexdigest()!=src["sha256"]: raise ValueError("Source coordinate hash mismatch")
        model=next(MMCIFParser(QUIET=True).get_structure(src["source"],io.StringIO(raw.decode())).get_models())
        for record in src["chains"]:
            if record["status"]!="measured": continue
            ch=model[record["chain"]]
            res=ch[tuple(record["target_mapping"]["129"]["author_id"])]
            if res.resname!="PRO": raise ValueError("Expected proline")
            N,CA,CB=[np.asarray(res[k].coord,dtype=float) for k in ("N","CA","CB")]
            env=[]
            for rr in ch:
                if rr.id==res.id or rr.id[0]!=" ": continue
                for a in rr:
                    if a.element in ("H","D") or a.is_disordered() or a.occupancy is None or a.occupancy<=0: continue
                    if np.linalg.norm(a.coord-CB)<8:
                        env.append((rr.id[1],rr.resname,a.name,a.element,np.asarray(a.coord,dtype=float)))
            coords=np.array([e[4] for e in env])
            rows=[]
            for chi in range(-180,180,10):
                og=place(N,CA,CB,1.43,109.5,chi)
                cg=place(N,CA,CB,1.53,109.5,chi+120)
                if abs(wrap(dihedral(N,CA,CB,og)-chi))>1e-5: raise ValueError("Torsion sign mismatch")
                # L-threonine has 2S,3R; at CB priorities OG1 > CA > CG2 > H.
                # Signed determinant of priority vectors relative to implicit H: negative is R.
                hv=-unit(unit(og-CB)+unit(CA-CB)+unit(cg-CB))
                chirality=float(np.linalg.det(np.stack([og-CB-hv,CA-CB-hv,cg-CB-hv])))
                if chirality>0:
                    cg=place(N,CA,CB,1.53,109.5,chi-120)
                    hv=-unit(unit(og-CB)+unit(CA-CB)+unit(cg-CB))
                    chirality=float(np.linalg.det(np.stack([og-CB-hv,CA-CB-hv,cg-CB-hv])))
                if chirality>=0: raise ValueError("CB stereochemistry mismatch")
                for name,p in (("OG1",og),("CG2",cg)):
                    if not np.isfinite(p).all(): raise ValueError("Invalid coordinates")
                ds=np.linalg.norm(np.array([og,cg])[:,None,:]-coords[None,:,:],axis=2)
                idx=np.unravel_index(np.argmin(ds),ds.shape)
                rows.append({"chi1_deg":chi,"min_environment_distance_A":float(ds[idx]),"nearest_mutant_atom":("OG1","CG2")[idx[0]],"nearest_environment_atom":list(env[idx[1]][:4]),"pairs_below_2A":int((ds<2).sum()),"pairs_below_2_5A":int((ds<2.5).sum()),"OG1_xyz":og.tolist(),"CG2_xyz":cg.tolist(),"CB_chirality_determinant":chirality})
            output.append({"source":src["source"],"chain":record["chain"],"rows":rows})
    report={"scope":"Idealized fixed-backbone Thr129 geometric scan; no energy, relaxation or stability prediction","method":"Retain N CA CB and remove proline ring CG CD; place idealized OG1 CG2 at CB with L-threonine 3R stereochemistry; scan chi1 every 10 degrees. Compare new atoms to resolved undisordered heavy atoms of other same-chain protein residues within 8 A of CB. Distance cutoffs are descriptive, not van der Waals clash scores.","limitations":"No local relaxation, solvent, membrane, other chains, ligands, hydrogen atoms or intrarezidue clashes evaluated. Proline backbone retained and may not represent threonine equilibrium geometry. No mutant experimental coordinates.","results":output}
    Path("faah-p129t-rotamer-scan.json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps(report))
if __name__=="__main__": main()
