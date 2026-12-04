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

def validate_register(hypotheses, errors):
    """Check the public HTML register against the exported data and report files."""
    try:
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        def extract(name, next_token):
            match = re.search(r"const " + name + r"=(.*?);" + next_token, html, re.S)
            if not match:
                raise ValueError("Missing register constant: " + name)
            return json.loads(match.group(1))
        rows = extract("rows", "const reviews=")
        reviews = extract("reviews", "const links=")
        links = extract("links", "let de=")
        expected = [[h[k] for k in ("id", "en", "de", "endpoints")] for h in hypotheses]
        if [r[:4] for r in rows] != expected:
            errors.append("HTML/JSON hypothesis content mismatch")
        if any(len(r) != 5 or not isinstance(r[4], str) or not r[4].strip() for r in rows):
            errors.append("Missing German endpoint translation")
        known = {h["id"] for h in hypotheses}
        if (set(reviews) | set(links)) - known:
            errors.append("Unknown hypothesis ID in register links")
        files = set()
        for h in hypotheses:
            if links.get(h["id"], []) != h["audit_ids"]:
                errors.append("HTML/JSON audit mismatch: " + h["id"])
            files.update(f"ecs-evidence-audit-{n:03}.md" for n in h["audit_ids"])
        for hid, names in reviews.items():
            if len(names) != len(set(names)):
                errors.append("Duplicate report link: " + hid)
            for name in names:
                if not re.fullmatch(re.escape(hid) + r"-[A-Z0-9-]+\.md", name):
                    errors.append("Invalid report filename: " + name)
                    continue
                files.add(name)
        for name in sorted(files):
            if not (ROOT / name).is_file():
                errors.append("Missing linked report: " + name)
        with (ROOT / "hypotheses.csv").open(encoding="utf-8", newline="") as f:
            csv_rows = list(csv.DictReader(f))
        expected_csv = [
            {**{k: h[k] for k in ("id", "en", "de", "endpoints", "status")},
             "audit_ids": ";".join(map(str, h["audit_ids"]))}
            for h in hypotheses
        ]
        if csv_rows != expected_csv:
            errors.append("CSV/JSON hypothesis content mismatch")
        return {"hypotheses": len(rows), "unique_report_files": len(files)}
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        errors.append("Register validation failed: " + str(exc))
        return None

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
    register = validate_register(hypotheses, errors)
    report = {"hypotheses": len(ids), "literature": len(pmids), "errors": errors,
              "public_register": register,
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
