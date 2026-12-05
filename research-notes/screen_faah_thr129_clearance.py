#!/usr/bin/env python3
"""Sensitivity of idealized Thr129 donor geometry to H-heavy atom clearance."""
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
            env=[]
            for rr in ch:
                if rr.id==res.id or rr.id[0]!=" ": continue
                for a in rr:
                    if a.is_disordered() or a.occupancy is None or a.occupancy<=0: continue
                    if a.element.upper() in ("C","N","O","S","P") and np.linalg.norm(a.coord-cb)<=8:
                        env.append((rr.id,a.name,a.element.upper(),np.asarray(a.coord,dtype=float)))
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
                cg=np.array(rot["CG2_xyz"])
                local=env+[(res.id,k,"C" if k!="N" and k!="O" else k,np.asarray(res[k].coord,dtype=float)) for k in ("N","CA","C","O")]+[(res.id,"CG2","C",cg)]
                for rid,name,o,c in candidates:
                    d=float(np.linalg.norm(o-og))
                    if not 2.5<=d<=3.5: continue
                    ac=angle(c-o,og-o)
                    ha=np.linalg.norm(hs-o,axis=1)
                    dha=np.array([angle(og-h,o-h) for h in hs])
                    ok=(ha<=2.6)&(dha>=150)&(ac>=90)
                    # Exclude intended acceptor from generic clearance: its H distance is screened separately.
                    others=[e for e in local if not (e[0]==rid and e[1]=="O")]
                    radii={"C":1.70,"N":1.55,"O":1.52,"S":1.80,"P":1.80}
                    clearance=np.min(np.linalg.norm(hs[:,None,:]-np.array([e[3] for e in others])[None,:,:],axis=2)-np.array([1.20+radii[e[2]] for e in others])[None,:],axis=1)
                    sensitivity={str(t):int((ok&(clearance>=-t)).sum()) for t in (0.4,0.6,0.8,1.0)}
                    contacts.append({"clearance_sensitivity":sensitivity,"author_residue":list(rid),"residue":name,"OG1_O_A":d,"C_O_OG1_deg":ac,"best_DHA_deg":float(dha.max()),"min_HA_A":float(ha.min()),"passing_hydrogen_orientations":int(ok.sum()),"geometry_pass":bool(ok.any())})
                results.append({"chi1_deg":rot["chi1_deg"],"contacts":contacts})
            rows.append({"source":src["source"],"chain":ch.id,"rows":results})
    report={"clearance_method":"Illustrative H radius 1.20 A plus element radii C 1.70 N 1.55 O 1.52 S/P 1.80; allow overlap 0.4/0.6/0.8/1.0 A; intended carbonyl acceptor excluded from generic clearance; mutant CB/OG1 excluded as bonded or 1-3 neighbors; mutant N CA C O CG2 included, so results depend on treatment of local covalent geometry. No other hydrogens, other chains, solvent or ligand. Not a force field.","scope":"Idealized Thr129 donor to same-chain backbone carbonyl oxygen screen; not experimentally observed hydrogen bonds","criteria":{"donor_acceptor_A":[2.5,3.5],"H_acceptor_max_A":2.6,"DHA_min_deg":150,"carbonyl_C_O_donor_min_deg":90,"OH_length_A":.96,"CB_OG1_H_deg":109.5,"hydrogen_azimuth_step_deg":5},"limitations":"Illustrative H-heavy atom clearance only, no protonation model, acceptor sidechain screen, water, other chains, energy or relaxation. Proline sidechain lacks OH; no inference on total hydrogen-bond network. Cutoffs illustrative, post-hoc geometry only.","results":rows}
    Path("faah-thr129-clearance-screen.json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps(report))
if __name__=="__main__": main()
