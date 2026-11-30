#!/usr/bin/env python3
"""Check local ECS exports; optionally retrieve official PubMed metadata.
Metadata resolution does not validate scientific claims.
Usage: python research-notes/validate_dataset.py [--online]
"""
import argparse
import csv
import json
import re
import sys
import urllib.request
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--online", action="store_true")
    args = parser.parse_args()
    data = json.loads((ROOT / "dataset.json").read_text(encoding="utf-8"))
    hypotheses, literature = data["hypotheses"], data["literature"]
    ids = [h["id"] for h in hypotheses]
    pmids = [r["pmid"] for r in literature]
    errors = []
    if len(set(ids)) != len(ids): errors.append("Duplicate hypothesis IDs")
    if len(set(pmids)) != len(pmids): errors.append("Duplicate PMIDs")
    for h in hypotheses:
        if not re.fullmatch(r"MOL-ECS-(?:[A-Z]+-)?[0-9]{3}", h["id"]):
            errors.append("Invalid hypothesis ID: " + h["id"])
        if not all(h.get(k) for k in ("en", "de", "endpoints", "status")):
            errors.append("Missing hypothesis field: " + h["id"])
        if h["status"] != "unvalidated":
            errors.append("Unexpected validation status: " + h["id"])
        for n in h["audit_ids"]:
            if not (ROOT / f"ecs-evidence-audit-{n:03}.md").is_file():
                errors.append("Missing audit: " + str(n))
    for r in literature:
        p = r["pmid"]
        if not re.fullmatch(r"[1-9][0-9]*", p) or r["url"] != f"https://pubmed.ncbi.nlm.nih.gov/{p}/":
            errors.append("Invalid PubMed reference: " + p)
        if not r.get("verification_status") or not r.get("audit_notes"):
            errors.append("Missing provenance: " + p)
    for filename, key, expected in (("hypotheses.csv", "id", ids), ("literature.csv", "pmid", pmids)):
        with (ROOT / filename).open(encoding="utf-8", newline="") as f:
            actual = [r[key] for r in csv.DictReader(f)]
        if actual != expected: errors.append("CSV/JSON ID mismatch: " + filename)
    report = {"hypotheses": len(ids), "literature": len(pmids), "errors": errors,
              "metadata_check": "not requested", "claim_validation": "not performed"}
    if args.online and not errors:
        query = urllib.parse.urlencode({"db":"pubmed", "id":",".join(pmids), "retmode":"json", "tool":"molitor_ecs_register"})
        try:
            with urllib.request.urlopen("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?" + query, timeout=30) as response:
                result = json.load(response)["result"]
            report["metadata"] = []
            for p in pmids:
                item = result.get(p, {})
                if not item.get("title") or item.get("error"):
                    errors.append("Unresolved PMID: " + p)
                    continue
                report["metadata"].append({"pmid":p,"title":item["title"],"journal":item.get("fulljournalname"),"date":item.get("pubdate"),"publication_types":item.get("pubtype"),"doi":next((a["value"] for a in item.get("articleids",[]) if a.get("idtype")=="doi"),None)})
            report["metadata_check"] = "completed; manual comparison to recorded claims required"
        except (OSError, ValueError, KeyError) as e:
            errors.append("PubMed request failed: " + str(e))
            report["metadata_check"] = "failed"
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 1 if errors else 0

if __name__ == "__main__":
    sys.exit(main())
