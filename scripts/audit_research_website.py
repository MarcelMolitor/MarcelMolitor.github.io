"""Static quality audit for the public ECS research portal."""
from html.parser import HTMLParser
from pathlib import Path
from collections import Counter
from functools import lru_cache
from urllib.parse import urljoin, urlsplit, unquote
import json
import re
import sys
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
PAGES = ["index.html", "de.html", "archiv/index.html", "archiv/de.html",
         "research-notes/ecs-aging-clock.html",
         "research-notes/index.html", "research-notes/publications.html",
         "research-notes/publications-de.html", "research-notes/microglia-research.html",
         "research-notes/microglia-research-de.html", "research-notes/rs324420.html",
         "research-notes/cb2-endosomal-tlr-lysosome-axis.html",
         "research-notes/gpr55-transcript-report.html", "research-notes/gpr55-publication.html",
         "research-notes/gpr55-publication-de.html", "research-notes/tools.html",
         "research-notes/research-standards.html", "ueber-mich/index.html", "ueber-mich/en.html"]
PAGES += [str(p.relative_to(ROOT)) for p in sorted((ROOT / "research-fields").glob("*.html"))]
for directory in ("ecs-rezeptorenkarte", "ecs-lipidnetz", "ecs-signalwege", "ecs-bioinformatik", "ecs-lesereihe", "ecs-forschungslabor"):
    PAGES += [f"{directory}/{name}" for name in ("index.html", "en.html")]

PAGES += ["ecs-bioinformatik/expression.html", "ecs-bioinformatik/variants.html"]

class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids = Counter()
        self.anchors = []
        self.lang = None
        self.title = False
        self.viewport = False
        self.canonicals = []
        self.stylesheets = []
        self.scripts = []
        self.redirect = False
        self.links = []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get("id"):
            self.ids[a["id"]] += 1
        if tag == "a" and a.get("href"):
            self.links.append(a["href"])
        if tag == "a" and (a.get("href") or "").startswith("#") and len(a["href"]) > 1:
            self.anchors.append(a["href"][1:])
        if tag == "html":
            self.lang = a.get("lang")
        if tag == "title":
            self.title = True
        if tag == "meta" and (a.get("http-equiv") or "").lower() == "refresh":
            self.redirect = True
        if tag == "script" and a.get("src"):
            self.scripts.append(a["src"])
        if tag == "meta" and a.get("name") == "viewport":
            self.viewport = True
        if tag == "link" and a.get("rel") == "stylesheet" and a.get("href"):
            self.stylesheets.append(a["href"])
        if tag == "link" and a.get("rel") == "canonical":
            self.canonicals.append(a.get("href"))

# Separate GitHub Pages repositories are not present in this checkout.
EXTERNAL_PROJECTS = {"ecs-food-atlas", "ecs-wissensatlas", "ecs-tonus-check",
                     "ecs-evidenzatlas", "sprachwerk-uebersetzer"}

@lru_cache(maxsize=None)
def parse_page(file):
    page = Page()
    page.feed(file.read_text(encoding="utf-8"))
    page.close()
    return page

@lru_cache(maxsize=None)
def dynamic_register_ids(target):
    """Recognize only IDs declared in the register's JSON-backed card data."""
    if target != ROOT / "research-notes/index.html":
        return frozenset()
    source = target.read_text(encoding="utf-8")
    marker = "const rows="
    if marker not in source or "a.id=r[0]" not in source:
        return frozenset()
    try:
        rows, _ = json.JSONDecoder().raw_decode(source.split(marker, 1)[1].lstrip())
        return frozenset(row[0] for row in rows
                         if isinstance(row, list) and row and isinstance(row[0], str))
    except (ValueError, TypeError):
        return frozenset()

def cross_page_warnings(name, page):
    warnings = set()
    for href in page.links:
        if href.startswith("#"):
            continue
        try:
            url = urlsplit(urljoin("https://marcelmolitor.github.io/" + name, href))
        except ValueError:
            warnings.add("Malformed link: " + href)
            continue
        if url.scheme not in ("http", "https") or url.netloc != "marcelmolitor.github.io":
            continue
        path = unquote(url.path).lstrip("/")
        if path.split("/", 1)[0] in EXTERNAL_PROJECTS:
            continue
        target = ROOT / path
        if url.path.endswith("/") or target.is_dir():
            target = target / "index.html"
        if not target.is_file():
            warnings.add("Local link target absent from checkout: " + href)
        elif url.fragment and target.suffix.lower() == ".html":
            fragment = unquote(url.fragment)
            if fragment not in parse_page(target).ids and fragment not in dynamic_register_ids(target):
                warnings.add("Cross-page static fragment not found (may be dynamic): " + href)
    return sorted(warnings)

