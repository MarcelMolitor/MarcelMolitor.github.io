"""Synchronize public discovery surfaces from the approval-gated registry.
No directory discovery, draft exposure, receipt mutation or report-content edits.
"""
import argparse
import html
import json
import re
from pathlib import Path
from urllib.parse import urlsplit
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from publication_release_gate import validate_releases, local_target, blob_sha

ROOT = Path(__file__).resolve().parents[1]
HOST = "https://marcelmolitor.github.io"
FIELD_OVERRIDES = {"MOL-ECS-001": "ECS-02", "MOL-AGE-001": "ECS-05", "MOL-PUB-002-V23C": "ECS-01"}
PROJECT_OVERRIDES = {"MOL-ECS-001": "MOL-ECS-001", "MOL-AGE-001": "MOL-AGE-001"}
PARENT_PUBLICATION = {"MOL-PUB-002-V23C": "MOL-PUB-002"}
FIELDS = {"cross", *(f"ECS-{n:02d}" for n in range(1,7))}


def esc(s):
    return html.escape(str(s), quote=True)


def one_replace(s, pattern, replacement):
    s, count = re.subn(pattern, lambda _: replacement, s, flags=re.S)
    if count != 1:
        raise ValueError(f"Expected exactly one managed region: {pattern[:100]} ({count})")
    return s


def read(root, name):
    return (root/name).read_text(encoding="utf-8")


def validate_index_relationships(rows, entries):
    """Check links in the public index without inferring scientific relationships."""
    known = {}
    publication_ids = {r["id"] for r in rows}
    for entry in entries:
        rid = entry.get("id")
        if not isinstance(rid, str) or not re.fullmatch(r"[A-Z0-9-]+", rid) or rid in known:
            raise ValueError("Invalid or duplicate data index ID: " + repr(rid))
        if entry.get("type") not in {"hypothesis", "publication", "data"}:
            raise ValueError("Invalid data index type: " + rid)
        if entry.get("field") not in FIELDS:
            raise ValueError("Invalid data index research field: " + rid)
        known[rid] = entry
    linked_publications = set()
    for rid, entry in known.items():
        project = entry.get("project_id")
        if project is not None and (project not in known or known[project]["type"] != "hypothesis"):
            raise ValueError("Unresolved research project reference: " + rid)
        pub = entry.get("publication_id")
        if pub is not None and pub not in publication_ids:
            raise ValueError("Unresolved publication reference: " + rid)
        if entry["type"] == "publication":
            if pub is None or pub in linked_publications:
                raise ValueError("Missing or duplicate publication mapping: " + rid)
            linked_publications.add(pub)
    if linked_publications != publication_ids:
        raise ValueError("Data index publication mappings do not match registry")


class DataCatalogueCards(HTMLParser):
    def __init__(self):
        super().__init__()
        self.cards = []
        self.ids = set()

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if values.get("id"):
            self.ids.add(values["id"])
        if tag == "article" and "data-entry" in values.get("class", "").split():
            self.cards.append((values.get("id"), values.get("data-field"), values.get("data-type")))


def validate_data_page(s, entries):
    parser = DataCatalogueCards()
    parser.feed(s)
    parser.close()
    expected = {(x["id"], x["field"], x["type"]) for x in entries}
    if len(parser.cards) != len(entries) or set(parser.cards) != expected:
        raise ValueError("Data catalogue IDs, research fields or types do not match index")
    for x in entries:
        if x.get("result_anchor") and x["result_anchor"] not in parser.ids:
            raise ValueError("Missing data result anchor: " + x["id"])


