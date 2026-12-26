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

def valid_report_filename(hid, name):
    """Match a hypothesis-specific ASCII basename, never a path."""
    return isinstance(name, str) and re.fullmatch(
        re.escape(hid) + r"-[a-z0-9]+(?:-[a-z0-9]+)*\.md",
        name, flags=re.IGNORECASE | re.ASCII
    ) is not None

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
                if not valid_report_filename(hid, name):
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

def validate_literature_coverage(literature, errors):
    """Verify documentation coverage, never scientific validity."""
    try:
        coverage = json.loads((ROOT / "literature-review-coverage-2026-12-04.json").read_text(encoding="utf-8"))
        metadata = json.loads((ROOT / "literature-metadata-audit-2026-12-04.json").read_text(encoding="utf-8"))
        records = coverage["records"]
        known = {r["pmid"] for r in literature}
        ids = [r["pmid"] for r in records]
        meta = {r["pmid"]: r["doi"] for r in metadata["records"]}
        if set(ids) != known or len(ids) != len(known):
            errors.append("Literature coverage/JSON PMID mismatch")
        if set(meta) != known:
            errors.append("Metadata audit/JSON PMID mismatch")
        candidate_ids = [r["pmid"] for r in coverage["candidates"]]
        if set(candidate_ids) & known or len(candidate_ids) != len(set(candidate_ids)):
            errors.append("Candidate duplicates registry PMID")
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        for record in records + coverage["candidates"]:
            pmid = record["pmid"]
            if pmid in known:
                if record["doi"] != meta.get(pmid):
                    errors.append("Coverage/metadata DOI mismatch: " + pmid)
                if record["full_text_appraisal"] != "pending" or record["independent_validation"] != "pending":
                    errors.append("Unexpected scientific review status: " + pmid)
            elif record["status"] != "candidate_only":
                errors.append("Unexpected candidate status: " + pmid)
            reports = record["abstract_reports"]
            if not reports or len(reports) != len(set(reports)):
                errors.append("Missing or duplicate abstract report: " + pmid)
            for filename in reports:
                if not re.fullmatch(r"ecs-abstract-comparison-[0-9]{3}-[a-z]\.md", filename):
                    errors.append("Invalid abstract report path: " + filename)
                    continue
                report = ROOT / filename
                if not report.is_file():
                    errors.append("Missing abstract report: " + filename)
                elif f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/" not in report.read_text(encoding="utf-8"):
                    errors.append("PMID absent from abstract report: " + pmid)
                if f'href="{filename}"' not in html:
                    errors.append("Abstract report not linked on website: " + filename)
        return {"registry_records": len(records), "candidate_records": len(candidate_ids),
                "abstract_report_associations": sum(len(r["abstract_reports"]) for r in records),
                "scientific_validation": "not performed"}
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        errors.append("Literature coverage validation failed: " + str(exc))
        return None

def validate_management(data, errors):
    """Check editorial routing metadata separately from scientific validation."""
    try:
        management = data["hypothesis_management"]
        records = management["records"]
        ids = [h["id"] for h in data["hypotheses"]]
        if set(records) != set(ids):
            errors.append("Hypothesis management ID mismatch")
        if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", management["reviewed_on"]):
            errors.append("Missing management review date")
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        match = re.search(r"const hypothesisManagement=(.*?);const rows=", html, re.S)
        if not match or json.loads(match.group(1)) != management:
            errors.append("HTML/JSON management mismatch")
        counts = {"active": 0, "paused": 0, "archived": 0}
        expected_csv = []
        for hid in ids:
            r = records[hid]
            queue, evidence = r["queue"], r["evidence"]
            if queue not in counts or evidence not in {"open", "partial", "external_context"}:
                errors.append("Invalid management status: " + hid)
                continue
            counts[queue] += 1
            if (queue == "archived") != (evidence == "external_context"):
                errors.append("Inconsistent archival evidence: " + hid)
            if not all(isinstance(r[k], str) and r[k].strip() for k in ("note_de", "note_en")):
                errors.append("Missing bilingual management note: " + hid)
            sources = r["sources"]
            if queue == "archived" and not sources:
                errors.append("Missing archival source: " + hid)
            if any(not re.fullmatch(r"https://(?:doi\.org/10\.[^\s]+|pubmed\.ncbi\.nlm\.nih\.gov/[0-9]+/)", u) for u in sources):
                errors.append("Invalid source URL: " + hid)
            expected_csv.append(dict(id=hid, queue=queue, evidence=evidence,
                note_de=r["note_de"], note_en=r["note_en"], sources=";".join(sources),
                reviewed_on=management["reviewed_on"]))
        with (ROOT / "hypothesis-management.csv").open(encoding="utf-8", newline="") as f:
            if list(csv.DictReader(f)) != expected_csv:
                errors.append("Management CSV/JSON mismatch")
        return counts
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        errors.append("Management validation failed: " + str(exc))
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
        if not re.fullmatch(r"MOL-(?:ECS(?:-[A-Z]+)?|GPR18|AGE)-[0-9]{3}", h["id"]):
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
    coverage = validate_literature_coverage(literature, errors)
    management = validate_management(data, errors)
    report = {"hypotheses": len(ids), "literature": len(pmids), "errors": errors,
              "public_register": register,
              "hypothesis_management": management,
              "literature_coverage": coverage,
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
