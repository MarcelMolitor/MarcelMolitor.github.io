#!/usr/bin/env python3
"""Audit published GSE206368 contrasts and test directional gene-set overlap.
This is a secondary analysis of published gene-level tables, not raw-count reanalysis.
"""
from pathlib import Path
import csv, gzip, json, urllib.request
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
(term_rows,term_meta)=fetch("TERM_vs_Homeostatic",FILES["TERM_vs_Homeostatic"])
(t2ko_rows,t2ko_meta)=fetch("TE4_vs_TE4_T2KO",FILES["TE4_vs_TE4_T2KO"])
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
summary={"tables":[term_meta,t2ko_meta],"CLEAR_supplement":{"status":"not_retrieved","reason":"NCBI OA package endpoint returned HTTP 404 in GitHub Actions; article lists the original CLEAR intersect file as Suppl. Table 5."},"cross_contrast_overlap_FDR_only":stats_fdr,
         "cross_contrast_overlap_TERM_logFC_gt_1":stats_fc2,
         "note":"Both contrasts originate from the same study; overlap is internal cross-contrast consistency, not independent replication."}
(OUT/"audit_summary.json").write_text(json.dumps(summary,indent=2),encoding="utf-8")
print("OVERLAP_FDR",json.dumps({k:v for k,v in stats_fdr.items() if k!="overlap_genes"}))
print("OVERLAP_FC2",json.dumps({k:v for k,v in stats_fc2.items() if k!="overlap_genes"}))
