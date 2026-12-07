#!/usr/bin/env python3
"""Descriptive, replicate-aware marker audit of human microglia in GSE219284.
No differential-expression p-values are calculated; this is a QC/summary stage.
"""
from pathlib import Path
import gzip, urllib.request, csv, re, json, math, statistics

OUT=Path("data/GSE219284"); OUT.mkdir(parents=True,exist_ok=True)
URL="https://ftp.ncbi.nlm.nih.gov/geo/series/GSE219nnn/GSE219284/suppl/GSE219284_counts.txt.gz"
SOFT="https://ftp.ncbi.nlm.nih.gov/geo/series/GSE219nnn/GSE219284/soft/GSE219284_family.soft.gz"
def download(url,path):
    req=urllib.request.Request(url,headers={"User-Agent":"MOLITOR-Research-reproducible-analysis/1.0"})
    with urllib.request.urlopen(req,timeout=180) as r, path.open("wb") as w: w.write(r.read())
counts_path=OUT/"GSE219284_counts.txt.gz"
soft_path=OUT/"GSE219284_family.soft.gz"
download(URL,counts_path); download(SOFT,soft_path)

# Map the count-matrix HMG sample code to the GEO sample title and treatment.
samples={}
current=None
with gzip.open(soft_path,"rt",encoding="utf-8",errors="replace") as f:
    for line in f:
        line=line.rstrip("\n")
        if line.startswith("^SAMPLE = "):
            current=line.split("=",1)[1].strip()
            samples[current]={}
        elif current and line.startswith("!Sample_title = "):
            samples[current]["title"]=line.split("=",1)[1].strip()
        elif current and line.startswith("!Sample_description = "):
            samples[current]["description"]=line.split("=",1)[1].strip()
        elif current and line.startswith("!Sample_characteristics_ch1 = "):
            samples[current].setdefault("characteristics",[]).append(line.split("=",1)[1].strip())

# GEO descriptions identify the HMGxx_y token used in featureCounts column headers.
sample_map={}
for gsm,meta in samples.items():
    text=" ".join([meta.get("title",""),meta.get("description","")])
    m=re.search(r"\b(HMG\d+_\d+)\b",text,re.I)
    t=re.search(r"hMG-(vehicle|APOE|TREM2)-(1w|4w)-(\d+)",meta.get("title",""),re.I)
    if m and t:
        sample_map[m.group(1).upper()]={"gsm":gsm,"title":meta["title"],"code":m.group(1).upper(),
            "treatment":t.group(1).lower(),"time":t.group(2).lower(),"replicate":int(t.group(3))}
if len(sample_map)!=24:
    raise RuntimeError(f"Expected 24 mapped human-microglia samples; mapped {len(sample_map)}. Sample map: {sample_map}")

with gzip.open(counts_path,"rt",encoding="utf-8-sig",newline="") as f:
    # featureCounts first line is a command comment; second line is header.
    first=f.readline()
    header=next(csv.reader([f.readline()],delimiter="\t"))
    sample_cols={name.split("/")[-1].replace("_Aligned.sortedByCoord.out.bam",""):i for i,name in enumerate(header)}
    mapped_cols={}
    for code,meta in sample_map.items():
        matches=[(name,i) for name,i in sample_cols.items() if code.lower() in name.lower()]
        if len(matches)!=1:
            raise RuntimeError(f"Expected one matrix column for {code}; got {matches}")
        mapped_cols[code]=matches[0][1]
    if len(mapped_cols)!=24: raise RuntimeError("Not all 24 columns were mapped")
    marker_symbols={
      "ECS":["CNR1","CNR2","GPR18","GPR55","FAAH","MGLL","NAPEPLD","DAGLA","DAGLB","ABHD6","ABHD12","TRPV1","TRPV2","TRPV3","TRPV4","TRPA1","PPARA","PPARG"],
      "LYSOSOME":["MITF","TFEB","TFE3","CTSB","CTSD","CTSL","CTSS","CST7","LAMP1","LAMP2","GPNMB","CD63","NPC1","NPC2","ATP6V1A","ATP6V1B2","ATP6V0D1"],
      "MICROGLIA":["P2RY12","TMEM119","CX3CR1","AIF1","CSF1R","HEXB","C1QA","C1QB","C1QC","APOE","TREM2","SPP1","LPL","TYROBP"]
    }
    wanted={x for xs in marker_symbols.values() for x in xs}
    found={}
    all_human_counts=[]
    library={code:0.0 for code in mapped_cols}
    for row in csv.reader(f,delimiter="\t"):
        if not row or not row[0].startswith("GRCh38_"): continue
        # Accumulate human-only library sizes in the same pass.
        for code,idx in mapped_cols.items():
            library[code]+=float(row[idx])
        symbol=row[0].replace("GRCh38_","",1).upper()
        counts={code:float(row[idx]) for code,idx in mapped_cols.items()}
        all_human_counts.append((symbol,counts))
        if symbol in wanted: found[symbol]=counts

