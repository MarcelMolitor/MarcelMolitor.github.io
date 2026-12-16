"""Assemble the existing bilingual editorial drafts without replacing German chapters.
Requires pandoc. Run the legacy repair script first; validate outputs using EPUBCheck.
"""
from pathlib import Path, PurePosixPath
import html
import re
import subprocess
import tempfile
import zipfile
import xml.etree.ElementTree as ET
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[1] / "ecs-lesereihe"
OPF = "{http://www.idpf.org/2007/opf}"
DC = "{http://purl.org/dc/elements/1.1/}"
XH = "{http://www.w3.org/1999/xhtml}"
EP = "{http://www.idpf.org/2007/ops}"
NC = "{http://www.daisy.org/z3986/2005/ncx/}"
MODIFIED = "2026-12-16T13:00:00Z"
def esc(s):
    return html.escape(s, quote=True)
def load(p):
    with zipfile.ZipFile(p) as z:
        assert z.testzip() is None
        assert len(z.namelist()) == len(set(z.namelist()))
        return {n:z.read(n) for n in z.namelist()}
def save(p, data):
    assert data["mimetype"] == b"application/epub+zip"
    for n,b in data.items():
        if n.endswith((".opf",".xhtml",".ncx",".svg",".xml")):
            ET.fromstring(b)
    temp = p.with_suffix(".tmp")
    with zipfile.ZipFile(temp,"w") as z:
        z.writestr("mimetype",data["mimetype"],compress_type=zipfile.ZIP_STORED)
        for n,b in data.items():
            if n!="mimetype":
                z.writestr(n,b,compress_type=zipfile.ZIP_DEFLATED)
    assert load(temp)==data
    temp.replace(p)
def sections(path):
    s=path.read_text(encoding="utf-8")
    s=re.sub(r"\A---\s*\n[\s\S]*?\n---\s*\n","",s,count=1)
    result=[]
    for part in re.split(r"(?=^# )",s,flags=re.M):
        if not part.strip(): continue
        assert part.startswith("# "), (path,part[:80])
        title,body=part[2:].split("\n",1)
        result.append((title.strip(),body.strip()))
    assert result
    return result
def fragment(md):
    p=subprocess.run(["pandoc","-f","markdown","-t","html5","--wrap=none","--no-highlight"],input=md,text=True,encoding="utf-8",capture_output=True,check=True)
    return p.stdout
def chapter(title, body, lang, css):
    return ('<?xml version="1.0" encoding="UTF-8"?>'
      f'<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" lang="{lang}" xml:lang="{lang}">'
      f'<head><title>{esc(title)}</title><link rel="stylesheet" type="text/css" href="{css}"/></head>'
      f'<body epub:type="bodymatter"><section><h1>{esc(title)}</h1>{fragment(body)}</section></body></html>').encode()
def replace_once(s,old,new):
    assert s.count(old)==1, old[:100]
    return s.replace(old,new,1)
def patch_package(s):
    s,n=re.subn(r'(<meta\b[^>]*property="dcterms:modified"[^>]*>)[^<]*(</meta>)',lambda m:m[1]+MODIFIED+m[2],s)
    assert n==1
    return s
def append_section(data, title, body, lang="de"):
    opf=next(n for n in data if n.endswith(".opf"))
    folder=str(PurePosixPath(opf).parent)
    nav=folder+"/nav.xhtml"
    ncx=next((n for n in data if n.endswith(".ncx")),None)
    flat=opf.endswith("/package.opf")
    rel="editorial-closing.xhtml" if flat else "text/editorial-closing.xhtml"
    path=folder+"/"+rel
    assert path not in data
    data[path]=chapter(title,body,lang,"book.css" if flat else "../styles/stylesheet1.css")
    p=data[opf].decode()
    p=replace_once(p,"</manifest>",f'<item id="editorial-closing" href="{rel}" media-type="application/xhtml+xml"/></manifest>')
    p=replace_once(p,"</spine>",'<itemref idref="editorial-closing"/></spine>')
    data[opf]=patch_package(p).encode()
    navs=data[nav].decode()
    # Append to the outer TOC list, not the nested list or landmarks.
    pattern=r'(<nav\b[^>]*epub:type="toc"[^>]*>)([\s\S]*?)(</nav>)'
    def add(m):
        inner=m[2]; k=inner.rfind("</ol>"); assert k>=0
        return m[1]+inner[:k]+f'<li><a href="{rel}">{esc(title)}</a></li>'+inner[k:]+m[3]
    navs,n=re.subn(pattern,add,navs,count=1);assert n==1
    data[nav]=navs.encode()
    if ncx:
        s=data[ncx].decode()
        # Existing Pandoc NCX may contain playOrder; use one higher than max.
        orders=[int(x) for x in re.findall(r'playOrder="(\d+)"',s)]
        order=f' playOrder="{max(orders)+1}"' if orders else ""
        s=replace_once(s,"</navMap>",f'<navPoint id="editorial-closing"{order}><navLabel><text>{esc(title)}</text></navLabel><content src="{rel}"/></navPoint></navMap>')
        data[ncx]=s.encode()
