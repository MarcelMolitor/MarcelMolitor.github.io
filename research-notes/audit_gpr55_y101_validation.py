#!/usr/bin/env python3
"""Retrieve wwPDB validation for Y101/S277/N278 with explicit coordinate mapping."""
import gzip
import json
import hashlib
from pathlib import Path
from urllib.request import urlopen
import xml.etree.ElementTree as ET
from Bio.PDB.MMCIF2Dict import MMCIF2Dict

CHAINS = {"9TC7":"A","9TC8":"A","9IYA":"A","9TC9":"R","9GE2":"R","9GE3":"R","8ZX4":"R","8ZX5":"R","9IY8":"R"}
TARGETS = {101:"TYR",277:"SER",278:"ASN"}
def fetch(url):
    with urlopen(url, timeout=60) as response:
        return response.read()

def polar_geometry(d, chain, mapping):
    import math
    wanted = {101:{"N","CA","CB","CG","CD1","CD2","OH"},277:{"CA","OG"},278:{"N","CA","CB","OD1","ND2","CG"}}
    coords = {}
    labels = set()
    keys = ["auth_asym_id","label_asym_id","label_seq_id","label_comp_id","label_atom_id",
            "pdbx_PDB_model_num","label_alt_id","occupancy","Cartn_x","Cartn_y","Cartn_z"]
    for ch,label,seq,res,atom,model,alt,occ,x,y,z in zip(*(d["_atom_site."+k] for k in keys),strict=True):
        if ch != chain or model != "1" or not seq.isdigit():
            continue
        pos = mapping.get(int(seq))
        if pos not in wanted or atom not in wanted[pos]:
            continue
        key = (pos,atom)
        xyz = tuple(map(float,(x,y,z)))
        occupancy = float(occ)
        if res != TARGETS[pos] or alt not in (".","?") or key in coords or not math.isfinite(occupancy) or occupancy <= 0 or not all(map(math.isfinite,xyz)):
            raise ValueError(f"Ambiguous or invalid polar atom: {key}")
        coords[key] = xyz
        labels.add(label)
    required = {(p,a) for p,atoms in wanted.items() for a in atoms}
    if set(coords) != required or len(labels) != 1:
        raise ValueError("Missing or ambiguous sidechain atoms")
    y = coords[101,"OH"]
    s = math.dist(y,coords[277,"OG"])
    o = math.dist(y,coords[278,"OD1"])
    n = math.dist(y,coords[278,"ND2"])
    from Bio.PDB.vectors import Vector, calc_dihedral
    def torsion(atoms, position=278):
        angle = math.degrees(calc_dihedral(*(Vector(*coords[position,a]) for a in atoms)))
        if not math.isfinite(angle):
            raise ValueError("Invalid sidechain torsion")
        return angle
    chi1 = torsion(("N","CA","CB","CG"))
    chi2 = torsion(("CA","CB","CG","OD1"))
    chi2_nd2 = torsion(("CA","CB","CG","ND2"))
    ca_distance = math.dist(y,coords[278,"CA"])
    cg_distance = math.dist(y,coords[278,"CG"])
    ychi1 = torsion(("N","CA","CB","CG"),101)
    ychi2 = torsion(("CA","CB","CG","CD1"),101)
    ychi2_cd2 = torsion(("CA","CB","CG","CD2"),101)
    return {"Y101_chi1_deg":ychi1,"Y101_chi2_CD1_deg":ychi2,
            "Y101_chi2_CD2_deg":ychi2_cd2,
            "Y101_CA_N278_CA_A":math.dist(coords[101,"CA"],coords[278,"CA"]),
            "Y101_CA_S277_CA_A":math.dist(coords[101,"CA"],coords[277,"CA"]),
            "Y101_CA_N278_CG_A":math.dist(coords[101,"CA"],coords[278,"CG"]),
            "Y101_CG_N278_CA_A":math.dist(coords[101,"CG"],coords[278,"CA"]),
            "Y101_CA_OH_A":math.dist(coords[101,"CA"],y),
            "N278_chi1_deg":chi1,"N278_chi2_OD1_deg":chi2,
            "N278_chi2_ND2_deg":chi2_nd2,
            "Y101_OH_N278_CA_A":ca_distance,"Y101_OH_N278_CG_A":cg_distance,
            "Y101_OH_S277_OG_A":s,"Y101_OH_N278_OD1_A":o,
            "Y101_OH_N278_ND2_A":n,"minimum_terminal_distance_A":min(o,n),
            "oxygen_only_contrast_A":o-s,"nitrogen_only_contrast_A":n-s,
            "terminal_identity_swap_changes_oxygen_distance_A":n-o,
            "interpretation":"Hypothetical terminal atom identity swap at fixed coordinates only; not a physical rotation or refined model. Minimum distance is invariant under the swap. No hydrogen bond or donor angle inferred."}

