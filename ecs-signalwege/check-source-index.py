#!/usr/bin/env python3
"""Check bilingual ECS atlas source mappings, without network access."""
import csv
import json
import re
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCE = re.compile(r"https://(?:pubmed\.ncbi\.nlm\.nih\.gov/(\d+)/|pmc\.ncbi\.nlm\.nih\.gov/articles/(PMC\d+)/|www\.rcsb\.org/structure/([A-Z0-9]+))$")
FIELDS = ["model_id", "model_de", "model_en", "category_de", "category_en",
          "source_type", "source_id", "source_url", "model_url_de", "model_url_en"]

class Atlas(HTMLParser):
    def __init__(self, path):
        super().__init__(convert_charrefs=True)
        self.models = {}
        self.current = None
        self.in_title = False
        self.feed(path.read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "article" and re.fullmatch(r"p\d+", a.get("id", "")):
            self.current = a["id"]
            if self.current in self.models:
                raise ValueError(f"Duplicate model: {self.current}")
            self.models[self.current] = {"category": a.get("data-cat", ""), "title": "", "sources": set()}
        if self.current is None:
            return
        if tag == "h2":
            self.in_title = True
        if tag == "a":
            url = a.get("href", "")
            if SOURCE.fullmatch(url):
                self.models[self.current]["sources"].add(url)

    def handle_data(self, data):
        if self.current is not None and self.in_title:
            self.models[self.current]["title"] += data

    def handle_endtag(self, tag):
        if tag == "h2":
            self.in_title = False
        if tag == "article":
            self.current = None

def require(condition, message):
    if not condition:
        raise ValueError(message)

def source_key(url):
    match = SOURCE.fullmatch(url)
    for kind, value in zip(("PMID", "PMC", "PDB"), match.groups()):
        if value:
            return kind, value
    raise ValueError(url)

def main():
    de, en = (Atlas(ROOT / filename).models for filename in ("index.html", "en.html"))
    require(de.keys() == en.keys(), "Different model IDs between languages")
    expected = {}
    for model, d in de.items():
        e = en[model]
        require(d["sources"] == e["sources"], f"Source mismatch: {model}")
        require(d["sources"], f"No source identifiers: {model}")
        for url in d["sources"]:
            kind, identifier = source_key(url)
            expected[(model, url)] = [model, d["title"].strip(), e["title"].strip(), d["category"],
                e["category"], kind, identifier, url, f"https://marcelmolitor.github.io/ecs-signalwege/#{model}",
                f"https://marcelmolitor.github.io/ecs-signalwege/en.html#{model}"]
    with (ROOT / "source-index.csv").open(encoding="utf-8", newline="") as f:
        reader = csv.reader(f)
        require(next(reader) == FIELDS, "Unexpected CSV fields")
        actual = list(reader)
    require(all(len(row) == len(FIELDS) for row in actual), "Malformed CSV row")
    require(len(actual) == len({(r[0], r[7]) for r in actual}), "Duplicate CSV associations")
    require({(r[0], r[7]): r for r in actual} == expected, "CSV differs from atlas data")
    meta = json.loads((ROOT / "source-index-metadata.json").read_text(encoding="utf-8"))
    identifiers = {(row[5], row[6]) for row in actual}
    counts = {"models": len(de), "model_source_associations": len(actual),
              "unique_source_identifiers": len(identifiers), "source_types": dict(Counter(k for k, _ in identifiers))}
    require(meta["counts"] == counts, "Metadata counts differ")
    require([x["name"] for x in meta["fields"]] == FIELDS, "Metadata fields differ")
    print(f"PASS: {len(de)} bilingual models, {len(actual)} associations, {len(identifiers)} source identifiers.")
    print("Structural consistency only; no scientific evidence validation.")

if __name__ == "__main__":
    main()
