"""Generate both publication catalogues and citations from the approved registry."""
import argparse
import html
import json
from pathlib import Path
from urllib.parse import urljoin
from validate_publications import validate_registry
from publication_release_gate import blob_sha
from sync_publication_surfaces import sync as sync_surfaces

ROOT = Path(__file__).resolve().parents[1]
FOLDER = ROOT / "research-notes"
HOST = "https://marcelmolitor.github.io"
def esc(value):
    return html.escape(str(value), quote=True)

def bib_text(value):
    """Preserve citation text while escaping TeX special characters."""
    codes = {"\\": r"\textbackslash{}", "{": r"\{", "}": r"\}",
             "%": r"\%", "&": r"\&", "$": r"\$", "#": r"\#",
             "_": r"\_", "~": r"\textasciitilde{}", "^": r"\textasciicircum{}"}
    return "".join(codes.get(ch, ch) for ch in value)

def groups_for(r, lang):
    german = lang == "de"
    report = r.get("report_url_de",r["report_url"]) if german else r["report_url"]
    groups = [{"links":[dict(x) for x in group["links"]], **({"suffix":group["suffix"]} if group.get("suffix") else {})}
              for group in r.get("catalog_link_groups_"+lang,[])]
    seen = {urljoin(HOST+"/research-notes/", x["url"]) for g in groups for x in g["links"]}
    def add(url,label):
        if url and urljoin(HOST+"/research-notes/",url) not in seen:
            if not groups:
                groups.append({"links":[]})
            groups[-1]["links"].append({"url":url,"label":label})
            seen.add(urljoin(HOST+"/research-notes/",url))
    add(report,"Abschlussbericht" if german else "Final report")
    add(r.get("validation_protocol_url_de" if german else "validation_protocol_url"),"Prüfprotokolle" if german else "Validation protocols")
    if r.get("url"):
        add(r["url"], "Zenodo" if r["verification_status"]=="verified" else ("Zenodo-Kandidat (ungeprüft)" if german else "Zenodo candidate (unverified)"))
    if r["verification_status"]=="verified" and r.get("doi"):
        add("https://doi.org/"+r["doi"],"DOI "+r["doi"])
    return groups

