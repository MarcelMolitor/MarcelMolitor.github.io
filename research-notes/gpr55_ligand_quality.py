"""QC-08: compare modeled ligand heavy atoms with a supplied CCD definition.
Atom-name and element coverage only, not chemical or structural validation.
"""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
from Bio.PDB.MMCIF2Dict import MMCIF2Dict

def audit(structure, reference, ccd, instance):
    model = MMCIF2Dict(str(structure))
    ref = MMCIF2Dict(str(reference))
    if ref.get("_chem_comp.id") != [ccd]:
        raise ValueError("CCD reference identity mismatch")
    expected = {}
    for comp, atom, elem in zip(*(ref["_chem_comp_atom."+k] for k in
            ("comp_id","atom_id","type_symbol")), strict=True):
        if comp != ccd:
            raise ValueError("Unexpected component in reference")
        if elem.upper() in ("H","D"):
            continue
        if atom in expected:
            raise ValueError("Duplicate reference atom")
        expected[atom] = elem.upper()
    if not expected:
        raise ValueError("Empty reference heavy atom set")
    observed = []
    keys = ("label_comp_id","label_asym_id","label_atom_id","type_symbol",
            "pdbx_PDB_model_num","occupancy","label_alt_id","auth_seq_id")
    for comp, chain, atom, elem, modelnum, occ, alt, seq in zip(
            *(model["_atom_site."+k] for k in keys), strict=True):
        if comp == ccd and chain == instance and modelnum == "1" and float(occ)>0 and elem.upper() not in ("H","D"):
            observed.append((atom,elem.upper(),alt,seq))
    counts = Counter(r[0] for r in observed)
    missing = sorted(expected.keys()-counts.keys())
    extra = sorted(counts.keys()-expected.keys())
    mismatches = sorted({a for a,e,_,_ in observed if a in expected and expected[a]!=e})
    duplicates = sorted(a for a,n in counts.items() if n>1)
    alternatives = sorted({a for a,_,alt,_ in observed if alt not in (".","?")})
    ambiguous = len({r[3] for r in observed})>1
    flags = []
    if not observed: flags.append("missing_instance")
    if missing: flags.append("missing_atoms")
    if extra: flags.append("unexpected_atoms")
    if mismatches: flags.append("element_mismatch")
    if duplicates: flags.append("duplicate_atoms")
    if alternatives: flags.append("alternate_conformers")
    if ambiguous: flags.append("ambiguous_instance")
    return dict(ccd=ccd,instance=instance,expected_heavy_atoms=len(expected),
                observed_unique_heavy_atoms=len(counts),matched_names=len(expected.keys() & counts.keys()),
                missing=missing,extra=extra,element_mismatches=mismatches,duplicates=duplicates,
                alternate_atoms=alternatives,flags=flags,status="review" if flags else "name_element_coverage_pass",
                structure_sha256=hashlib.sha256(structure.read_bytes()).hexdigest(),
                reference_sha256=hashlib.sha256(reference.read_bytes()).hexdigest(),
                scope="Atom name/element coverage only; no bond, stereochemistry, density or pharmacology validation")

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("structure",type=Path)
    p.add_argument("reference",type=Path)
    p.add_argument("--ccd",required=True)
    p.add_argument("--instance",required=True,help="Ligand label_asym_id, not receptor chain")
    a=p.parse_args()
    result=audit(a.structure,a.reference,a.ccd,a.instance)
    print(json.dumps(result,indent=2))
    return 0 if not result["flags"] else 2

if __name__=="__main__":
    raise SystemExit(main())
