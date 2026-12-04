"""Validate MOL-ECS-004 screening documentation; not scientific eligibility."""
import csv
import html
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FIELDS = ("id", "name", "status", "source", "reason_en", "reason_de", "primary_eligible")
LABELS = {
    "priority_pending_access": ("Priority, access pending", "Priorität, Zugang offen"),
    "feasibility_only": ("Feasibility only", "Nur Machbarkeit"),
    "unverified": ("Unverified", "Unbestätigt"),
    "not_primary_eligible": ("Not currently eligible", "Derzeit nicht geeignet"),
}


def validate(root):
    errors = []
    records = json.loads((root / "mol-ecs-004-candidate-register.json").read_text(encoding="utf-8"))["candidates"]
    with (root / "mol-ecs-004-candidate-register.csv").open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        csv_rows = list(reader)
        if tuple(reader.fieldnames or ()) != FIELDS:
            errors.append("CSV schema mismatch")
    if not records:
        errors.append("Empty candidate register")
    ids = set()
    for row in records:
        if set(row) != set(FIELDS):
            errors.append("Candidate schema mismatch")
            continue
        ident = row["id"]
        if not isinstance(ident, str) or not re.fullmatch(r"[A-Z0-9]+(?:-[A-Z0-9]+)*", ident):
            errors.append("Invalid candidate ID")
        if ident in ids:
            errors.append("Duplicate candidate ID: " + ident)
        ids.add(ident)
        if row["status"] not in LABELS or row["primary_eligible"] is not False:
            errors.append("Unsupported eligibility claim: " + ident)
        if not all(isinstance(row[k], str) and row[k].strip() for k in FIELDS[:-1]):
            errors.append("Missing candidate documentation: " + ident)
        if not row["source"].startswith(("https://doi.org/", "https://pubmed.ncbi.nlm.nih.gov/")):
            errors.append("Invalid documented source link: " + ident)
    expected_csv = [{k: str(v).lower() if isinstance(v, bool) else str(v) for k, v in row.items()} for row in records]
    if csv_rows != expected_csv:
        errors.append("JSON/CSV candidate content mismatch")
    page = (root / "mol-ecs-004.html").read_text(encoding="utf-8")
    for language, heading, label_index in (("en", "Dataset decision register", 0), ("de", "Datensatz-Entscheidungsregister", 1)):
        match = re.search(r"<h3>" + re.escape(heading) + r"</h3>(.*?)</details>", page, re.S)
        if not match:
            errors.append("Missing website register: " + language)
            continue
        actual = re.findall(r'<tr><th scope="row"><a href="([^"]+)">([^<]+)</a></th><td>([^<]+)</td><td>([^<]+)</td></tr>', match.group(1))
        actual = [tuple(html.unescape(value) for value in row) for row in actual]
        expected = [(r["source"], r["name"], LABELS.get(r["status"], ("?", "?"))[label_index], r["reason_" + language]) for r in records]
        if actual != expected:
            errors.append("Website/JSON candidate content mismatch: " + language)
        summary = f"Show all {len(records)} candidates" if language == "en" else f"Alle {len(records)} Kandidaten anzeigen"
        if f"<summary>{summary}</summary>" not in match.group(1):
            errors.append("Website candidate count missing: " + language)
    for name in ("mol-ecs-004-candidate-register.json", "mol-ecs-004-candidate-register.csv"):
        if page.count(f'href="{name}"') != 2:
            errors.append("Missing bilingual download links: " + name)
    return {"candidates": len(records), "status_counts": dict(Counter(r["status"] for r in records)),
            "errors": errors, "scientific_validation": "not performed"}


def main():
    try:
        result = validate(ROOT)
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        result = {"errors": ["Candidate register validation failed: " + str(exc)]}
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 1 if result["errors"] else 0


if __name__ == "__main__":
    sys.exit(main())
