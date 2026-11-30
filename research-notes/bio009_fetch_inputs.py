#!/usr/bin/env python3
"""Download BIO-009 inputs; mapping and chain review remain mandatory."""
import hashlib
import json
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
import gzip

def main():
    out=Path("bio009-inputs")
    out.mkdir(exist_ok=True)
    records=[]
    for pdb in ("9ge3","9tc8"):
        for suffix,url in (
            (".cif",f"https://files.rcsb.org/download/{pdb.upper()}.cif"),
            (".xml.gz",f"https://ftp.ebi.ac.uk/pub/databases/msd/sifts/xml/{pdb}.xml.gz")
        ):
            with urllib.request.urlopen(url,timeout=60) as response:
                data=response.read(100_000_001)
            if not data or len(data)>100_000_000:
                raise ValueError("Invalid input size")
            if suffix==".cif" and not data.lstrip().lower().startswith(b"data_"+pdb.encode()):
                raise ValueError("Unexpected coordinate entry")
            if suffix==".xml.gz":
                import xml.etree.ElementTree as ET
                root=ET.fromstring(gzip.decompress(data))
                if root.get("dbAccessionId","").lower()!=pdb:
                    raise ValueError("Unexpected SIFTS entry")
            path=out/(pdb+suffix)
            path.write_bytes(data)
            records.append({"file":path.name,"source":url,"sha256":hashlib.sha256(data).hexdigest(),"bytes":len(data)})
    (out/"manifest.json").write_text(json.dumps({"retrieved_utc":datetime.now(timezone.utc).isoformat(),"status":"inputs retrieved; scientific mapping review pending","files":records},indent=2)+"\n")
if __name__=="__main__":
    main()