def audit_corporate_coverage():
    """Require the shared corporate shell on every HTML document with a visible page."""
    errors = []
    connected = []
    excluded = []
    for file in sorted(ROOT.rglob("*.html")):
        name = file.relative_to(ROOT).as_posix()
        if name.startswith("ecs-wissensatlas/") or re.fullmatch(r"google[0-9a-f]+\.html", name):
            excluded.append(name)
            continue
        page = parse_page(file)
        if page.redirect:
            excluded.append(name)
            continue
        if not page.title:
            excluded.append(name)
            continue
        css = any(urlsplit(x).path.endswith("/molitor-corporate-design-v2.css") for x in page.stylesheets)
        header = any(urlsplit(x).path.endswith("/molitor-global-header-v3.js") for x in page.scripts)
        if not css:
            errors.append("Missing corporate stylesheet: " + name)
        if not header:
            errors.append("Missing shared header: " + name)
        if css and header:
            connected.append(name)
    return {"page": "Corporate design coverage", "errors": errors, "warnings": [],
            "connected": connected, "excluded": excluded,
            "connected_count": len(connected), "excluded_count": len(excluded)}


def audit():
    rows = [audit_corporate_coverage()]
    for name in PAGES:
        file = ROOT / name
        if not file.is_file():
            rows.append({"page": name, "errors": ["File missing"], "warnings": []})
            continue
        page = parse_page(file)
        errors = []
        warnings = []
        for duplicate in sorted(k for k, v in page.ids.items() if v > 1):
            errors.append(f"Duplicate ID: {duplicate}")
        for anchor in sorted(set(page.anchors) - set(page.ids)):
            warnings.append(f"Static fragment not found (may be generated dynamically): {anchor}")
        if not page.lang:
            errors.append("Missing HTML language")
        if not page.title:
            errors.append("Missing title element")
        if not page.viewport:
            warnings.append("Missing mobile viewport")
        if len(page.canonicals) != 1:
            warnings.append(f"Expected one canonical link, found {len(page.canonicals)}")
        for href in page.stylesheets:
            if href.startswith("/") and not href.startswith("//"):
                target = ROOT / href.split("?", 1)[0].split("#", 1)[0].lstrip("/")
                if not target.is_file():
                    errors.append(f"Missing local stylesheet: {href}")
        warnings.extend(cross_page_warnings(name, page))
        rows.append({"page": name, "errors": errors, "warnings": warnings})
    # Both submitted sitemaps must be parseable, unique and include the public project.
    for sitemap in ("sitemap.xml", "sitemap-research.xml"):
        try:
            tree = ET.parse(ROOT / sitemap)
            ns = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
            urls = [e.text for e in tree.findall(".//" + ns + "loc")]
            errors = ["Duplicate sitemap URL: " + str(k) for k,v in Counter(urls).items() if v > 1]
            if not urls:
                errors.append("No sitemap URLs")
            required = "https://marcelmolitor.github.io/research-notes/ecs-aging-clock.html"
            if required not in urls:
                errors.append("Missing public ECS Aging Clock canonical URL")
            rows.append({"page": sitemap, "errors": errors, "warnings": []})
        except (OSError, ET.ParseError) as exc:
            rows.append({"page": sitemap, "errors": [str(exc)], "warnings": []})
    return rows

if __name__ == "__main__":
    rows = audit()
    result = {"checks": rows, "errors": sum(len(r["errors"]) for r in rows),
              "warnings": sum(len(r["warnings"]) for r in rows)}
    Path("website-quality-report.json").write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Checked {len(rows)} resources: {result['errors']} errors, {result['warnings']} warnings")
    for row in rows:
        for level in ("errors", "warnings"):
            for msg in row[level]:
                print(f"{level.upper()} {row['page']}: {msg}")
    sys.exit(1 if result["errors"] else 0)
