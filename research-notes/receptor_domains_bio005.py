#!/usr/bin/env python3
"""BIO-005: compare annotated transmembrane segments, not structural equivalence."""
import json
import hashlib
import itertools
import urllib.request
from pathlib import Path
from receptor_comparison_bio004 import RECEPTORS, align

def load(name, accession):
    url = f"https://rest.uniprot.org/uniprotkb/{accession}.json"
    with urllib.request.urlopen(url, timeout=30) as response:
        entry = json.load(response)
    if entry["primaryAccession"] != accession or entry["organism"]["taxonId"] != 9606:
        raise ValueError(f"Unexpected reference: {name}")
    seq = entry["sequence"]["value"]
    segments = []
    for feature in entry.get("features", []):
        if feature["type"] != "Transmembrane":
            continue
        loc = feature["location"]
        start, end = loc["start"], loc["end"]
        if any(x.get("modifier", "EXACT") != "EXACT" for x in (start, end)):
            raise ValueError(f"Uncertain segment boundary: {name}")
        a, b = start["value"], end["value"]
        if not 1 <= a <= b <= len(seq):
            raise ValueError(f"Invalid segment: {name}")
        segments.append({"start":a,"end":b,"sequence":seq[a-1:b],"evidences":feature.get("evidences",[])})
    segments.sort(key=lambda x:x["start"])
    if len(segments) != 7 or any(a["end"] >= b["start"] for a,b in zip(segments,segments[1:])):
        raise ValueError(f"Expected seven nonoverlapping annotations: {name}")
    return {"accession":accession,"source":url,"sequence_sha256":hashlib.sha256(seq.encode()).hexdigest(),
            "sequence_version":entry.get("entryAudit",{}).get("sequenceVersion"),"segments":segments}

def main():
    records = {name:load(name, acc) for name,acc in RECEPTORS.items()}
    comparisons = []
    for a,b in itertools.combinations(records,2):
        domains = [{"domain":i+1, **align(x["sequence"],y["sequence"])}
                   for i,(x,y) in enumerate(zip(records[a]["segments"],records[b]["segments"]))]
        matches = sum(d["matches"] for d in domains)
        columns = sum(d["alignment_columns"] for d in domains)
        comparisons.append({"a":a,"b":b,"domains":domains,
                            "pooled_identity_percent":round(100*matches/columns,3)})
    assert len(comparisons)==10 and sum(len(c["domains"]) for c in comparisons)==70
    report={"analysis_id":"MOL-ECS-BIO-005","method":"Ordinal UniProt transmembrane annotations, seven segments per receptor, independently aligned using BIO-004 global scoring; pooled identity includes gaps.",
            "limitations":"Annotation boundaries and evidence vary. Ordinal pairing is not a structure-based or GPCR generic-number alignment. No motif conservation, ligand binding or functional inference established.",
            "records":records,"comparisons":comparisons}
    Path("receptor-domains-bio005.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")

if __name__=="__main__":
    main()
