#!/usr/bin/env python3
"""Audit published GSE206368 contrasts and test directional gene-set overlap.
This is a secondary analysis of published gene-level tables, not raw-count reanalysis.
"""
from pathlib import Path
import csv, gzip, json, urllib.request, xml.etree.ElementTree as ET, tarfile, io
from scipy.stats import fisher_exact

OUT=Path("data/GSE206368"); OUT.mkdir(parents=True,exist_ok=True)
FILES={
 "TERM_vs_Homeostatic":"https://ftp.ncbi.nlm.nih.gov/geo/series/GSE206nnn/GSE206368/suppl/GSE206368_SupplTable2_TERMvsHomeo.csv.gz",
 "TE4_vs_TE4_T2KO":"https://ftp.ncbi.nlm.nih.gov/geo/series/GSE206nnn/GSE206368/suppl/GSE206368_SupplTable3_DEG_TE4vsTE4-T2KO.csv.gz",
}
ECS={"CNR1","CNR2","GPR18","GPR55","FAAH","MGLL","NAPEPLD","DAGLA","DAGLB","TRPV1","TRPV2","TRPV3","TRPV4","TRPA1","PPARA","PPARG","ABHD6","ABHD12"}
LYSO={"MITF","TFEB","TFE3","CTSB","CTSD","CST7","LAMP1","LAMP2","GPNMB","CD63","NPC1","NPC2","CTSL","CTSS","ATP6V1A","ATP6V1B2","ATP6V0D1"}
def fetch(name,url):
    path=OUT/(name+".csv.gz")
    req=urllib.request.Request(url,headers={"User-Agent":"MOLITOR-Research-reproducible-analysis/1.0"})
    with urllib.request.urlopen(req,timeout=90) as r, path.open("wb") as w:
        w.write(r.read())
    with gzip.open(path,"rt",encoding="utf-8-sig",newline="") as f:
        sample=f.read(8192); f.seek(0)
        try: dialect=csv.Sniffer().sniff(sample,delimiters=",;\t")
        except csv.Error: dialect=csv.excel
        reader=csv.DictReader(f,dialect=dialect)
        rows=list(reader); fields=reader.fieldnames or []
    gene_col=next((x for x in ["Gene","gene","gene_symbol","symbol","gene_name"] if x in fields),None)
    if gene_col is None:
        raise RuntimeError(f"No recognizable gene-symbol column in {name}; columns={fields}")
    matched=[]
    for row in rows:
        symbol=(row.get(gene_col) or "").strip().upper()
        if symbol in ECS or symbol in LYSO:
            matched.append(row)
    (OUT/(name+"_ECS_lysosome_markers.json")).write_text(json.dumps({
        "source":url,"row_count":len(rows),"columns":fields,"gene_column":gene_col,
        "matched_marker_rows":matched
    },indent=2),encoding="utf-8")
    print(f"{name}: rows={len(rows)} gene_column={gene_col}; marker_rows={len(matched)}")
    for row in matched:
        print("MARKER",name,json.dumps(row,ensure_ascii=False))
    return rows, {"contrast":name,"rows":len(rows),"columns":fields,"gene_column":gene_col,
                  "marker_rows":len(matched),"file":str(path)}
def fetch_clear_table5():
    """Retrieve the article's actual TFEB/CLEAR intersecting supplement via NCBI OA package."""
    api="https://www.ncbi.nlm.nih.gov/pmc/utils/oa/oa.fcgi?id=PMC9852006"
    req=urllib.request.Request(api,headers={"User-Agent":"MOLITOR-Research-reproducible-analysis/1.0"})
    with urllib.request.urlopen(req,timeout=90) as r:
        root=ET.fromstring(r.read())
    links=[e.attrib.get("href") for e in root.findall(".//link") if e.attrib.get("format")=="tgz"]
    if not links:
        raise RuntimeError("NCBI OA API did not return a tgz package for PMC9852006")
    req=urllib.request.Request(links[0],headers={"User-Agent":"MOLITOR-Research-reproducible-analysis/1.0"})
    with urllib.request.urlopen(req,timeout=120) as r:
        archive=tarfile.open(fileobj=io.BytesIO(r.read()),mode="r:gz")
    member=next((m for m in archive.getmembers() if m.name.endswith("NIHMS1844615-supplement-6.csv")),None)
    if member is None:
        raise RuntimeError("CLEAR Supplementary Table 5 CSV not found in PMC OA package")
    raw=archive.extractfile(member).read()
    (OUT/"NIHMS1844615-supplement-6.csv").write_bytes(raw)
    text=raw.decode("utf-8-sig")
    try: dialect=csv.Sniffer().sniff(text[:8192],delimiters=",;\\t")
    except csv.Error: dialect=csv.excel
    rows=list(csv.DictReader(io.StringIO(text),dialect=dialect))
    if not rows:
        raise RuntimeError("CLEAR Supplementary Table 5 is empty")
    fields=list(rows[0])
    gene_col=next((x for x in fields if x.strip().lower() in {"gene","gene symbol","symbol","gene_name","gene symbol (mouse)"}),None)
    if gene_col is None:
        gene_col=next((x for x in fields if "gene" in x.lower() and "id" not in x.lower()),None)
    if gene_col is None:
        raise RuntimeError(f"No gene-symbol column in CLEAR Table 5: {fields}")
    genes={str(r.get(gene_col,"")).strip().upper() for r in rows}
    genes.discard("")
    return rows,genes,{"source":api,"archive":links[0],"table":"Suppl. Table 5","rows":len(rows),"columns":fields,"gene_column":gene_col,"unique_genes":len(genes)}