def german():
    for stem,source in (("ecs-grundlagen","ecs-grundlagen-abschluss"),("ecs-darm","ecs-darm-abschluss"),("ecs-rezeptoren","ecs-rezeptoren-abschluss"),("bildatlas","bildatlas"),("kuechenlabor-v2","kuechenlabor")):
        p=ROOT/(stem+".epub"); data=load(p)
        original=dict(data)
        parts=sections(ROOT/(source+".md"))
        title,body=next((t,b) for t,b in parts if "Abschlusswerkstatt" in t)
        append_section(data,title,body)
        if stem=="kuechenlabor-v2":
            for number,file in (("09","EPUB/c10.xhtml"),("10","EPUB/c11.xhtml")):
                t,b=next((t,b) for t,b in parts if t.startswith(number+" · "))
                # Keep the original chapter document, replacing only the updated paragraph.
                old=data[file].decode()
                if number=="09":
                    updated=re.search(r'^OEA ist mit Anandamid.*?(?=\n\n|\Z)',b,re.M).group()
                    old,n=re.subn(r'<p>OEA ist mit Anandamid[\s\S]*?</p>',lambda m:fragment(updated).strip(),old,count=1); assert n==1
                else:
                    sentence="Ein kleinerer Ki-Wert bedeutet unter vergleichbaren Versuchsbedingungen eine höhere Bindungsaffinität."
                    old=replace_once(old,sentence,sentence+" Ki ist keine EC50 und beschreibt nicht die Konzentration, bei der ein halbmaximaler funktioneller Effekt erreicht wird.")
                data[file]=old.encode()
        if stem=="ecs-rezeptoren":
            n="EPUB/text/ch001.xhtml";s=data[n].decode()
            old='<a href="https://www.rcsb.org/structure/9GE3">RCSB PDB 9GE3</a> · <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC11701112/">Structural insight into GPR55 ligand recognition and G-protein coupling</a>'
            new='<a href="https://www.rcsb.org/structure/9GE3">PDB 9GE3</a> · <a href="https://pubmed.ncbi.nlm.nih.gov/40000629/">zugehörige Studie</a> · getrennte Studie: <a href="https://www.rcsb.org/structure/8ZX4">PDB 8ZX4</a> und <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC11701112/">Xia et al.</a>'
            data[n]=replace_once(s,old,new).encode()
        # Only known metadata/navigation/chapters may change; all other files are preserved.
        changed=[n for n in original if original[n]!=data[n]]
        allowed={n for n in original if n.endswith((".opf",".ncx","/nav.xhtml"))}
        if stem=="kuechenlabor-v2":allowed.update(("EPUB/c10.xhtml","EPUB/c11.xhtml"))
        if stem=="ecs-rezeptoren":allowed.add("EPUB/text/ch001.xhtml")
        assert set(changed)<=allowed
        save(p,data); print(stem, "updated", changed, "new closing section")