def registry_entries(rows, source, root):
    entries = source["entries"]
    if len({x["id"] for x in entries}) != len(entries):
        raise ValueError("Duplicate research data ID")
    known = {x["id"]: x for x in entries}
    by_pub = {}
    for x in entries:
        if x["type"] == "publication":
            rid = x.get("publication_id", x["id"])
            if rid in by_pub:
                raise ValueError("Duplicate publication data row: " + rid)
            by_pub[rid] = x
    if set(by_pub) - {r["id"] for r in rows}:
        raise ValueError("Publication removed from registry: explicit archival review required")
    for r in rows:
        rid = r["id"]
        if not re.fullmatch(r"[A-Z0-9-]+", rid):
            raise ValueError("Invalid public record ID")
        # Legacy exceptions also need actual report target files.
        for key in ("report_url", "report_url_de"):
            if r.get(key):
                local_target(root, r[key])
        current = by_pub.get(rid, {})
        project = r.get("project_id") or current.get("project_id") or PROJECT_OVERRIDES.get(rid)
        field = r.get("research_field") or current.get("field") or FIELD_OVERRIDES.get(rid) or known.get(project, {}).get("field", "cross")
        if field not in FIELDS or (project and (project not in known or known[project]["type"] != "hypothesis")):
            raise ValueError("Invalid project/field mapping: " + rid)
        entry_id = current.get("id", rid if rid not in known else "PUB-"+rid)
        if not current and entry_id in known:
            raise ValueError("Publication entry ID collision: " + entry_id)
        entry = dict(current)
        entry.update(id=entry_id, field=field, type="publication", de=r["label_de"], en=r["label_en"], detail=r["title"], url="/research-notes/publications.html#"+rid, status="doi" if r.get("doi") and r["verification_status"]=="verified" else "exploratory", publication_id=rid)
        if project:
            entry["project_id"] = project
            entry["project_url"] = "/research-notes/?lang=en#"+project
        if current:
            entries[entries.index(current)] = entry
        else:
            entries.append(entry)
        by_pub[rid] = entry
        known[entry_id] = entry
    validate_index_relationships(rows, entries)
    # Nonpublication rows are intentionally preserved, including historical source provenance.
    source["publication_registry_blob"] = blob_sha(root/"research-notes/publications.json")
    return source, by_pub


def card(r, entry, lang, entries):
    de = lang == "de"
    report = r.get("report_url_de", r["report_url"]) if de else r["report_url"]
    catalog = "/research-notes/publications-de.html#" if de else "/research-notes/publications.html#"
    status = r.get("publication_status_"+lang, r["publication_status"])
    links = [(report, "Bericht" if de else "Report")]
    protocol = r.get("validation_protocol_url_de" if de else "validation_protocol_url")
    if protocol:
        links.append((protocol, "Prüfprotokolle" if de else "Validation protocols"))
    if entry.get("project_id"):
        links.append(("/research-notes/?lang="+lang+"#"+entry["project_id"], "Forschungsprojekt" if de else "Research project"))
    if r["id"] in PARENT_PUBLICATION:
        links.append((catalog+PARENT_PUBLICATION[r["id"]], "Ursprüngliche Publikation" if de else "Original publication"))
    for x in entries:
        if x["type"] != "data" or not (x.get("publication_id") == r["id"] or (entry.get("project_id") and x.get("project_id") == entry["project_id"])):
            continue
        if x.get("result_anchor"):
            # A project-linked analysis is not necessarily a publication's own data.
            label = ("Ergebnisdaten" if de else "Result data") if x.get("publication_id") == r["id"] else ("Verwandte Analyse" if de else "Related analysis")
            links.append(("#"+x["result_anchor"], label))
        else:
            # Show unanchored data records even when the publication filter is active.
            data_page = "/research-fields/data-de.html" if de else "/research-fields/data.html"
            links.append((data_page+"?q="+x["id"]+"&type=data#data-catalogue", x[lang]))
    for key in r.get("website_release",{}).get("release_files",[]):
        if key.endswith(".zip"):
            links.append(("/"+key,"Reproduktionspaket" if de else "Reproduction package"))
    linkhtml = " · ".join(f'<a href="{esc(u)}">{esc(t)}</a>' for u,t in links)
    return f'<article id="{esc(entry["id"])}" class="field data-entry" data-field="{esc(entry["field"])}" data-type="publication"><span class="kicker">{esc(entry["id"])} · {esc(entry["field"])}</span><h3><a href="{catalog}{esc(r["id"])}">{esc(r["label_"+lang])}</a></h3><p>{esc(r.get("summary_"+lang) or r["title"])}</p><p class="muted">{esc(status)}</p><p class="research-record-links">{linkhtml}</p></article>'


