#!/usr/bin/env python3
"""Sequence-mapped FAAH P129 structural audit; no mutant stability inference."""
import hashlib, io, json, math
from pathlib import Path
from urllib.request import urlopen
import numpy as np
from Bio import Align, SeqIO
from Bio.PDB import MMCIFParser, ShrakeRupley
from Bio.PDB.Polypeptide import protein_letters_3to1
from Bio.PDB.vectors import calc_dihedral

def get(url):
    with urlopen(url, timeout=90) as r: return r.read()
def sha(b): return hashlib.sha256(b).hexdigest()
ref_url="https://rest.uniprot.org/uniprotkb/O00519.fasta"
targets={129:"P",142:"K",217:"S",241:"S"}
sources=[("human_predicted","https://alphafold.ebi.ac.uk/api/prediction/O00519"),("2VYA","https://files.rcsb.org/download/2VYA.cif"),("3QKV","https://files.rcsb.org/download/3QKV.cif")]

def audit(name,url,ref):
    if name=="human_predicted":
        meta=json.loads(get(url))[0]
        url=meta["cifUrl"]
    raw=get(url)
    structure=MMCIFParser(QUIET=True).get_structure(name,io.StringIO(raw.decode()))
    model=next(structure.get_models())
    # SASA in the deposited first model, including its resolved partners.
    ShrakeRupley(n_points=960).compute(model,level="R")
    aligner=Align.PairwiseAligner()
    aligner.mode="global"; aligner.match_score=2; aligner.mismatch_score=-1
    aligner.open_gap_score=-8; aligner.extend_gap_score=-0.2
    chains=[]
    for chain in model:
        residues=[r for r in chain if r.id[0]==" " and r.resname in protein_letters_3to1]
        if len(residues)<300: continue
        seq="".join(protein_letters_3to1[r.resname] for r in residues)
        alns=aligner.align(ref,seq)
        aln=alns[0]
        mapping={}
        for (i,j),(k,l) in zip(*aln.aligned):
            mapping.update({p+1:q for p,q in zip(range(i,j),range(k,l))})
        identity=sum(ref[p-1]==seq[q] for p,q in mapping.items())/len(mapping)
        if identity<0.7 or len(mapping)<400: continue
        # Reject ambiguous target mapping across equally optimal alignments.
        for n,other in enumerate(alns):
            if n>100: raise ValueError("Too many equally optimal alignments")
            om={p+1:q for (i,j),(k,l) in zip(*other.aligned) for p,q in zip(range(i,j),range(k,l))}
            if any(om.get(p)!=mapping.get(p) for p in targets): raise ValueError("Ambiguous target mapping")
        if any(p not in mapping or seq[mapping[p]]!=aa for p,aa in targets.items()):
            chains.append({"chain":chain.id,"status":"target_missing_or_mismatch","identity":identity});continue
        rr={p:residues[mapping[p]] for p in targets}
        def heavy(r):
            atoms=[a for a in r if a.element not in ("H","D")]
            if not atoms or any(a.is_disordered() or a.occupancy is None or a.occupancy<=0 or not np.isfinite(a.coord).all() for a in atoms):
                raise ValueError("Ambiguous or invalid heavy atoms")
            return np.array([a.coord for a in atoms])
        def minimum(a,b): return float(np.linalg.norm(a[:,None,:]-b[None,:,:],axis=2).min())
        p129=rr[129]; pa=heavy(p129)
        distances={str(p):{"min_heavy_A":minimum(pa,heavy(r)),"CA_A":float(np.linalg.norm(p129["CA"].coord-r["CA"].coord))} for p,r in rr.items() if p!=129}
        contacts=[]
        for p,q in mapping.items():
            if abs(p-129)<=2: continue
            r=residues[q]
            # Skip unresolved/disordered neighbor rather than silently choosing conformer.
            try: d=minimum(pa,heavy(r))
            except ValueError:
                contacts.append({"canonical_position":p,"status":"ambiguous"});continue
            if d<=8: contacts.append({"canonical_position":p,"residue":r.resname,"distance_A":d})
        phi=psi=None
        if all(p in mapping for p in (128,130)) and mapping[128]+1==mapping[129] and mapping[129]+1==mapping[130]:
            prev,nxt=residues[mapping[128]],residues[mapping[130]]
            if all(a in r for r,a in [(prev,"C"),(p129,"N"),(p129,"CA"),(p129,"C"),(nxt,"N")]) and np.linalg.norm(prev["C"].coord-p129["N"].coord)<1.8 and np.linalg.norm(p129["C"].coord-nxt["N"].coord)<1.8:
                phi=math.degrees(calc_dihedral(*(a.get_vector() for a in [prev["C"],p129["N"],p129["CA"],p129["C"]])))
                psi=math.degrees(calc_dihedral(*(a.get_vector() for a in [p129["N"],p129["CA"],p129["C"],nxt["N"]])))
        chains.append({"chain":chain.id,"status":"measured","identity":identity,"mapped_count":len(mapping),"target_mapping":{str(p):{"author_id":list(r.id),"residue":r.resname} for p,r in rr.items()},"distances":distances,"P129_SASA_A2":float(p129.sasa),"P129_phi_deg":phi,"P129_psi_deg":psi,"P129_CA_pLDDT":float(p129["CA"].bfactor) if name=="human_predicted" else None,"contacts":contacts,"contact_counts":{str(t):sum(c.get("distance_A",math.inf)<=t for c in contacts) for t in (4,6,8)}})
    if not any(c["status"]=="measured" for c in chains): raise ValueError("No eligible chain")
    return {"source":name,"url":url,"sha256":sha(raw),"chains":chains}
def main():
    raw=get(ref_url); ref=str(SeqIO.read(io.StringIO(raw.decode()),"fasta").seq)
    if len(ref)!=579 or any(ref[p-1]!=a for p,a in targets.items()): raise ValueError("Reference mismatch")
    results=[]
    for name,url in sources:
        try: results.append(audit(name,url,ref))
        except Exception as e: results.append({"source":name,"error":str(e)})
    report={"scope":"Predicted human and experimental homolog geometry; not matched P129T stability experiment","reference_url":ref_url,"reference_sha256":sha(raw),"limitations":"SASA calculated in deposited first model, not biological assembly or membrane; predicted and experimental structures not equivalent. Contacts within mapped same-chain residues only; ambiguous neighbors reported. No mutant modeling or causal inference.","results":results}
    Path("faah-p129-structure-audit.json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps(report,indent=2))
    raise SystemExit(1 if any("error" in r for r in results) else 0)
if __name__=="__main__": main()
