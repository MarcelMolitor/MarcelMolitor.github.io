"""Target-residue completeness audit; not a structural validation score."""
import argparse
import hashlib
import json
from pathlib import Path
from Bio.PDB.MMCIF2Dict import MMCIF2Dict

EXPECTED = {98: ("GLU", set("N CA C O CB CG CD OE1 OE2".split())),
            253: ("ARG", set("N CA C O CB CG CD NE CZ NH1 NH2".split()))}

def audit(path, chain):
    d = MMCIF2Dict(str(path))
    prefix = "_struct_ref_seq."
    mapping = {}
    for acc, chains, b, e, u, v in zip(*(d[prefix+k] for k in (
            "pdbx_db_accession", "pdbx_strand_id", "seq_align_beg",
            "seq_align_end", "db_align_beg", "db_align_end")), strict=True):
        if acc != "Q9Y2T6" or chain not in chains.split(","):
            continue
        b,e,u,v = map(int,(b,e,u,v))
        if e-b != v-u:
            raise ValueError("Nonlinear mapping requires manual review")
        for i,j in zip(range(b,e+1),range(u,v+1)):
            if i in mapping and mapping[i] != j:
                raise ValueError("Conflicting canonical mapping")
            mapping[i] = j
    if not mapping:
        raise ValueError("No matching UniProt mapping")
    atoms = {p: [] for p in EXPECTED}
    keys = ("auth_asym_id","label_seq_id","label_comp_id","label_atom_id",
            "type_symbol","pdbx_PDB_model_num","occupancy","label_alt_id","label_asym_id")
    for ch,seq,res,atom,element,model,occ,alt,asym in zip(
            *(d["_atom_site."+k] for k in keys), strict=True):
        if ch != chain or not seq.isdigit() or model != "1":
            continue
        pos = mapping.get(int(seq))
        if pos in atoms and element.upper() not in ("H","D") and float(occ)>0:
            atoms[pos].append((res,atom,alt,asym))
    results = []
    for pos,(res,expected) in EXPECTED.items():
        rows = atoms[pos]
        names = {r[1] for r in rows if r[0]==res}
        flags = []
        if not rows: flags.append("missing_residue")
        if any(r[0]!=res for r in rows): flags.append("identity_mismatch")
        if any(r[2] not in (".","?") for r in rows): flags.append("alternate_conformer")
        if len({r[3] for r in rows})>1: flags.append("ambiguous_chain")
        if len(rows)!=len({r[1] for r in rows}): flags.append("duplicate_atom")
        missing = sorted(expected-names)
        if missing: flags.append("missing_atoms")
        results.append(dict(position=pos, residue=res, observed_expected=len(names & expected),
                            expected=len(expected), missing=missing, flags=flags,
                            status="pass" if not flags else "review"))
    return dict(file=path.name, chain=chain, sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
                target_residues=results, status="pass" if all(r["status"]=="pass" for r in results) else "review",
                scope="Target residue completeness only; ligand completeness and model accuracy not assessed")

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cif",type=Path)
    parser.add_argument("--chain",required=True)
    args=parser.parse_args()
    result=audit(args.cif,args.chain)
    print(json.dumps(result,indent=2))
    return 0 if result["status"]=="pass" else 2

if __name__=="__main__":
    raise SystemExit(main())
