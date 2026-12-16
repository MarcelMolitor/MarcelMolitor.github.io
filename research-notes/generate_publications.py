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

SUMMARIES = {
    "MOL-AGE-001": [
        "GSE122085: neun ECS-Gene, 16 Mikroglia-Bibliotheken und drei Analysen mit je 1.000 expressionsangepassten Kontrollverläufen. Perfekte Trennleistung, aber keine nachgewiesene Überlegenheit.",
        "GSE122085: nine ECS genes, 16 microglial libraries and three analyses with 1,000 expression-matched control trajectories each. Perfect separation, but no demonstrated superiority."
    ],
    "MOL-PUB-007": [
        "Konsolidierter Forschungsphasenabschluss mit Evidenz, Gegenbefunden und statistischer Modellierung; biologische Validierung offen.",
        "Consolidated research-phase closeout with evidence, counterevidence and statistical modeling; biological validation outstanding."
    ],
    "MOL-PUB-001": [
        "Register explorativer Hypothesen und Literaturhinweise zum Endocannabinoid-System; keine validierten Befunde.",
        "Register of exploratory hypotheses and literature notes on the endocannabinoid system; not validated findings."
    ],
    "MOL-PUB-002": [
        "Explorativer Vergleich von neun Cryo-EM-Modellen des GPR55-Rezeptors und kopplungsassoziierter Konformationen.",
        "Exploratory comparison of nine GPR55 cryo-EM models and coupling-associated conformations."
    ],
    "MOL-PUB-003": [
        "Technische Sensitivität und datensatzübergreifender Vergleich der GPR55-Transkriptdetektion in mikrogliaangereicherten Einzelzelldaten.",
        "Technical sensitivity and cross-dataset comparison of GPR55 transcript detection in microglia-enriched single-cell data."
    ],
    "MOL-PUB-004": [
        "Reproduzierte Netzwerkanalyse von 27 Proben und 15.623 Zielgenen. ATP6V0E2 erreicht Rang 1; keine genomweite statistische Bestätigung nach Mehrfachtestkorrektur.",
        "Reproduced network analysis of 27 samples and 15,623 targets. ATP6V0E2 ranks first; no genome-wide statistical confirmation after multiple-testing correction."
    ],
    "MOL-PUB-005": [
        "Datensatzübergreifende Untersuchung: Das erhöhte Kodetektionssignal in GSE137444 wurde in GSE204702 nicht bestätigt. Abschlussbericht mit Integritätsaudit und methodischen Grenzen.",
        "Cross-dataset investigation: excess co-detection in GSE137444 was not corroborated in GSE204702. Closeout report with integrity audit and methodological limitations."
    ],
    "MOL-PUB-006": [
        "Gezielte Literaturprüfung und 216 synthetische Modellkombinationen; keine experimentellen Messdaten.",
        "Targeted literature review and 216 synthetic model combinations; no experimental measurements."
    ]
}

