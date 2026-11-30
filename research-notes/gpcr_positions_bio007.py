#!/usr/bin/env python3
"""Compare GPCRdb annotated generic positions; no inferred numbering."""
import json
import re
import urllib.request
from pathlib import Path
from receptor_comparison_bio004 import download, RECEPTORS

ENTRIES={"CB1":"cnr1_human","CB2":"cnr2_human","GPR55":"gpr55_human","GPR18":"gpr18_human","GPR119":"gp119_human"}
POSITIONS=["3x49","3x50","3x51","6x47","6x48","6x49","6x50","7x49","7x50","7x51","7x52","7x53"]

def load(name, entry):
    source=f"https://gpcrdb.org/services/residues/extended/{entry}/"
    with urllib.request.urlopen(source,timeout=40) as response:
        rows=json.load(response)
    if not isinstance(rows,list) or not rows:
        raise ValueError(f"Unexpected GPCRdb response for {name}")
    ref=download(RECEPTORS[name])
    observed={}
    for row in rows:
        i=row["sequence_number"]
        aa=row["amino_acid"]
        if not 1<=i<=len(ref["sequence"]) or ref["sequence"][i-1]!=aa:
            raise ValueError(f"Sequence mismatch {name} {i}")
        label=row.get("display_generic_number") or ""
        m=re.fullmatch(r"(\d+)(?:\.\d+)?x(\d+)",label)
        if not m:
            continue
        key=f"{m[1]}x{m[2]}"
        if key in observed:
            raise ValueError(f"Duplicate generic position {name} {key}")
        observed[key]={"residue":aa,"sequence_number":i,"original_label":label}
    if not observed:
        raise ValueError(f"No mapped generic positions for {name}")
    return {"source":source,"uniprot":ref["accession"],"sequence_sha256":ref["sequence_sha256"],"positions":{p:observed.get(p) for p in POSITIONS}}

def main():
    report={"analysis_id":"MOL-ECS-BIO-007","method":"GPCRdb generic residue annotations cross-checked against UniProt sequence; null denotes missing annotation, not motif absence.","limitations":"Annotation-based comparison; no inference of ligand affinity or functional equivalence.","records":{n:load(n,e) for n,e in ENTRIES.items()}}
    Path("gpcr-positions-bio007.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")

if __name__=="__main__":
    main()