def english():
    for stem,count in (("kuechenlabor",25),("bildatlas",7),("ecs-grundlagen",34),("ecs-darm",20),("ecs-rezeptoren",21)):
        p=ROOT/(stem+"-en.epub"); old=load(p); parts=sections(ROOT/(stem+"-en.md"))
        pattern=r"^\d{2} · " if stem=="kuechenlabor" else r"^Plate [IVX]+ · " if stem=="bildatlas" else r"^\d+\. "
        assert sum(bool(re.match(pattern,t)) for t,b in parts)==count,stem
        pkg=ET.fromstring(old["EPUB/content.opf"])
        title=pkg.find(".//"+DC+"title").text
        uid=pkg.find(".//"+DC+"identifier").text
        data={n:b for n,b in old.items() if n=="mimetype" or n.startswith("META-INF/") or n.startswith("EPUB/styles/") or n.startswith("EPUB/media/") or n in ("EPUB/text/title_page.xhtml","EPUB/text/series-cover.xhtml")}
        css="styles/stylesheet1.css"
        assert "EPUB/"+css in data
        # The existing English atlas already contains localized illustrations.
        if stem=="bildatlas":
            images=["file0.jpg","file1.jpg","file2.jpg","file3.svg","file4.svg","file5.svg","file6.svg"]
            i=0; modified=[]
            for t,b in parts:
                if re.match(pattern,t):
                    image=images[i];i+=1;assert "EPUB/media/"+image in data
                    if re.search(r"^!\[.*?\]\(tafeln/[^)]+\)",b,re.M):
                        b=re.sub(r"(^!\[[^\n]*?\])\(tafeln/[^)]+\)",lambda m:m[1]+"(../media/"+image+")",b,count=1,flags=re.M)
                    else:
                        b="!["+t+"](../media/"+image+")\n\n"+b
                    b=re.sub(r"EPUB/media/tafel-\d+\.svg", "the embedded teaching illustration",b)
                modified.append((t,b))
            parts=modified;assert i==7
        # Mark the edition accurately on its retained title page.
        tp=data["EPUB/text/title_page.xhtml"].decode()
        tp=re.sub(r"<p>\d{4}-\d{2}-\d{2}</p>","<p>December 2026 · Expanded editorial draft</p>",tp,count=1)
        data["EPUB/text/title_page.xhtml"]=tp.encode()
        manifest=['<item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>',
                  '<item id="title" href="text/title_page.xhtml" media-type="application/xhtml+xml"/>']
        spine=[]; cover="EPUB/text/series-cover.xhtml" in data
        if cover:
            manifest.append('<item id="cover-page" href="text/series-cover.xhtml" media-type="application/xhtml+xml"/>')
            spine.append('<itemref idref="cover-page" linear="no"/>')
        spine.append('<itemref idref="title"/>')
        for i,n in enumerate(sorted(data)):
            if n.startswith(("EPUB/styles/","EPUB/media/")):
                typ={".css":"text/css",".svg":"image/svg+xml",".jpg":"image/jpeg",".jpeg":"image/jpeg",".png":"image/png"}[PurePosixPath(n).suffix]
                prop=' properties="cover-image"' if n=="EPUB/media/series-cover.svg" and cover else ""
                manifest.append(f'<item id="asset{i}" href="{esc(n[5:])}" media-type="{typ}"{prop}/>')
        nav=[]
        for i,(t,b) in enumerate(parts,1):
            ident=f"ch{i:03d}";rel="text/"+ident+".xhtml"
            data["EPUB/"+rel]=chapter(t,b,"en","../"+css)
            manifest.append(f'<item id="{ident}" href="{rel}" media-type="application/xhtml+xml"/>')
            spine.append(f'<itemref idref="{ident}"/>')
            nav.append(f'<li><a href="{rel}">{esc(t)}</a></li>')
        landmarks='<nav epub:type="landmarks" hidden="hidden"><ol>'
        if cover: landmarks+='<li><a epub:type="cover" href="text/series-cover.xhtml">Cover</a></li>'
        landmarks+='<li><a epub:type="titlepage" href="text/title_page.xhtml">Title page</a></li></ol></nav>'
        data["EPUB/nav.xhtml"]=('<?xml version="1.0" encoding="UTF-8"?>'
          '<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" xml:lang="en" lang="en"><head><title>Contents</title><link rel="stylesheet" href="'+css+'" type="text/css"/></head><body><nav epub:type="toc" id="toc"><h1>Contents</h1><ol>'+''.join(nav)+'</ol></nav>'+landmarks+'</body></html>').encode()
        data["EPUB/content.opf"]=('<?xml version="1.0" encoding="UTF-8"?>'
          '<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="bookid" xml:lang="en"><metadata xmlns:dc="http://purl.org/dc/elements/1.1/">'
          f'<dc:identifier id="bookid">{esc(uid)}</dc:identifier><dc:title>{esc(title)}</dc:title><dc:language>en</dc:language><dc:creator>Marcel Molitor</dc:creator><dc:publisher>MOLITOR Books</dc:publisher><dc:date>2026-12-16</dc:date><meta property="dcterms:modified">{MODIFIED}</meta></metadata><manifest>'
          +''.join(manifest)+'</manifest><spine>'+''.join(spine)+'</spine></package>').encode()
        save(p,data); print(stem+"-en",len(parts),"sections",count,"numbered or plate topics")
if __name__=="__main__":
    german()
    english()
