"""Read-only comparison of catalog SNVs against NCBI RefSNP GRCh38 placements."""
import argparse
import hashlib
import json
import re
import time
from pathlib import Path
from urllib.request import urlopen

def placements(data, rsid):
    if str(data.get("refsnp_id")) != rsid[2:]:
        raise ValueError("RefSNP identity mismatch or merged identifier")
    hits = set()
    for p in data.get("primary_snapshot_data",{}).get("placements_with_allele",[]):
        traits = p.get("placement_annot",{}).get("seq_id_traits_by_assembly",[])
        if not any(re.fullmatch(r"GRCh38(?:\.p\d+)?", t.get("assembly_name","")) and t.get("is_top_level") and t.get("is_chromosome") for t in traits):
            continue
        seq = p.get("seq_id","")
        m = re.fullmatch(r"NC_0000(\d{2})\.\d+",seq)
        if not m or not 1 <= int(m[1]) <= 24:
            continue
        chrom = {23:"X",24:"Y"}.get(int(m[1]),str(int(m[1])))
        for a in p.get("alleles",[]):
            s = a.get("allele",{}).get("spdi",{})
            ref,alt,pos = s.get("deleted_sequence"),s.get("inserted_sequence"),s.get("position")
            if s.get("seq_id")==seq and ref in tuple("ACGT") and alt in tuple("ACGT") and ref!=alt and type(pos) is int and pos>=0:
                hits.add((chrom,pos+1,ref,alt,seq))
    return sorted(hits)

def compare(v, hits):
    if not hits:
        return "no_supported_snv_placement"
    if v.get("assembly")!="GRCh38" or not all(v.get(k) for k in ("chromosome","position_1_based","reference","alternate")):
        return "catalog_reference_incomplete"
    target=(str(v["chromosome"]),v["position_1_based"],v["reference"],v["alternate"])
    return "match" if any(h[:4]==target for h in hits) else "discordant"

def analyze(catalog, cache, retrieve=False):
    data=json.loads(catalog.read_bytes())
    if data.get("protocol")!="BIO-005-v1":
        raise ValueError("Unexpected catalog protocol")
    cache.mkdir(parents=True,exist_ok=True)
    records=[]
    for v in data["variants"]+data.get("pending_non_rsid_variants",[]):
        rs=v.get("rsid","")
        row={"gene":v["gene"],"identifier":rs or v.get("clinvar")}
        if not re.fullmatch(r"rs[0-9]+",rs):
            row["status"]="clinvar_only_not_checked"
            records.append(row)
            continue
        url="https://api.ncbi.nlm.nih.gov/variation/v0/refsnp/"+rs[2:]
        path=cache/(rs+".json")
        row["source"]=url
        try:
            if retrieve:
                time.sleep(1.1)
                with urlopen(url,timeout=30) as response:
                    raw=response.read(50_000_001)
                if len(raw)>50_000_000:
                    raise ValueError("Response too large")
                path.write_bytes(raw)
            raw=path.read_bytes()
            row["sha256"]=hashlib.sha256(raw).hexdigest()
            hits=placements(json.loads(raw),rs)
            row["placements"]=[dict(zip(("chromosome","position_1_based","reference","alternate","refseq"),h)) for h in hits]
            row["status"]=compare(v,hits)
        except (OSError,ValueError,TypeError,KeyError) as e:
            row["status"]="retrieval_or_parse_error"
            row["error"]=str(e)
        records.append(row)
    return {"protocol":"BIO-005-refsnp-audit-v1","records":records,"limitations":"SNVs on GRCh38 chromosomes only. No automatic catalog changes, gene assignment verification, clinical interpretation or ClinVar-only lookup."}

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("catalog",type=Path)
    p.add_argument("cache",type=Path)
    p.add_argument("--fetch",action="store_true")
    args=p.parse_args()
    report=analyze(args.catalog,args.cache,args.fetch)
    print(json.dumps(report,indent=2))
    raise SystemExit(any(r["status"] in ("discordant","retrieval_or_parse_error") for r in report["records"]))