def update_hypothesis_navigation(s, entries, lang):
    """Refresh only managed hypothesis cross-links from explicit index relationships."""
    de = lang == "de"
    catalog = "/research-notes/publications-de.html#" if de else "/research-notes/publications.html#"
    data_page = "/research-fields/data-de.html" if de else "/research-fields/data.html"
    lookup = {x["id"]: x for x in entries if x["type"] == "hypothesis"}
    pattern = r'<article\b[^>]*\bdata-type="hypothesis"[^>]*>.*?</article>'

    def replace(match):
        article = match.group()
        id_match = re.search(r'\bid="([^"]+)"', article)
        if not id_match or id_match.group(1) not in lookup:
            raise ValueError("Unmapped hypothesis card")
        entry = lookup[id_match.group(1)]
        project = entry.get("project_id") or entry["id"]
        links = [("/research-notes/?lang="+lang+"#"+project, "Zum Forschungsprojekt" if de else "Open research project")]
        pubs = []
        if entry.get("publication_id"):
            pubs.append(entry["publication_id"])
        for x in entries:
            if x["type"] == "publication" and x.get("project_id") == project:
                pub = x["publication_id"]
                if pub not in pubs:
                    pubs.append(pub)
        links.extend((catalog+pub, "Publikation" if de else "Publication") for pub in pubs)
        for x in entries:
            if x["type"] == "data" and x.get("project_id") == project:
                links.append((data_page+"?q="+x["id"]+"&type=data#data-catalogue", x[lang]))
        navigation = '<p class="research-record-links">' + " · ".join(
            f'<a href="{esc(url)}">{esc(label)}</a>' for url,label in links) + '</p>'
        region = r'<p class="research-record-links">.*?</p>'
        old = re.search(region,article,re.S)
        if not old:
            raise ValueError("Missing hypothesis navigation: "+entry["id"])
        # Avoid silently dropping unrelated manually maintained resources.
        for href in re.findall(r'href="([^"]+)"',old.group()):
            href = html.unescape(href)
            if not (href.startswith("/research-notes/?lang="+lang+"#") or
                    href.startswith(catalog) or href.startswith(data_page+"?q=")):
                raise ValueError("Unmanaged hypothesis link: "+href)
        return one_replace(article,region,navigation)

    updated, count = re.subn(pattern,replace,s,flags=re.S)
    if count != len(lookup):
        raise ValueError("Hypothesis navigation count differs from index")
    return updated


def update_data_page(s, rows, entries, lang):
    # Replace publication cards and managed hypothesis navigation; preserve scientific text and data cards.
    pattern = r'<article\b[^>]*\bdata-type="publication"[^>]*>.*?</article>'
    old = list(re.finditer(pattern, s, flags=re.S))
    if not old:
        raise ValueError("Missing publication cards")
    known = {x["id"] for x in entries if x["type"]=="publication"}
    if any(re.search(r'\bid="([^"]+)"', m.group()).group(1) not in known for m in old):
        raise ValueError("Unmapped existing publication card")
    lookup = {x.get("publication_id",x["id"]):x for x in entries if x["type"]=="publication"}
    cards = "".join(card(r,lookup[r["id"]],lang,entries) for r in rows)
    first = old[0].start()
    s = s[:first] + cards + re.sub(pattern,"",s[first:],flags=re.S)
    count = f'{len(entries)} ' + ("Einträge" if lang=="de" else "records")
    s = one_replace(s, r'<p id="count" aria-live="polite">.*?</p>', f'<p id="count" aria-live="polite">{count}</p>')
    s = update_hypothesis_navigation(s, entries, lang)
    validate_data_page(s, entries)
    return s


def project_links(rows, lang):
    de=lang=="de"
    items=[]
    for r in rows:
        url=r.get("report_url_de",r["report_url"]) if de else r["report_url"]
        status=r.get("publication_status_"+lang,r["publication_status"])
        protocol=r.get("validation_protocol_url_de" if de else "validation_protocol_url")
        extra=f' · <a href="{esc(protocol)}">'+("Prüfprotokolle" if de else "Validation protocols")+"</a>" if protocol else ""
        items.append(f'<li><a href="{esc(url)}">{esc(r["label_"+lang])}</a>{extra} — {esc(status)}</li>')
    heading=("Freigegebene Berichte" if de else "Released reports")+f" ({len(rows)})"
    return f'<!-- publication-sync-{lang}:start --><details class="methods"><summary>{heading}</summary><ul>'+"".join(items)+f'</ul></details><!-- publication-sync-{lang}:end -->'


