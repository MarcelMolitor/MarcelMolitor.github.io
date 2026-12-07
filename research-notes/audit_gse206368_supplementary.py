#!/usr/bin/env python3
"""Download and audit published GSE206368 supplementary differential-expression tables.
This is a targeted validation of published gene-level contrasts, not a reanalysis of raw counts.
"""
from pathlib import Path
import csv, gzip, io, json, urllib.request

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
    candidates=["gene","gene_symbol","symbol","gene_name","Gene","Gene symbol","Gene name"]
    gene_col=next((x for x in candidates if x in fields),None)
    if gene_col is None:
        gene_col=next((x for x in fields if "gene" in x.lower() and "id" not in x.lower()),None)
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
    print(f"{name}: rows={len(rows)} gene_column={gene_col} columns={fields}")
    print(f"{name}: matched_marker_rows={len(matched)}")
    for row in matched:
        print("MARKER",name,json.dumps(row,ensure_ascii=False))
    return {"contrast":name,"rows":len(rows),"columns":fields,"gene_column":gene_col,
            "marker_rows":len(matched),"file":str(path)}
summary=[fetch(k,v) for k,v in FILES.items()]
(OUT/"audit_summary.json").write_text(json.dumps(summary,indent=2),encoding="utf-8")
