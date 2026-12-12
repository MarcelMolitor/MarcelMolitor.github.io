"""Validate repository links and file formats; not biological conclusions."""
import ast
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INDEX = ROOT / "research-notes/microglia-research-index.json"
errors = []
checked = set()

def require(condition, message):
    if not condition:
        errors.append(message)

def check_file(link, suffix):
    if not isinstance(link, str) or not re.fullmatch(
        r"/ecs-hypothesen/[A-Za-z0-9_.-]+" + re.escape(suffix), link
    ):
        errors.append(f"Invalid {suffix} link: {link!r}")
        return
    path = ROOT / link.lstrip("/")
    if not path.is_file():
        errors.append(f"Missing file: {link}")
        return
    if link in checked:
        return
    try:
        content = path.read_text(encoding="utf-8")
        if not content.strip():
            raise ValueError("empty file")
        if suffix == ".json":
            json.loads(content)
        elif suffix == ".py":
            ast.parse(content, filename=link)
        checked.add(link)
    except (OSError, ValueError, SyntaxError) as exc:
        errors.append(f"{link}: {exc}")

class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.hrefs = set()
    def handle_starttag(self, tag, attrs):
        if tag == "a":
            self.hrefs.add(dict(attrs).get("href"))

def main():
    index = json.loads(INDEX.read_text(encoding="utf-8"))
    datasets = index["datasets"]
    ids = [d["accession"] for d in datasets]
    require(bool(ids) and len(set(ids)) == len(ids), "Empty or duplicate GEO accessions")
    for d in datasets:
        accession = d["accession"]
        require(bool(re.fullmatch(r"GSE[0-9]+", accession)), f"Invalid accession: {accession}")
        require(d["source"] == f"https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc={accession}", f"Incorrect GEO link: {accession}")
        related = d.get("related_accession")
        require(related is None or related in ids and related != accession, f"Invalid related accession: {accession}")
    for item in datasets + index["additional_analyses"]:
        check_file(item["report"], ".md")
        for field, suffix in [("results", ".json"), ("code", ".py")]:
            require(isinstance(item[field], list) and bool(item[field]), f"Missing {field}: {item['report']}")
            for link in item[field]:
                check_file(link, suffix)
    refs = []
    for item in datasets + index["additional_analyses"]:
        refs.append(item["report"])
        refs.extend(item["results"])
        refs.extend(item["code"])
    refs.append(index["reproducibility"]["report"])
    inventory = index.get("inventory", {})
    require(len(refs) == 108 and len(set(refs)) == 108, "Expected 108 unique file references")
    require(inventory.get("geo_accessions") == len(datasets), "Inventory GEO count mismatch")
    require(inventory.get("additional_analyses") == len(index["additional_analyses"]), "Inventory analysis count mismatch")
    require(inventory.get("file_references") == len(refs), "Inventory file-reference count mismatch")
    require(inventory.get("file_reference_breakdown") == {"reports": 34, "result_files": 37, "python_scripts": 37}, "Inventory file-type breakdown mismatch")
    repro = index["reproducibility"]
    check_file(repro["report"], ".md")
    counts = [repro[k] for k in ("matched", "scripts_rerun", "scripts_total")]
    require(all(type(x) is int and x >= 0 for x in counts) and counts == sorted(counts), "Inconsistent reproducibility counts")
    for name in ("microglia-research.html", "microglia-research-de.html"):
        parser = Links()
        parser.feed((INDEX.parent / name).read_text(encoding="utf-8"))
        require("./microglia-research-index.json" in parser.hrefs, f"Missing index download: {name}")
    print(json.dumps({"datasets": len(ids), "unique_files_checked": len(checked), "localized_pages_checked": 2, "errors": errors, "status": "fail" if errors else "pass"}, indent=2))
    return bool(errors)

if __name__ == "__main__":
    sys.exit(main())
