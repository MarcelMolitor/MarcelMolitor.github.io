"""Frozen descriptive endpoints for prospective GSE204702 validation.
No file loading or annotation inference: caller must verify reader order and QC.
"""
import numpy as np

def endpoints(total, targets, micro, top, labels):
    total=np.asarray(total)
    micro=np.asarray(micro,dtype=bool)
    top=np.asarray(top,dtype=bool)
    labels=np.asarray(labels)
    if total.ndim!=1 or any(a.shape!=total.shape for a in (micro,top,labels)):
        raise ValueError("Inconsistent column alignment")
    if np.any(micro & ~top) or np.any(labels[micro]==""):
        raise ValueError("Invalid annotation subset")
    if set(targets)!={"GPR55","CNR1","CNR2"}:
        raise ValueError("Missing or unexpected target")
    vectors={k:np.asarray(v) for k,v in targets.items()}
    for v in [total,*vectors.values()]:
        if v.shape!=total.shape or not np.all(np.isfinite(v)) or np.any(v<0) or np.any(v!=np.floor(v)):
            raise ValueError("Invalid UMI vector")
    if any(np.any(v>total) for v in vectors.values()):
        raise ValueError("Target counts exceed total")
    groups={"microglia":micro,"other_annotated":top&~micro}
    for label in sorted(set(labels[micro])):
        groups["microglia_csv:"+str(label)]=micro&(labels==label)
    rows=[]
    for threshold in (0,1000,2000):
        for group,base in groups.items():
            mask=base&(total>=threshold)
            n=int(mask.sum())
            denom=int(total[mask].sum())
            row={"threshold":threshold,"group":group,"eligible":n,"total_gene_umis":denom,"targets":{}}
            for name,v in vectors.items():
                positive=int((v[mask]>0).sum())
                count=int(v[mask].sum())
                row["targets"][name]={"positive":positive,"umis":count,"fraction":positive/n if n else None,"cpm":count*1e6/denom if denom else None}
            row["both_GPR55_CNR2"]=int((mask&(vectors["GPR55"]>0)&(vectors["CNR2"]>0)).sum())
            rows.append(row)
    primary={r["group"]:r for r in rows if r["threshold"]==1000 and r["group"] in ("microglia","other_annotated")}
    m,o=primary["microglia"],primary["other_annotated"]
    eligible=min(m["eligible"],o["eligible"])>=20
    diff=100*(o["targets"]["GPR55"]["fraction"]-m["targets"]["GPR55"]["fraction"]) if eligible else None
    return {"primary_eligible":eligible,"primary_difference_pp":diff,"rows":rows}
