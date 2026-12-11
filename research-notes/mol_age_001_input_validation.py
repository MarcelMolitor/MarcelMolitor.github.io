"""Input contract only; no biological outcome analysis."""
import numpy as np
import re
PANEL=tuple("ENSMUSG000000"+i for i in ("44288","62585","35735","39206","44968","34171","33174","25277","32046"))
def validate(counts, genes, sample_ids, metadata):
    x=np.asarray(counts)
    if x.ndim!=2 or x.shape!=(len(sample_ids),len(genes)):
        raise ValueError("matrix shape")
    if x.dtype.kind not in "iuf" or not np.isfinite(x).all() or (x<0).any() or (x!=np.floor(x)).any():
        raise ValueError("nonnegative integer counts required")
    if len(set(sample_ids))!=len(sample_ids) or any(not isinstance(s,str) or not s.strip() for s in sample_ids):
        raise ValueError("sample identity")
    if [m["sample_id"] for m in metadata]!=list(sample_ids):
        raise ValueError("metadata order")
    donors=[m["donor_id"] for m in metadata]
    if len(set(donors))!=len(donors) or any(not isinstance(s,str) or not s.strip() for s in donors):
        raise ValueError("donor identity")
    if any(type(m["age_group"]) is not int or m["age_group"] not in (0,1) for m in metadata):
        raise ValueError("binary age labels")
    if {m["age_group"] for m in metadata}!={0,1}:
        raise ValueError("both age groups required")
    if any(m["sex"] not in ("F","M") for m in metadata):
        raise ValueError("sex encoding")
    if any(not isinstance(g,str) or not re.fullmatch(r"ENSMUSG[0-9]{11}(?:\.[0-9]+)?|ERCC-[0-9]+",g) for g in genes):
        raise ValueError("gene identifier")
    if len(set(genes))!=len(genes):
        raise ValueError("duplicate feature")
    keep=[i for i,g in enumerate(genes) if not g.startswith("ERCC-")]
    ids=[genes[i].split(".")[0] for i in keep]
    if len(set(ids))!=len(ids):raise ValueError("duplicate base gene identifier")
    if not set(PANEL)<=set(ids):raise ValueError("missing target gene")
    bio=x[:,keep].astype(float)
    if not np.isfinite(bio.sum(axis=1)).all() or (bio.sum(axis=1)<=0).any():raise ValueError("empty biological library")
    return bio,ids
if __name__=="__main__":
    import json,copy
    genes=list(PANEL)+["ERCC-00001"]
    samples=["S1","S2","S3","S4"]
    meta=[{"sample_id":s,"donor_id":"D"+s[1:],"age_group":i//2,"sex":"F" if i%2 else "M"} for i,s in enumerate(samples)]
    x=np.ones((4,10),dtype=int)
    bio,ids=validate(x,genes,samples,meta)
    assert bio.shape==(4,9) and bio.sum()==36 and ids==list(PANEL)
    tests=["valid input and ERCC exclusion"]
    def reject(name,expected,mutate):
        a,b,c,d=x.astype(float),genes.copy(),samples.copy(),copy.deepcopy(meta)
        mutate(a,b,c,d)
        try:validate(a,b,c,d)
        except ValueError as e:
            assert expected in str(e),(name,str(e))
            tests.append(name)
        else:raise AssertionError(name)
    reject("fractional count","integer counts",lambda a,b,c,d:a.__setitem__((0,0),.5))
    reject("negative count","integer counts",lambda a,b,c,d:a.__setitem__((0,0),-1))
    reject("nonfinite count","integer counts",lambda a,b,c,d:a.__setitem__((0,0),np.nan))
    reject("duplicate donor","donor identity",lambda a,b,c,d:d[1].update(donor_id="D1"))
    reject("misordered metadata","metadata order",lambda a,b,c,d:d.reverse())
    reject("fractional label","binary age labels",lambda a,b,c,d:d[0].update(age_group=.5))
    reject("missing target","missing target gene",lambda a,b,c,d:b.__setitem__(0,"ENSMUSG00000000001"))
    reject("duplicate gene versions","duplicate base gene",lambda a,b,c,d:b.__setitem__(1,b[0]+".2"))
    reject("empty biological library","empty biological library",lambda a,b,c,d:a.__setitem__((0,slice(0,9)),0))
    print(json.dumps({"synthetic_only":True,"tests_passed":len(tests),"tests":tests,"limitation":"Input validation only; no batch inference, model fitting or biological evidence."},indent=2))
