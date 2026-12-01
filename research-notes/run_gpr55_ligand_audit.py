"""QC-09: fetch RCSB coordinates and CCD references, then audit coverage.
Run with Python 3.12 and biopython==1.85. Outputs are local, not published automatically.
"""
import argparse
import json
import re
from pathlib import Path
from urllib.request import urlopen
from Bio.PDB.MMCIF2Dict import MMCIF2Dict
from gpr55_ligand_quality import audit

ROOT = Path(__file__).resolve().parent

def fetch(url, path):
    if not path.exists():
        with urlopen(url, timeout=60) as response:
            data = response.read(50_000_001)
        if len(data)>50_000_000 or not data.strip().startswith(b"data_"):
            raise ValueError("Invalid or oversized CIF response")
        tmp=path.with_suffix(".tmp")
        tmp.write_bytes(data)
        tmp.replace(path)
    return path

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out",type=Path,required=True)
    args=parser.parse_args()
    args.out.mkdir(parents=True,exist_ok=True)
    rows=json.loads((ROOT/"gpr55-quality-register.json").read_text(encoding="utf-8"))["structures"]
    reports=[]
    for row in rows:
        pdb,ccd=row["pdb"],row["ccd"]
        try:
            if not re.fullmatch(r"[A-Z0-9]{4}",pdb) or not re.fullmatch(r"[A-Z0-9]{1,5}",ccd):
                raise ValueError("Invalid identifiers")
            structure_url=f"https://files.rcsb.org/download/{pdb}.cif"
            reference_url=f"https://files.rcsb.org/ligands/download/{ccd}.cif"
            structure=fetch(structure_url,args.out/f"pdb-{pdb}.cif")
            reference=fetch(reference_url,args.out/f"ccd-{ccd}.cif")
            d=MMCIF2Dict(str(structure))
            if d.get("_entry.id",[""])[0].upper()!=pdb:
                raise ValueError("Structure identity mismatch")
            instances={chain for comp,chain,model in zip(d["_atom_site.label_comp_id"],
                       d["_atom_site.label_asym_id"],d["_atom_site.pdbx_PDB_model_num"],strict=True)
                       if comp==ccd and model=="1"}
            if len(instances)!=1:
                raise ValueError(f"Expected one ligand instance; found {sorted(instances)}")
            report=audit(structure,reference,ccd,next(iter(instances)))
            report.update(pdb=pdb,structure_url=structure_url,reference_url=reference_url)
        except Exception as exc:
            report=dict(pdb=pdb,ccd=ccd,status="not_evaluated",error=str(exc))
        reports.append(report)
    output=dict(scope="CCD atom name and element coverage only; not biological validation",
                records=reports)
    (args.out/"ligand-audit.json").write_text(json.dumps(output,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(output,indent=2))
    return 0 if all(r["status"]=="name_element_coverage_pass" for r in reports) else 2

if __name__=="__main__":
    raise SystemExit(main())