def audit(pdb, chain):
    path = Path(pdb+".cif")
    path.write_bytes(fetch(f"https://files.rcsb.org/download/{pdb}.cif"))
    d = MMCIF2Dict(str(path))
    keys = ["pdbx_db_accession","pdbx_strand_id","seq_align_beg","seq_align_end","db_align_beg","db_align_end"]
    mapping = {}
    for acc, strands,b,e,u,v in zip(*(d["_struct_ref_seq."+k] for k in keys),strict=True):
        if acc != "Q9Y2T6" or chain not in [s.strip() for s in strands.split(",")]:
            continue
        b,e,u,v = map(int,(b,e,u,v))
        if e-b != v-u:
            raise ValueError("Nonlinear alignment")
        for a,p in zip(range(b,e+1),range(u,v+1)):
            if a in mapping and mapping[a] != p:
                raise ValueError("Conflicting mapping")
            mapping[a]=p
    keys = ["auth_asym_id","label_seq_id","auth_seq_id","pdbx_PDB_ins_code","label_comp_id","label_atom_id","pdbx_PDB_model_num"]
    target_ids = {}
    for ch,seq,num,ins,res,atom,model in zip(*(d["_atom_site."+k] for k in keys),strict=True):
        if ch != chain or atom != "CA" or model != "1" or not seq.isdigit():
            continue
        pos = mapping.get(int(seq))
        if pos in TARGETS:
            if res != TARGETS[pos]:
                raise ValueError(f"Unexpected residue {pos}: {res}")
            target_ids.setdefault(pos,set()).add((num,"" if ins in (".","?") else ins,res))
    p = pdb.lower()
    raw = fetch(f"https://files.wwpdb.org/pub/pdb/validation_reports/{p[1:3]}/{p}/{p}_validation.xml.gz")
    root = ET.fromstring(gzip.decompress(raw))
    result = []
    for pos,res in TARGETS.items():
        ids = target_ids.get(pos,set())
        if len(ids) != 1:
            result.append({"position":pos,"status":"missing_or_ambiguous_coordinate"})
            continue
        num,ins,res = next(iter(ids))
        hits = [e.attrib for e in root.iter() if e.tag.split("}")[-1]=="ModelledSubgroup"
                and e.get("chain")==chain and e.get("resnum")==num
                and (e.get("icode") or "").strip() in (ins,) and e.get("resname")==res
                and e.get("model","1")=="1"]
        result.append({"position":pos,"author_residue":num,"insertion":ins,
                       "status":"matched" if len(hits)==1 else "missing_or_ambiguous_validation",
                       "validation_attributes":hits})
    return {"pdb":pdb,"chain":chain,"coordinate_sha256":hashlib.sha256(path.read_bytes()).hexdigest(),
            "validation_gzip_sha256":hashlib.sha256(raw).hexdigest(),"residues":result,
            "polar_geometry":polar_geometry(d,chain,mapping)}

if __name__=="__main__":
    results=[]
    for pdb,chain in CHAINS.items():
        try:
            results.append(audit(pdb,chain))
        except Exception as exc:
            results.append({"pdb":pdb,"error":str(exc)})
    report={"scope":"local validation extraction, not mechanistic inference","results":results}
    Path("gpr55-y101-validation.json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps(report,indent=2))
    raise SystemExit(0 if all(len(r.get("residues",[]))==3 and all(x["status"]=="matched" for x in r["residues"]) for r in results) else 1)
