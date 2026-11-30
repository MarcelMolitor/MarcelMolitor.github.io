"""Identify receptor polymer entities via exact UniProt accession references.
Candidates only: fusion boundaries and residue mapping require separate validation.
"""
import argparse
import hashlib
import json
from pathlib import Path
from download_bio002 import fetch

TARGETS = {"5TGZ": "P21554", "5ZTY": "P34972", "9GE3": "Q9Y2T6"}

def candidates(entry, entities, accession):
    hits = []
    for entity in entities:
        ids = entity["rcsb_polymer_entity_container_identifiers"]
        refs = ids.get("reference_sequence_identifiers", [])
        matched = [r for r in refs if r.get("database_name") == "UniProt" and r.get("database_accession") == accession]
        if matched:
            if ids["entry_id"].upper() != entry:
                raise ValueError("Polymer entity entry mismatch")
            hits.append({"entity_id": ids["entity_id"], "label_asym_ids": ids.get("asym_ids", []), "author_asym_ids": ids.get("auth_asym_ids", []), "references": refs, "description": entity.get("rcsb_polymer_entity", {}).get("pdbx_description"), "sequence": entity.get("entity_poly", {}).get("pdbx_seq_one_letter_code_can")})
    if not hits:
        raise ValueError(f"No exact UniProt reference for {entry}: {accession}")
    return hits

def analyze(root, retrieve=False):
    results = {}
    for pdb, accession in TARGETS.items():
        entry = json.loads((root / (pdb + ".json")).read_bytes())
        if entry["rcsb_id"].upper() != pdb:
            raise ValueError("Entry mismatch")
        entities = []
        provenance = []
        for entity_id in entry["rcsb_entry_container_identifiers"]["polymer_entity_ids"]:
            url = f"https://data.rcsb.org/rest/v1/core/polymer_entity/{pdb}/{entity_id}"
            path = root / f"{pdb}_entity_{entity_id}.json"
            raw = fetch(url) if retrieve else path.read_bytes()
            entity = json.loads(raw)
            ids = entity["rcsb_polymer_entity_container_identifiers"]
            if ids["entry_id"].upper() != pdb or str(ids["entity_id"]) != str(entity_id):
                raise ValueError("Entity identifier mismatch")
            if retrieve:
                path.write_bytes(raw)
            entities.append(entity)
            provenance.append({"url":url,"file":path.name,"sha256":hashlib.sha256(raw).hexdigest()})
        results[pdb] = {"target_accession":accession,"candidate_entities":candidates(pdb,entities,accession),"entity_sources":provenance}
    return {"protocol":"BIO-002-chain-candidates-v1","entries":results,"limitations":"Exact UniProt reference matching selects candidate polymer entities, not individual receptor residues. Fusion segments, mutations, missing coordinates and residue mappings must be resolved separately. Multiple candidates are retained."}

if __name__ == "__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("cache", type=Path)
    p.add_argument("--fetch", action="store_true")
    args=p.parse_args()
    print(json.dumps(analyze(args.cache,args.fetch),indent=2))