def update_projects(s, rows):
    for lang in ("en","de"):
        marker=rf'<!-- publication-sync-{lang}:start -->.*?<!-- publication-sync-{lang}:end -->'
        block=project_links(rows,lang)
        if re.search(marker,s,re.S):
            s=one_replace(s,marker,block)
        else:
            name="publications-de.html" if lang=="de" else "publications.html"
            anchor=f'<p><a href="{name}">'
            if s.count(anchor)!=1:
                raise ValueError("Research progress insertion point changed: "+lang)
            s=s.replace(anchor,block+anchor,1)
    return s


class Canonical(HTMLParser):
    def __init__(self):
        super().__init__(); self.urls=[]; self.noindex=False
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=="link" and a.get("rel")=="canonical": self.urls.append(a.get("href",""))
        if tag=="meta" and a.get("name","").lower()=="robots" and "noindex" in a.get("content","").lower(): self.noindex=True


def canonical(root,url):
    path=local_target(root,url)
    p=Canonical();p.feed(path.read_text(encoding="utf-8"))
    if p.noindex or len(p.urls)!=1:
        raise ValueError("Report not uniquely indexable: "+url)
    u=p.urls[0];parts=urlsplit(u)
    if parts.query or parts.fragment or local_target(root,u)!=path:
        raise ValueError("Noncanonical report target: "+url)
    return u


def update_sitemap(s,rows,root):
    ns={"s":"http://www.sitemaps.org/schemas/sitemap/0.9"}
    def urls(xml): return [x.text for x in ET.fromstring(xml).findall("s:url/s:loc",ns)]
    current=urls(s)
    if len(current)!=len(set(current)): raise ValueError("Duplicate sitemap URLs")
    seen=set(current);add=[]
    for r in rows:
        en=canonical(root,r["report_url"])
        de=canonical(root,r["report_url_de"]) if r.get("report_url_de") else None
        for url in dict.fromkeys(x for x in (en,de) if x):
            if url in seen: continue
            seen.add(url)
            lastmod=r.get("report_date")
            date=f'<lastmod>{esc(lastmod)}</lastmod>' if lastmod and re.fullmatch(r"\d{4}-\d{2}-\d{2}",lastmod) else ""
            alt="" if not de or de==en else "".join(f'<xhtml:link rel="alternate" hreflang="{lang}" href="{esc(link)}"/>' for lang,link in (("en",en),("de",de),("x-default",en)))
            add.append(f'  <url><loc>{esc(url)}</loc>{date}{alt}</url>\n')
    if s.count("</urlset>")!=1: raise ValueError("Invalid sitemap closing tag")
    out=s.replace("</urlset>","".join(add)+"</urlset>")
    if set(urls(out))!=seen: raise ValueError("Sitemap synchronization mismatch")
    return out


def outputs(root, rows):
    validate_releases(rows,root)
    source=json.loads(read(root,"research-fields/data-index.json"))
    source,_=registry_entries(rows,source,root)
    result={"research-fields/data-index.json":json.dumps(source,ensure_ascii=False,indent=2)+"\n"}
    for lang,name in (("en","research-fields/data.html"),("de","research-fields/data-de.html")):
        result[name]=update_data_page(read(root,name),rows,source["entries"],lang)
    result["research-notes/index.html"]=update_projects(read(root,"research-notes/index.html"),rows)
    for name in ("sitemap.xml","sitemap-research.xml"):
        result[name]=update_sitemap(read(root,name),rows,root)
    # Never rewrite receipt-pinned files. (Legacy register URL is a fixed exception.)
    pins={p for r in rows for p in r.get("website_release",{}).get("git_blobs",{})}
    if pins.intersection(result): raise ValueError("Discovery surface is receipt-pinned; explicit review required")
    return result


def sync(check=False,root=ROOT):
    rows=json.loads(read(root,"research-notes/publications.json"))["publications"]
    result=outputs(root,rows)
    stale=[name for name,value in result.items() if read(root,name)!=value]
    if check and stale: raise SystemExit("Stale discovery surfaces: "+", ".join(stale))
    if not check:
        for name in stale: (root/name).write_text(result[name],encoding="utf-8")
    print(f"Publication discovery surfaces: {len(rows)} released records, {len(result)} surfaces, {len(stale)} changed")


if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--check",action="store_true");sync(parser.parse_args().check)
