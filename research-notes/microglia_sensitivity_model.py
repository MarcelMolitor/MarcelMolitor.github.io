"""One-at-a-time sensitivity of synthetic receptor model, not biological evidence."""
import json
import math
from microglia_time_model import simulate
from microglia_signal_model import downstream

BASE={"c1":1.,"c2":1.,"d1":.12,"d2":.06,"r1":.04,"r2":.04,"pulse":30.,"tau_ca":2.,"tau_erk":10.,"ca_interaction":.5,"erk_interaction":.3}

def metrics(params):
    p=downstream(simulate(**{k:params[k] for k in ("c1","c2","d1","d2","r1","r2","pulse")}),
                 tau_ca=params["tau_ca"],tau_erk=params["tau_erk"],
                 ca_weights=(.2,1.,params["ca_interaction"]),
                 erk_weights=(1.,.5,params["erk_interaction"]))
    out={}
    for signal in ("calcium_response","erk_response"):
        out[signal+"_peak"]=max(q[signal] for q in p)
        out[signal+"_auc"]=sum((b["time"]-a["time"])*(a[signal]+b[signal])/2 for a,b in zip(p,p[1:]))
    return out

def sensitivity(base=None,fraction=.2):
    base=dict(BASE if base is None else base)
    if set(base)!=set(BASE) or not all(math.isfinite(x) and x>0 for x in base.values()) or not 0<fraction<1:
        raise ValueError("Invalid sensitivity settings")
    baseline=metrics(base)
    if any(v==0 for v in baseline.values()):
        raise ValueError("Relative sensitivity undefined for zero baseline")
    rows=[]
    for k,v in base.items():
        low=metrics(dict(base,**{k:v*(1-fraction)}))
        high=metrics(dict(base,**{k:v*(1+fraction)}))
        rows.append({"parameter":k,"low":low,"high":high,
                     "relative_slope":{m:(high[m]-low[m])/(2*fraction*baseline[m]) for m in baseline}})
    return {"scope":"Local synthetic sensitivity, not biological importance; no parameter uncertainty or interactions estimated","fraction":fraction,"baseline":baseline,"rows":rows}

def self_test():
    r=sensitivity()
    assert len(r["rows"])==len(BASE)
    assert len({q["parameter"] for q in r["rows"]})==len(BASE)
    assert all(math.isfinite(v) for q in r["rows"] for v in q["relative_slope"].values())
    by={q["parameter"]:q["relative_slope"] for q in r["rows"]}
    assert by["tau_ca"]["erk_response_peak"]==0
    assert by["tau_erk"]["calcium_response_peak"]==0
    assert by["ca_interaction"]["erk_response_auc"]==0
    assert by["erk_interaction"]["calcium_response_auc"]==0
    assert by["c1"]["erk_response_peak"]>0
    try: sensitivity(fraction=0)
    except ValueError: pass
    else: raise AssertionError("Invalid fraction accepted")

if __name__=="__main__":
    self_test()
    print(json.dumps(sensitivity(),indent=2))
