"""Regression check against archived development data; not external validation."""
import csv
import json
from pathlib import Path
from urllib.request import urlopen
from Bio.PDB.MMCIF2Dict import MMCIF2Dict
from measure_gpr55_frozen import measure

def audit_construct(d, chain, label, reference):
    # Compare declared polymer sequence, including residues without coordinates.
    asym = dict(zip(d["_struct_asym.id"], d["_struct_asym.entity_id"], strict=True))
    entity = asym[label]
    from Bio.SeqUtils import seq1
    monomers = {}
    for ent, num, mon in zip(d["_entity_poly_seq.entity_id"],
                             d["_entity_poly_seq.num"],
                             d["_entity_poly_seq.mon_id"], strict=True):
        if ent == entity:
            monomers.setdefault(int(num), set()).add(mon)
    mapping = {}
    keys = ["pdbx_db_accession","pdbx_strand_id","seq_align_beg",
            "seq_align_end","db_align_beg","db_align_end"]
    for acc, strands, b,e,u,v in zip(*(d["_struct_ref_seq."+k] for k in keys), strict=True):
        if acc != "Q9Y2T6" or chain not in [s.strip() for s in strands.split(",")]:
            continue
        b,e,u,v = map(int,(b,e,u,v))
        if e-b != v-u or not (1 <= u <= v <= len(reference)):
            raise ValueError("Alignment requires manual review")
        for a,p in zip(range(b,e+1),range(u,v+1)):
            if a in mapping and mapping[a] != p:
                raise ValueError("Conflicting sequence mapping")
            mapping[a] = p
    if not mapping or len(set(mapping.values())) != len(mapping):
        raise ValueError("Empty or nonunique reference mapping")
    mismatches = []
    uncertain = []
    matched = 0
    for a,p in sorted(mapping.items()):
        mons = monomers.get(a,set())
        if len(mons) != 1:
            uncertain.append({"label_seq_id":a,"uniprot_position":p,"monomers":sorted(mons)})
            continue
        residue = seq1(next(iter(mons)), undef_code="X")
        if residue == "X":
            uncertain.append({"label_seq_id":a,"uniprot_position":p,"monomers":sorted(mons)})
        elif residue != reference[p-1]:
            mismatches.append({"label_seq_id":a,"uniprot_position":p,
                               "reference":reference[p-1],"construct":residue})
        else:
            matched += 1
    return {"entity":entity,"polymer_positions":len(monomers),
            "mapped_positions":len(mapping),"identical_positions":matched,
            "mismatches":mismatches,"uncertain_positions":uncertain,
            "unmapped_construct_positions":sorted(set(monomers)-set(mapping)),
            "unmapped_reference_positions":sorted(set(range(1,len(reference)+1))-set(mapping.values())),
            "method":"Declared mmCIF linear alignment; differences require interpretation, not automatically mutations."}

ROOT = Path(__file__).parent
IDS = "9TC7 9TC8 9IYA 9TC9 9GE2 9GE3 8ZX4 8ZX5 9IY8".split()
# Author chains cross-checked against RCSB entry annotations for 9IYA, 8ZX5 and 9IY8.
KNOWN = {"9TC7":"A","9TC8":"A","9TC9":"R","9GE2":"R","9GE3":"R","8ZX4":"R","9IYA":"A","8ZX5":"R","9IY8":"R"}
TOL = 1e-6
with (ROOT / "publication-data/gpr55_activation_benchmark.csv").open() as f:
    rows = {r["metric"]: r for r in csv.DictReader(f)}
# Verify the canonical reference independently of the archived residue labels.
with urlopen("https://rest.uniprot.org/uniprotkb/Q9Y2T6.fasta", timeout=60) as response:
    fasta = response.read().decode("utf-8")
header, *sequence_lines = fasta.splitlines()
if not header.startswith(">") or "|Q9Y2T6|" not in header:
    raise ValueError("Unexpected UniProt accession")
sequence = "".join(sequence_lines)
expected_residues = {119:"R",239:"F",274:"M",288:"Y"}
observed_residues = {p:sequence[p-1] for p in expected_residues}
if observed_residues != expected_residues:
    raise ValueError(f"Canonical residue mismatch: {observed_residues}")
import hashlib
reference = {"accession":"Q9Y2T6","header":header,"length":len(sequence),
             "sequence_sha256":hashlib.sha256(sequence.encode()).hexdigest(),
             "positions":observed_residues}
out = []
for pdb in IDS:
    try:
        path = Path("gpr55-regression-input") / (pdb + ".cif")
        path.parent.mkdir(exist_ok=True)
        with urlopen(f"https://files.rcsb.org/download/{pdb}.cif", timeout=60) as response:
            path.write_bytes(response.read())
        d = MMCIF2Dict(str(path))
        chains = {ch.strip() for acc, strands in zip(
            d["_struct_ref_seq.pdbx_db_accession"], d["_struct_ref_seq.pdbx_strand_id"], strict=True)
            if acc == "Q9Y2T6" for ch in strands.split(",")}
        if pdb in KNOWN:
            chain = KNOWN[pdb]
            if chain not in chains:
                raise ValueError("Archived chain absent from current mapping")
        elif len(chains) == 1:
            chain = next(iter(chains))
        else:
            raise ValueError("Ambiguous chain; manual review required")
        result = measure(path, chain)
        construct_audit = audit_construct(d, chain, result['label_chain'], sequence)
        expected = {"M274_F239": float(rows["M274–F239 CA"][pdb]),
                    "R119_Y288": float(rows["R119–Y288 CA"][pdb])}
        errors = {k: abs(result["distances_A"][k]-v) for k,v in expected.items()}
        out.append({"pdb":pdb,"measurement":result,"construct_sequence_audit":construct_audit,"expected_A":expected,
                    "absolute_error_A":errors,"pass":all(v <= TOL for v in errors.values()),
                    "chain_source":"RCSB annotation checked" if pdb in {"9IYA","8ZX5","9IY8"} else ("archived chain" if pdb in KNOWN else "unique accession mapping, provisional")})
    except Exception as exc:
        out.append({"pdb":pdb,"pass":False,"error":str(exc)})
report = {"canonical_reference":reference,"scope":"development-set regression only", "tolerance_A":TOL,"results":out}
Path("gpr55-regression.json").write_text(json.dumps(report,indent=2)+"\n")
print(json.dumps(report,indent=2))
raise SystemExit(0 if all(r["pass"] for r in out) else 1)