def outputs(rows):
    result = {}
    metrics_version = blob_sha(FOLDER / "publication-metrics.js")[:12]
    bib, ris = [], []
    for lang in ("en","de"):
        german = lang == "de"
        name = "publications-de.html" if german else "publications.html"
        title = "ECS-Publikationen und Forschungsdaten | MOLITOR Research" if german else "ECS Publications and Research Data | MOLITOR Research"
        ld = {"@context":"https://schema.org","@type":"CollectionPage","name":title,"inLanguage":lang,"url":HOST+"/research-notes/"+name,
              "mainEntity":{"@type":"ItemList","itemListElement":[{"@type":"ListItem","position":i+1,"item":{"@type":"CreativeWork","name":r["title"],"url":r.get("report_url_de",r["report_url"]) if german else r["report_url"],"author":{"@type":"Person","name":r["creator"],"sameAs":r["orcid"],"@id":HOST+"/#person","url":HOST+"/ueber-mich/"}}} for i,r in enumerate(rows)]}}
        ld["description"] = "Forschungsberichte zum Endocannabinoid-System, offene Daten, DOI, BibTeX, RIS und reproduzierbare Analysen von Marcel Molitor." if german else "Explore endocannabinoid system research reports, open data, DOI references, BibTeX, RIS and reproducible analyses by Marcel Molitor."
        ld["author"]={"@id":HOST+"/#person"}
        ld["isPartOf"]={"@id":HOST+"/#website"}
        cards=[]
        for r in rows:
            date=r.get("report_date") or ("Datum offen" if german else "Date not confirmed")
            if r.get("website_version") and r["website_version"]==r.get("version"):
                date+=" · V"+r["website_version"]
            review=("Begutachtet" if german else "Peer-reviewed") if r["peer_reviewed"] else ("Nicht begutachtet" if german else "Not peer-reviewed")
            status=r.get("publication_status_"+lang,r["publication_status"])
            summary=r.get("summary_"+lang,"")
            detail='<p class="mr-pub-summary">'+esc(summary)+'</p>' if summary else ""
            links=""
            for g in groups_for(r,lang):
                line=" · ".join('<a href="'+esc(x["url"])+'">'+esc(x["label"])+'</a>' for x in g["links"])
                if g.get("suffix"):
                    line+=" · "+esc(g["suffix"])
                links+='<p class="mr-pub-links">'+line+'</p>'
            license_text=esc(r["license"]) if r.get("license_status")=="verified" and r.get("license") else ("Lizenzprüfung ausstehend" if german else "License review pending")
            archived="archived" if r["verification_status"]=="verified" else "preliminary"
            cards.append('<article data-publication-status="'+archived+'" id="'+esc(r["id"])+'"><h2>'+esc(r["label_"+lang])+'</h2><p class="mr-pub-meta">'+esc(r["id"])+' · '+esc(date)+' · '+review+'</p><p class="mr-pub-status">'+esc(status)+'</p>'+detail+links+'<p class="mr-pub-license">'+license_text+'</p></article>')
        tpl=(FOLDER/("publication-template-"+lang+".txt")).read_text(encoding="utf-8")
        token = "@@METRICS_VERSION@@"
        if tpl.count(token) != 1 or tpl.count('src="publication-metrics.js?v=' + token + '"') != 1:
            raise ValueError("Invalid metrics version placeholder: " + lang)
        tpl = tpl.replace(token, metrics_version)
        result[name]=tpl.replace("@@JSONLD@@",json.dumps(ld,ensure_ascii=False,separators=(",",":")).replace("<","\\u003c")).replace("@@ARTICLES@@","".join(cards))
    for r in rows:
        title=bib_text(r["title"])
        fields=["  author = {Molitor, Marcel}","  title = {"+title+"}","  url = {"+r["report_url"]+"}"]
        lines=["TY  - RPRT","ID  - "+r["id"],"AU  - Molitor, Marcel","TI  - "+r["title"],"UR  - "+r["report_url"]]
        if r.get("report_date"):
            fields.append("  year = {"+r["report_date"][:4]+"}")
            lines.append("PY  - "+r["report_date"][:4])
        if r.get("doi") and r["verification_status"]=="verified":
            fields.append("  doi = {"+r["doi"]+"}")
            lines.append("DO  - "+r["doi"])
        note=r.get("citation_note") or (("Version "+r["website_version"]+"; ") if r.get("website_version") else "")+("Peer-reviewed" if r["peer_reviewed"] else "Not peer-reviewed")+("; archive DOI not verified" if r["verification_status"]!="verified" else "")
        fields.append("  note = {"+bib_text(note)+"}")
        bib.append("@misc{"+r["id"]+",\n"+",\n".join(fields)+"\n}")
        ris.append("\n".join(lines+["N1  - "+note,"ER  - "]))
    result["publications.bib"]="\n\n".join(bib)+"\n"
    result["publications.ris"]="\n\n".join(ris)+"\n"
    return result

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--check",action="store_true")
    args=parser.parse_args()
    rows=json.loads((FOLDER/"publications.json").read_text(encoding="utf-8"))["publications"]
    validate_registry(rows, ROOT)
    for name,content in outputs(rows).items():
        target=FOLDER/name
        if args.check:
            if target.read_text(encoding="utf-8")!=content:
                raise SystemExit("Stale generated file: "+name+"; run python3 research-notes/generate_publications.py")
        else:
            target.write_text(content,encoding="utf-8")
    sync_surfaces(check=args.check, root=ROOT)
    print("Synchronized publication outputs:",len(rows),"records")

if __name__=="__main__":
    main()
