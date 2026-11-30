"""Archive SIFTS segment mappings; do not infer residue correspondence."""
import argparse
import hashlib
import json
from pathlib import Path
from download_bio002 import fetch
from map_bio002_chains import TARGETS

def extract(data, pdb, accession):
    source = data[pdb.lower()]["UniProt"][accession]
    rows = []
    for m in source["mappings"]:
        start, end = m["start"]["residue_number"], m["end"]["residue_number"]
        ustart, uend = m["unp_start"], m["unp_end"]
        if not (1 <= start <= end and 1 <= ustart <= uend):
            raise ValueError("Invalid segment boundaries")
        rows.append({"label_asym_id":m["struct_asym_id"],"author_chain_id":m["chain_id"],"entity_id":m.get("entity_id"),"pdb_start":m["start"],"pdb_end":m["end"],"uniprot_start":ustart,"uniprot_end":uend,"equal_span_lengths":end-start==uend-ustart})
    if not rows:
        raise ValueError("No matching SIFTS segments")
    return rows

def analyze(root, retrieve=False):
    root.mkdir(parents=True, exist_ok=True)
    records = {}
    for pdb, acc in TARGETS.items():
        url = f"https://www.ebi.ac.uk/pdbe/api/mappings/uniprot/{pdb.lower()}"
        path = root / f"{pdb}_sifts.json"
        raw = fetch(url) if retrieve else path.read_bytes()
        rows = extract(json.loads(raw), pdb, acc)
        if retrieve:
            path.write_bytes(raw)
        records[pdb] = {"accession":acc,"source":url,"sha256":hashlib.sha256(raw).hexdigest(),"segments":rows}
    return {"protocol":"BIO-002-SIFTS-segments-v1","entries":records,"limitations":"Segment endpoints only. Equal span length is not proof of residue-by-residue correspondence, identity, or observed coordinates. No interpolation or structural alignment performed."}

if __name__ == "__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("cache", type=Path)
    p.add_argument("--fetch", action="store_true")
    args=p.parse_args()
    print(json.dumps(analyze(args.cache,args.fetch),indent=2))