# Count normalization: library-size CPM within the human-mapped feature set.
# This is descriptive only; no inferential test is performed.
if any(v<=0 for v in library.values()): raise RuntimeError("A sample has zero human mapped counts")

# Export full human-only raw integer count matrix and sample metadata for DESeq2.
with (OUT/"human_counts_matrix.tsv").open("w",encoding="utf-8") as f:
    codes=list(sample_map)
    f.write("gene\\t"+"\\t".join(codes)+"\\n")
    for gene,counts in all_human_counts:
        f.write(gene+"\\t"+"\\t".join(str(int(counts[c])) for c in codes)+"\\n")
with (OUT/"sample_metadata.tsv").open("w",encoding="utf-8") as f:
    f.write("sample\\tGSM\\ttitle\\ttreatment\\ttime\\treplicate\\n")
    for code,meta in sample_map.items():
        f.write("\\t".join([code,meta["gsm"],meta["title"],meta["treatment"],meta["time"],str(meta["replicate"])])+"\\n")

rows=[]
for category,genes in marker_symbols.items():
  for gene in genes:
    counts=found.get(gene,{})
    row={"category":category,"gene":gene,"detected_in_matrix":bool(counts)}
    for code,meta in sample_map.items():
      c=counts.get(code,0.0)
      row[code+"_raw"]=c
      row[code+"_CPM"]=c/library[code]*1e6
    rows.append(row)
with (OUT/"human_marker_counts_CPM.csv").open("w",newline="",encoding="utf-8") as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)

comparisons=[]
for time in ["1w","4w"]:
  for treatment in ["APOE","TREM2"]:
    exp=[code for code,m in sample_map.items() if m["time"]==time and m["treatment"]==treatment.lower()]
    ctl=[code for code,m in sample_map.items() if m["time"]==time and m["treatment"]=="vehicle"]
    if len(exp)!=4 or len(ctl)!=4: raise RuntimeError(f"Expected 4 vs 4 for {treatment} {time}; got {len(exp)} vs {len(ctl)}")
    for category,genes in marker_symbols.items():
      for gene in genes:
        counts=found.get(gene,{})
        expv=[counts.get(c,0)/library[c]*1e6 for c in exp]
        ctlv=[counts.get(c,0)/library[c]*1e6 for c in ctl]
        mean_exp=statistics.mean(expv); mean_ctl=statistics.mean(ctlv)
        comparisons.append({"category":category,"gene":gene,"treatment":treatment,"time":time,
          "n_treatment":len(exp),"n_vehicle":len(ctl),"mean_CPM_treatment":mean_exp,
          "mean_CPM_vehicle":mean_ctl,"log2FC_CPM_pseudocount_0.5":math.log2((mean_exp+0.5)/(mean_ctl+0.5)),
          "interpretation":"descriptive group mean only; no p-value; not differential-expression evidence"})
with (OUT/"human_marker_group_summaries.csv").open("w",newline="",encoding="utf-8") as f:
    w=csv.DictWriter(f,fieldnames=list(comparisons[0]));w.writeheader();w.writerows(comparisons)
summary={"dataset":"GSE219284","matrix_columns":len(header),"mapped_samples":len(sample_map),
 "sample_groups":{f"{treatment}_{time}":sum(1 for m in sample_map.values() if m["treatment"]==treatment.lower() and m["time"]==time) for treatment in ["vehicle","APOE","TREM2"] for time in ["1w","4w"]},
 "human_gene_prefix":"GRCh38_","mouse_rows_excluded":True,"marker_rows":len(rows),"human_gene_rows":len(all_human_counts),
 "normalization":"per-sample CPM using total counts over GRCh38_-prefixed rows",
 "statistics":"Descriptive means and log2 fold changes only; no p-values or claims of significance.",
 "limitations":["Xenografted iPSC-derived human microglia in APP-NL-G-F mouse brain; not patient-derived AD cohort.",
 "The featureCounts matrix includes combined human and mouse alignment; only GRCh38_-prefixed rows are used.",
 "CPM and group mean contrasts are exploratory; proper DE requires a validated count model and sample metadata.",
 "Gene-level RNA counts do not measure receptor protein abundance or activity."]}
(OUT/"audit_summary.json").write_text(json.dumps(summary,indent=2),encoding="utf-8")
print("AUDIT_SUMMARY",json.dumps(summary))
print("SAMPLE_MAP",json.dumps(sample_map))
print("MARKER_SUMMARIES",json.dumps([r for r in comparisons if r["gene"] in ["CNR2","GPR18","GPR55","FAAH","MGLL","NAPEPLD","DAGLA","DAGLB","CTSB","CTSD","GPNMB","NPC1","TFEB","TFE3","MITF"]]))
print("OUTPUTS",json.dumps(["human_marker_counts_CPM.csv","human_marker_group_summaries.csv","human_counts_matrix.tsv","sample_metadata.tsv","audit_summary.json"]))
