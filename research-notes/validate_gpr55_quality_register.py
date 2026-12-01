"""Validate QC-05 data integrity, not scientific validity."""
import json
import math
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def validate(data):
    if data["schema_version"] != "1.0":
        raise ValueError("Unsupported schema")
    rows = data["structures"]
    if not isinstance(rows, list) or not rows:
        raise ValueError("Empty or invalid structure list")
    seen = set()
    for r in rows:
        pdb = r["pdb"]
        if not re.fullmatch(r"[A-Z0-9]{4}", pdb) or pdb in seen:
            raise ValueError(f"Invalid or duplicate PDB: {pdb}")
        seen.add(pdb)
        if not re.fullmatch(r"[A-Z0-9]{1,5}", r["ccd"]):
            raise ValueError(f"{pdb}: invalid CCD")
        d = r["d_angstrom"]
        if type(d) not in (int,float) or not math.isfinite(d):
            raise ValueError(f"{pdb}: nonfinite index")
        counts = []
        for residue, expected in (("glu98",9),("arg253",11)):
            n = r[residue+"_observed"]
            if r[residue+"_expected"] != expected:
                raise ValueError(f"{pdb}: wrong expected atom count")
            if n is not None and (type(n) is not int or not 0 <= n <= expected):
                raise ValueError(f"{pdb}: invalid observed atom count")
            counts.append(n)
        status = ("incomplete" if any(n is not None and n < e for n,e in zip(counts,(9,11)))
                  else "unknown" if None in counts else "reported_complete")
        if r["target_completeness"] != status:
            raise ValueError(f"{pdb}: inconsistent completeness status")
        if r["ligand_completeness"] != "unknown":
            raise ValueError(f"{pdb}: ligand completeness outside QC-05 scope")
        source = r["source_report"]
        if not re.fullmatch(r"[a-z0-9-]+\.md",source) or not (ROOT/source).is_file():
            raise ValueError(f"{pdb}: missing source report")
    return len(rows)

if __name__ == "__main__":
    data = json.loads((ROOT/"gpr55-quality-register.json").read_text(encoding="utf-8"))
    print(f"PASS: {validate(data)} structure records; schema and internal consistency only")