(term_rows,term_meta)=fetch("TERM_vs_Homeostatic",FILES["TERM_vs_Homeostatic"])
(t2ko_rows,t2ko_meta)=fetch("TE4_vs_TE4_T2KO",FILES["TE4_vs_TE4_T2KO"])
(clear_rows,clear_genes,clear_meta)=fetch_clear_table5()
def index_rows(rows):
    return {r["Gene"].strip().upper():r for r in rows if r.get("Gene")}
term=index_rows(term_rows); t2ko=index_rows(t2ko_rows)
universe=set(term)&set(t2ko)
def num(row,key):
    try: return float(row[key])
    except (TypeError,ValueError,KeyError): return float("nan")
# GEO table 2: positive logFC is TERM relative to homeostatic; table 3 is
# TE4 vs TE4-T2KO, so negative logFC denotes higher expression in TE4-T2KO.
term_up_fdr={g for g in universe if num(term[g],"padj")<0.05 and num(term[g],"Log Fold Change")>0}
term_up_fc2={g for g in universe if num(term[g],"padj")<0.05 and num(term[g],"Log Fold Change")>1}
t2ko_up={g for g in universe if num(t2ko[g],"padj")<0.05 and num(t2ko[g],"Log Fold Change")<0}
def overlap_stats(a,b,label):
    overlap=a&b
    only_a=a-overlap; only_b=b-overlap
    neither=universe-(a|b)
    odds,p=fisher_exact([[len(overlap),len(only_a)],[len(only_b),len(neither)]],alternative="greater")
    return {"threshold":label,"universe_n":len(universe),"term_up_n":len(a),"t2ko_up_n":len(b),
            "overlap_n":len(overlap),"odds_ratio":float(odds),"fisher_greater_p":float(p),
            "overlap_genes":sorted(overlap)}
stats_fdr=overlap_stats(term_up_fdr,t2ko_up,"TERM padj<0.05 and logFC>0; TE4-T2KO padj<0.05 and logFC<0")
stats_fc2=overlap_stats(term_up_fc2,t2ko_up,"TERM padj<0.05 and logFC>1; TE4-T2KO padj<0.05 and logFC<0")
clear_overlap=t2ko_up & clear_genes
clear_report={
 "published_TE4_T2KO_upregulated_n":len(t2ko_up),
 "published_CLEAR_table_unique_gene_n":len(clear_genes),
 "intersection_n":len(clear_overlap),
 "intersection_genes":sorted(clear_overlap),
 "upregulated_genes_not_in_CLEAR_table_n":len(t2ko_up-clear_genes),
 "CLEAR_table_genes_not_in_upregulated_set_n":len(clear_genes-t2ko_up),
 "interpretation":"Exact gene-set intersection with the article's own CLEAR supplement; not an independent TFEB activity assay."
}
overlap_rows=[]
for gene in stats_fdr["overlap_genes"]:
    overlap_rows.append({
        "gene":gene,
        "TERM_logFC":term[gene]["Log Fold Change"],"TERM_padj":term[gene]["padj"],
        "TE4_vs_TE4_T2KO_logFC":t2ko[gene]["Log Fold Change"],
        "TE4_vs_TE4_T2KO_padj":t2ko[gene]["padj"],
        "interpretation":"higher in TERM vs homeostatic and higher in TE4-T2KO vs TE4"
    })
with (OUT/"directional_cross_contrast_overlap.csv").open("w",newline="",encoding="utf-8") as f:
    w=csv.DictWriter(f,fieldnames=list(overlap_rows[0].keys()));w.writeheader();w.writerows(overlap_rows)
summary={"tables":[term_meta,t2ko_meta],"CLEAR_supplement":clear_meta,"published_CLEAR_intersection":clear_report,"cross_contrast_overlap_FDR_only":stats_fdr,
         "cross_contrast_overlap_TERM_logFC_gt_1":stats_fc2,
         "note":"Both contrasts originate from the same study; overlap is internal cross-contrast consistency, not independent replication."}
(OUT/"audit_summary.json").write_text(json.dumps(summary,indent=2),encoding="utf-8")
print("CLEAR_INTERSECTION",json.dumps({k:v for k,v in clear_report.items() if k!="intersection_genes"}))\nprint("CLEAR_GENES",json.dumps(clear_report["intersection_genes"]))\nprint("OVERLAP_FDR",json.dumps({k:v for k,v in stats_fdr.items() if k!="overlap_genes"}))
print("OVERLAP_FC2",json.dumps({k:v for k,v in stats_fc2.items() if k!="overlap_genes"}))
