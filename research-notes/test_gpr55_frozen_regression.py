"""Regression check against archived development data; not external validation."""
import csv
import json
from pathlib import Path
from urllib.request import urlopen
from Bio.PDB.MMCIF2Dict import MMCIF2Dict
from measure_gpr55_frozen import measure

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
        expected = {"M274_F239": float(rows["M274–F239 CA"][pdb]),
                    "R119_Y288": float(rows["R119–Y288 CA"][pdb])}
        errors = {k: abs(result["distances_A"][k]-v) for k,v in expected.items()}
        out.append({"pdb":pdb,"measurement":result,"expected_A":expected,
                    "absolute_error_A":errors,"pass":all(v <= TOL for v in errors.values()),
                    "chain_source":"RCSB annotation checked" if pdb in {"9IYA","8ZX5","9IY8"} else ("archived chain" if pdb in KNOWN else "unique accession mapping, provisional")})
    except Exception as exc:
        out.append({"pdb":pdb,"pass":False,"error":str(exc)})
report = {"canonical_reference":reference,"scope":"development-set regression only", "tolerance_A":TOL,"results":out}
Path("gpr55-regression.json").write_text(json.dumps(report,indent=2)+"\n")
print(json.dumps(report,indent=2))
raise SystemExit(0 if all(r["pass"] for r in out) else 1)
