"""Download experimental PDB coordinates and entry metadata with provenance."""
import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import urlopen

IDS = ("5TGZ", "5ZTY", "9GE3")

def fetch(url):
    with urlopen(url, timeout=40) as response:
        raw = response.read(50_000_001)
    if not raw or len(raw)>50_000_000:
        raise ValueError("Empty or oversized response")
    return raw

def validate(pdb, cif, metadata):
    text = cif.decode("utf-8")
    if text.splitlines()[0].strip().lower() != "data_" + pdb.lower() or "_atom_site.Cartn_x" not in text:
        raise ValueError("Unexpected coordinate file")
    if metadata["rcsb_id"].upper() != pdb:
        raise ValueError("Entry identifier mismatch")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--fetch", action="store_true")
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    records = []
    for pdb in IDS:
        urls = {"cif":f"https://files.rcsb.org/download/{pdb}.cif", "json":f"https://data.rcsb.org/rest/v1/core/entry/{pdb}"}
        paths = {k:args.output / (pdb+"."+k) for k in urls}
        raw = {k:fetch(url) if args.fetch else paths[k].read_bytes() for k,url in urls.items()}
        metadata = json.loads(raw["json"])
        validate(pdb,raw["cif"],metadata)
        if args.fetch:
            for k,path in paths.items():
                path.write_bytes(raw[k])
        records.append({"pdb":pdb,"files":{k:{"url":urls[k],"bytes":len(v),"sha256":hashlib.sha256(v).hexdigest()} for k,v in raw.items()},"methods":[x["method"] for x in metadata.get("exptl",[])],"resolution_angstrom":metadata.get("rcsb_entry_info",{}).get("resolution_combined",[])})
    report = {"protocol":"BIO-002-download-v1","processed_at":datetime.now(timezone.utc).isoformat(),"mode":"fetch" if args.fetch else "cached","records":records,"limitations":"Basic file checks only; coordinate parsing, receptor chain mapping and structural analysis pending."}
    (args.output/"manifest.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(report,indent=2))

if __name__=="__main__":
    main()
