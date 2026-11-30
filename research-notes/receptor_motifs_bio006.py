#!/usr/bin/env python3
"""Exploratory literal motif scan, not a homology or generic-position assignment."""
import re
import json
from pathlib import Path
from receptor_comparison_bio004 import RECEPTORS, download

PATTERNS = {"DRY":r"DRY","NPxxY":r"NP..Y","CWxP":r"CW.P"}

def scan(sequence):
    return {name:[{"start_1based":m.start()+1,"end_1based":m.start()+len(m.group(1)),
                   "match":m.group(1),
                   "context":sequence[max(0,m.start()-5):m.start()+len(m.group(1))+5]}
                  for m in re.finditer("(?=("+pattern+"))",sequence)]
            for name,pattern in PATTERNS.items()}

def main():
    assert scan("AADRYNPACY")[ "DRY"][0]["start_1based"]==3
    assert scan("AADRYNPACY")["NPxxY"][0]["match"]=="NPACY"
    assert not scan("AAAA")["CWxP"]
    records={}
    for name,accession in RECEPTORS.items():
        record=download(accession)
        records[name]={**record,"motifs":scan(record["sequence"])}
    result={"analysis_id":"MOL-ECS-BIO-006","records":records,
            "method":"Exact overlapping regex scan on full human reference sequences; x denotes any residue; 1-based inclusive positions.",
            "limitations":"Literal hits may occur outside homologous GPCR positions. Absence of a hit does not exclude a functional variant. Verify with GPCRdb generic numbering and curated structural alignments before interpreting conservation."}
    Path("receptor-motifs-bio006.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")

if __name__=="__main__":
    main()
