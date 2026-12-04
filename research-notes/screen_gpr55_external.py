#!/usr/bin/env python3
"""Discover experimental PDB entries mapped to human GPR55; no state inference."""
import json
from urllib.request import Request, urlopen

DEVELOPMENT = set("9TC7 9TC8 9IYA 9TC9 9GE2 9GE3 8ZX4 8ZX5 9IY8".split())
query = {
    "query": {"type": "terminal", "service": "text", "parameters": {
        "attribute": "rcsb_polymer_entity_container_identifiers.reference_sequence_identifiers.database_accession",
        "operator": "exact_match", "value": "Q9Y2T6"}},
    "return_type": "entry",
    "request_options": {"return_all_hits": True, "results_content_type": ["experimental"]}
}
request = Request("https://search.rcsb.org/rcsbsearch/v2/query",
                  data=json.dumps(query).encode(),
                  headers={"Content-Type": "application/json"})
with urlopen(request, timeout=60) as response:
    if response.status != 200:
        raise RuntimeError(f"Unexpected response: {response.status}")
    result = json.load(response)
ids = {r["identifier"] for r in result["result_set"]}
if len(ids) != result["total_count"]:
    raise RuntimeError("Incomplete search result")
print(json.dumps({"accession": "Q9Y2T6",
                  "experimental_entries": sorted(ids),
                  "development_entries_found": sorted(ids & DEVELOPMENT),
                  "development_entries_missing": sorted(DEVELOPMENT - ids),
                  "candidate_entries_not_in_development": sorted(ids - DEVELOPMENT),
                  "warning": "Candidates require manual sequence, state, provenance and residue mapping review."}, indent=2))
