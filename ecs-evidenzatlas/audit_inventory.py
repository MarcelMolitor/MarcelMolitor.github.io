#!/usr/bin/env python3
"""Audit editorial metadata, not scientific validity. Run from repository root."""
from html.parser import HTMLParser
from pathlib import Path
from collections import Counter
import json
import re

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


def source_identifiers(html):
    """Check internal citation strings and links, not remote source validity."""
    rows = []
    for match in re.finditer(r'<article\b([^>]*)>(.*?)</article>', html, re.S | re.I):
        attrs, body = match.groups()
        anchor = re.search(r'\bid="pmid-(\d+)"', attrs)
        pmid = re.search(r'\bPMID\s*:?\s*(\d+)', body, re.I)
        doi = re.search(r'\bDOI\s*:?\s*(10\.\d{4,9}/[^\s·<>]+)', body, re.I)
        links = re.findall(r'https://pubmed\.ncbi\.nlm\.nih\.gov/(\d+)/', body)
        rows.append({
            "anchor": anchor.group(1) if anchor else None,
            "pmid": pmid.group(1) if pmid else None,
            "doi": doi.group(1).rstrip(".,;").lower() if doi else None,
            "own_pubmed_link": bool(anchor and anchor.group(1) in links),
        })
    return rows

def source_integrity(de, en):
    def valid(rows):
        dois = [r["doi"] for r in rows]
        return bool(rows) and all(
            r["anchor"] and r["anchor"] == r["pmid"] and r["doi"]
            and r["own_pubmed_link"] for r in rows
        ) and len(set(dois)) == len(dois)
    return valid(de) and valid(en) and de == en

def main():
    root = Path(__file__).resolve().parent
    de, en = [read(root / name) for name in ("index.html", "en.html")]
    mapping = {"Präklinisch":"Preclinical", "Tiermodell":"Animal model", "Zellmodell":"Cell model", "Humanstudie":"Human study"}
    normalized = [dict(r, model=mapping.get(r["model"], r["model"])) for r in de]
    consistent = normalized == en
    valid = all(r["id"] and r["id"].startswith("pmid-") and r["id"][5:].isdigit() and r["model"] and r["review"] for r in de+en)
    unique = all(len({r["id"] for r in rows}) == len(rows) for rows in (de,en))
    sources_de, sources_en = [source_identifiers((root / name).read_text(encoding="utf-8")) for name in ("index.html", "en.html")]
    sources_ok = source_integrity(sources_de, sources_en) and len(sources_de) == len(de) and len(sources_en) == len(en)
    print(json.dumps({"de":summarize(de),"en":summarize(en),"metadata_parity":consistent,"internal_citation_integrity":sources_ok,"valid_fields":valid,"unique_ids":unique,"scope":"Editorial inventory only; no external verification or clinical inference."}, ensure_ascii=False, indent=2))
    return 0 if consistent and valid and unique and sources_ok and de else 1

if __name__ == "__main__":
    raise SystemExit(main())
