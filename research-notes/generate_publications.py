"""Generate publication catalogs and citations from one reviewed registry."""
import argparse
import html
import json
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
FOLDER = ROOT / "research-notes"
HOST = "https://marcelmolitor.github.io"
GITHUB = "https://github.com/MarcelMolitor/MarcelMolitor.github.io"
def esc(value):
    return html.escape(str(value), quote=True)

def outputs(rows):
    result = {}
    bib, ris = [], []
    for lang in ("en", "de"):
        german = lang == "de"
        name = "publications-de.html" if german else "publications.html"
        title = "Marcel Molitor – ECS-Publikationen und Forschungsdaten" if german else "Marcel Molitor – ECS Publications and Research Data"
        ld = {"@context":"https://schema.org","@type":"CollectionPage","name":title,"inLanguage":lang,"url":HOST+"/research-notes/"+name,"mainEntity":{"@type":"ItemList","itemListElement":[{"@type":"ListItem","position":i+1,"item":{"@type":"CreativeWork","name":r["title"],"url":r["report_url"],"author":{"@type":"Person","name":r["creator"],"sameAs":r["orcid"]}}} for i,r in enumerate(rows)]}}
        ld["description"] = ("Publikationen von Marcel Molitor zur Endocannabinoid-Forschung: Forschungsberichte, offene Daten, DOI, BibTeX, RIS und reproduzierbare Analysen." if german else "Marcel Molitor’s endocannabinoid research publications: research reports, open data, DOI, BibTeX, RIS and reproducible analyses.")
        for entry in ld["mainEntity"]["itemListElement"]:
            entry["item"]["author"].update({"@id":HOST+"/#person","url":HOST+"/ueber-mich/"})
        ld["author"] = {"@id":HOST+"/#person"}
        ld["isPartOf"] = {"@id":HOST+"/#website"}
        cards = []
        for r in rows:
            report = r.get("report_url_de", r["report_url"]) if german else r["report_url"]
            date = r.get("report_date") or ("Datum offen" if german else "Date not confirmed")
            review = ("Begutachtet" if german else "Peer-reviewed") if r["peer_reviewed"] else ("Nicht begutachtet" if german else "Not peer-reviewed")
            links = '<a href="'+esc(report)+'">'+("Bericht" if german else "Report")+'</a> · <a href="'+GITHUB+'">GitHub</a>'
            if r.get("url"):
                label = "Zenodo" if r["verification_status"]=="verified" else ("Zenodo-Kandidat (ungeprüft)" if german else "Zenodo candidate (unverified)")
                links += ' · <a href="'+esc(r["url"])+'">'+label+'</a>'
            if r["verification_status"]=="verified" and r.get("doi"):
                links += ' · <a href="https://doi.org/'+esc(r["doi"])+'">DOI '+esc(r["doi"])+'</a>'
            links += ' · <a href="'+esc(r["orcid"])+'">ORCID</a>'
            license_text = esc(r.get("license")) if r.get("license_status")=="verified" and r.get("license") else ("Lizenzprüfung ausstehend" if german else "License review pending")
            status = r["publication_status"]
            archived = "archived" if r["verification_status"] == "verified" else "preliminary"
            if german:
                status = {"Published on Zenodo; metadata verified": "Auf Zenodo veröffentlicht; Metadaten verifiziert", "exploratory website report": "Explorativer Website-Bericht", "draft report": "Berichtsentwurf"}.get(status, status)
            cards.append('<article data-publication-status="'+archived+'" id="'+esc(r["id"])+'"><h2>'+esc(r["label_"+lang])+'</h2><p class="mr-pub-meta">'+esc(r["id"])+' · '+esc(date)+' · '+review+'</p><p class="mr-pub-status">'+esc(status)+'</p><p class="mr-pub-links">'+links+'</p><p class="mr-pub-license">'+license_text+'</p></article>')
        tpl=(FOLDER/("publication-template-"+lang+".txt")).read_text(encoding="utf-8")
        result[name]=tpl.replace("@@JSONLD@@",json.dumps(ld,ensure_ascii=False,separators=(",",":")).replace("<","\\u003c")).replace("@@ARTICLES@@","".join(cards))
    for r in rows:
        title=r["title"].replace("{","").replace("}","").replace("\\","")
        fields=["  author = {Molitor, Marcel}","  title = {"+title+"}","  url = {"+r["report_url"]+"}"]
        lines=["TY  - RPRT","ID  - "+r["id"],"AU  - Molitor, Marcel","TI  - "+r["title"],"UR  - "+r["report_url"]]
        if r.get("report_date"):
            fields.append("  year = {"+r["report_date"][:4]+"}")
            lines.append("PY  - "+r["report_date"][:4])
        if r.get("doi") and r["verification_status"]=="verified":
            fields.append("  doi = {"+r["doi"]+"}")
            lines.append("DO  - "+r["doi"])
        note=("Peer-reviewed" if r["peer_reviewed"] else "Not peer-reviewed")+("; archive DOI not verified" if r["verification_status"]!="verified" else "")
        fields.append("  note = {"+note+"}")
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
    for name,content in outputs(rows).items():
        target=FOLDER/name
        if args.check:
            if target.read_text(encoding="utf-8")!=content:
                raise SystemExit("Stale generated file: "+name+"; run python3 research-notes/generate_publications.py")
        else:
            target.write_text(content,encoding="utf-8")
    print("Synchronized publication outputs:",len(rows),"records")

if __name__=="__main__":
    main()
