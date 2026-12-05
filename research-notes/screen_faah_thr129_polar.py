#!/usr/bin/env python3
"""Screen modeled Thr129 OH donor geometry; no observed hydrogen bonds."""
import io,json,hashlib,math
from pathlib import Path
from urllib.request import urlopen
import numpy as np
from Bio.PDB import MMCIFParser
ROOT=Path(__file__).parent
def unit(v): return v/np.linalg.norm(v)
def angle(a,b): return float(np.degrees(np.arccos(np.clip(np.dot(unit(a),unit(b)),-1,1))))
def main():
    archive=json.loads((ROOT/"faah-p129-structure-result-2026-12-05.json").read_text())
    scan=json.loads((ROOT/"faah-p129t-rotamer-result-2026-12-05.json").read_text())
    rows=[]
    for src in archive["results"]:
        with urlopen(src["url"],timeout=90) as r: raw=r.read()
        if hashlib.sha256(raw).hexdigest()!=src["sha256"]: raise ValueError("Coordinate hash mismatch")
        model=next(MMCIFParser(QUIET=True).get_structure(src["source"],io.StringIO(raw.decode())).get_models())
        for record in src["chains"]:
            ch=model[record["chain"]]
            res=ch[tuple(record["target_mapping"]["129"]["author_id"])]
            cb=np.asarray(res["CB"].coord,dtype=float)
            candidates=[]
            for rr in ch:
                if rr.id==res.id or rr.id[0]!=" ": continue
                for a in rr:
                    if a.is_disordered() or a.occupancy is None or a.occupancy<=0: continue
                    # Restrict to backbone carbonyl O with bonded C and unambiguous identity.
                    if a.name!="O" or "C" not in rr or rr["C"].is_disordered() or rr["C"].occupancy is None or rr["C"].occupancy<=0: continue
                    if np.linalg.norm(a.coord-cb)>6: continue
                    candidates.append((rr.id,rr.resname,np.array(a.coord,dtype=float),np.array(rr["C"].coord,dtype=float)))
            rs=next(r for r in scan["results"] if r["source"]==src["source"] and r["chain"]==ch.id)
            results=[]
            for rot in rs["rows"]:
                og=np.array(rot["OG1_xyz"])
                u=unit(cb-og)
                basis=np.eye(3)[np.argmin(np.abs(u))]
                v=unit(np.cross(u,basis)); w=np.cross(u,v)
                # Idealized O-H length and C-O-H angle; sample azimuth every 5 degrees.
                t=np.radians(np.arange(0,360,5)); theta=np.radians(109.5)
                hs=og+.96*(np.cos(theta)*u+np.sin(theta)*(np.cos(t)[:,None]*v+np.sin(t)[:,None]*w))
                contacts=[]
                for rid,name,o,c in candidates:
                    d=float(np.linalg.norm(o-og))
                    if not 2.5<=d<=3.5: continue
                    ac=angle(c-o,og-o)
                    ha=np.linalg.norm(hs-o,axis=1)
                    dha=np.array([angle(og-h,o-h) for h in hs])
                    ok=(ha<=2.6)&(dha>=150)&(ac>=90)
                    contacts.append({"author_residue":list(rid),"residue":name,"OG1_O_A":d,"C_O_OG1_deg":ac,"best_DHA_deg":float(dha.max()),"min_HA_A":float(ha.min()),"passing_hydrogen_orientations":int(ok.sum()),"geometry_pass":bool(ok.any())})
                results.append({"chi1_deg":rot["chi1_deg"],"contacts":contacts})
            rows.append({"source":src["source"],"chain":ch.id,"rows":results})
    report={"scope":"Idealized Thr129 donor to same-chain backbone carbonyl oxygen screen; not experimentally observed hydrogen bonds","criteria":{"donor_acceptor_A":[2.5,3.5],"H_acceptor_max_A":2.6,"DHA_min_deg":150,"carbonyl_C_O_donor_min_deg":90,"OH_length_A":.96,"CB_OG1_H_deg":109.5,"hydrogen_azimuth_step_deg":5},"limitations":"No hydrogen steric filtering, protonation model, acceptor sidechain screen, water, other chains, energy or relaxation. Proline sidechain lacks OH; no inference on total hydrogen-bond network. Cutoffs illustrative, post-hoc geometry only.","results":rows}
    Path("faah-thr129-polar-screen.json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps(report))
if __name__=="__main__": main()