def outputs(rows):
    result = {}
    bib, ris = [], []
    for lang in ("en", "de"):
        german = lang == "de"
        name = "publications-de.html" if german else "publications.html"
        title = "ECS-Publikationen und Forschungsdaten | MOLITOR Research" if german else "ECS Publications and Research Data | MOLITOR Research"
        ld = {"@context":"https://schema.org","@type":"CollectionPage","name":title,"inLanguage":lang,"url":HOST+"/research-notes/"+name,"mainEntity":{"@type":"ItemList","itemListElement":[{"@type":"ListItem","position":i+1,"item":{"@type":"CreativeWork","name":r["title"],"url":r["report_url"],"author":{"@type":"Person","name":r["creator"],"sameAs":r["orcid"]}}} for i,r in enumerate(rows)]}}
        ld["description"] = ("Forschungsberichte zum Endocannabinoid-System, offene Daten, DOI, BibTeX, RIS und reproduzierbare Analysen von Marcel Molitor." if german else "Explore endocannabinoid system research reports, open data, DOI references, BibTeX, RIS and reproducible analyses by Marcel Molitor.")
        for entry in ld["mainEntity"]["itemListElement"]:
            entry["item"]["author"].update({"@id":HOST+"/#person","url":HOST+"/ueber-mich/"})
        ld["author"] = {"@id":HOST+"/#person"}
        ld["isPartOf"] = {"@id":HOST+"/#website"}
        cards = []
        for r in rows:
            report = r.get("report_url_de", r["report_url"]) if german else r["report_url"]
            date = r.get("report_date") or ("Datum offen" if german else "Date not confirmed")
            review = ("Begutachtet" if german else "Peer-reviewed") if r["peer_reviewed"] else ("Nicht begutachtet" if german else "Not peer-reviewed")
            key = r["id"]
            action = "Bericht lesen" if german else "Read report"
            final = "Abschlussbericht" if german else "Final report"
            extra = ""
            if key == "MOL-PUB-001":
                action = "Register öffnen" if german else "Open register"
                if german and "?" not in report:
                    report += "?lang=de"
            elif key in ("MOL-PUB-002", "MOL-PUB-003", "MOL-PUB-004"):
                if key == "MOL-PUB-002":
                    anchor = ("gpr55-publication-de.html" if german else "gpr55-publication.html") + "#m274-final-report"
                    final = "GPR55 M274 – " + final
                elif key == "MOL-PUB-003":
                    anchor = "gpr55-transcript-report.html#final-" + lang
                    action = "Daten und Methoden (EN)" if german else "Data and methods"
                else:
                    anchor = "gse173337-network-audit-2026-12-06/?lang=" + lang + "#final-report"
                    action = "Netzwerkanalyse" if german else "Network analysis"
                    if german and "?" not in report:
                        report += "?lang=de"
                stamp = "16. Dezember 2026" if german else "16 December 2026"
                extra = f'<p class="mr-pub-links"><a href="{esc(anchor)}">{final}</a> · {stamp}</p>'
            elif key in ("MOL-PUB-005", "MOL-PUB-006", "MOL-PUB-007", "MOL-AGE-001"):
                action = final
            links = '<a href="'+esc(report)+'">'+action+'</a>'
            if r["id"] == "MOL-PUB-006":
                links += ' · <a href="mol-ecs-003-phase-audit.csv">'+("Ergebnisse (CSV)" if german else "Results (CSV)")+'</a> · <a href="mol-ecs-003-phase-audit.py">'+("Analysecode" if german else "Analysis code")+'</a>'
            if key == "MOL-AGE-001":
                links += ' · <a href="https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE122085">GSE122085</a>'
            if r.get("url"):
                label = "Zenodo" if r["verification_status"]=="verified" else ("Zenodo-Kandidat (ungeprüft)" if german else "Zenodo candidate (unverified)")
                links += ' · <a href="'+esc(r["url"])+'">'+label+'</a>'
            if r["verification_status"]=="verified" and r.get("doi"):
                links += ' · <a href="https://doi.org/'+esc(r["doi"])+'">DOI '+esc(r["doi"])+'</a>'
            license_text = esc(r.get("license")) if r.get("license_status")=="verified" and r.get("license") else ("Lizenzprüfung ausstehend" if german else "License review pending")
            status = r["publication_status"]
            archived = "archived" if r["verification_status"] == "verified" else "preliminary"
            if german:
                status = {"Exploratory phase complete; superiority not demonstrated; independent biological validation outstanding": "Explorative Phase abgeschlossen; Überlegenheit nicht nachgewiesen; unabhängige biologische Validierung offen", "Published on Zenodo; metadata verified": "Auf Zenodo veröffentlicht; Metadaten verifiziert", "exploratory website report": "Explorativer Website-Bericht", "draft report": "Berichtsentwurf", "Descriptive investigation concluded; biological corroboration outstanding": "Deskriptive Untersuchung abgeschlossen; biologische Bestätigung offen", "Computational phase complete; biological validation outstanding": "Rechnerische Phase abgeschlossen; biologische Validierung offen", "Computational exploratory phase complete (E2); biological validation outstanding": "Rechnerische explorative Phase abgeschlossen (E2); biologische Validierung offen"}.get(status, status)
            summary = SUMMARIES.get(r["id"], ["", ""])[0 if german else 1]
            detail = ('<p class="mr-pub-summary">'+esc(summary)+'</p>') if summary else ""
            if german and not r.get("report_url_de") and not extra and r["id"] != "MOL-PUB-001":
                detail += '<p class="mr-pub-language">Bericht ggf. auf Englisch</p>'
            detail += extra
            cards.append('<article data-publication-status="'+archived+'" id="'+esc(r["id"])+'"><h2>'+esc(r["label_"+lang])+'</h2><p class="mr-pub-meta">'+esc(r["id"])+' · '+esc(date)+' · '+review+'</p><p class="mr-pub-status">'+esc(status)+'</p>'+detail+'<p class="mr-pub-links">'+links+'</p><p class="mr-pub-license">'+license_text+'</p></article>')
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
