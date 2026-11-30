#!/usr/bin/env python3
"""Audit editorial metadata, not scientific validity. Run from repository root."""
from html.parser import HTMLParser
from pathlib import Path
from collections import Counter
import json

class Atlas(HTMLParser):
    def __init__(self):
        super().__init__()
        self.records = []
        self.current = None
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "article":
            self.current = {"id": a.get("id"), "model": a.get("data-model"), "review": a.get("data-review"), "audit_note": False}
        elif self.current is not None and "external-source-audit" in a.get("class", "").split():
            self.current["audit_note"] = True
    def handle_endtag(self, tag):
        if tag == "article" and self.current is not None:
            self.records.append(self.current)
            self.current = None

def read(path):
    parser = Atlas()
    parser.feed(path.read_text(encoding="utf-8"))
    return parser.records

def summarize(records):
    ids = [r["id"] for r in records]
    return {"records": len(ids), "unique_ids": len(set(ids)), "models": dict(Counter(r["model"] for r in records)), "review_labels": dict(Counter(r["review"] for r in records)), "audit_notes": sum(r["audit_note"] for r in records)}

def main():
    root = Path(__file__).resolve().parent
    de, en = [read(root / name) for name in ("index.html", "en.html")]
    mapping = {"Präklinisch":"Preclinical", "Tiermodell":"Animal model", "Zellmodell":"Cell model", "Humanstudie":"Human study"}
    normalized = [dict(r, model=mapping.get(r["model"], r["model"])) for r in de]
    consistent = normalized == en
    valid = all(r["id"] and r["id"].startswith("pmid-") and r["id"][5:].isdigit() and r["model"] and r["review"] for r in de+en)
    unique = all(len({r["id"] for r in rows}) == len(rows) for rows in (de,en))
    print(json.dumps({"de":summarize(de),"en":summarize(en),"metadata_parity":consistent,"valid_fields":valid,"unique_ids":unique,"scope":"Editorial inventory only; no external verification or clinical inference."}, ensure_ascii=False, indent=2))
    return 0 if consistent and valid and unique and de else 1

if __name__ == "__main__":
    raise SystemExit(main())
