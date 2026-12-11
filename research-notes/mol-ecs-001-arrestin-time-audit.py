"""Sensitivity audit only; approximate figure descriptions, not raw data."""
import itertools,json
# Figure 2D, approximate point values from PDF graphical description.
# 15-minute values both described as ~1.5–1.6, use midpoint.
values=(1.5,1.0,1.55,1.55) # control5, KD5, control15, KD15
def contrast(v): return v[0]-v[1]-v[2]+v[3]
out=[]
for e in (0,.05,.10,.125,.15,.20):
    cs=[contrast(tuple(x+d for x,d in zip(values,ds))) for ds in itertools.product((-e,e),repeat=4)]
    lower,upper=round(min(cs),4),round(max(cs),4)
    out.append(dict(read_error=e,lower=lower,upper=upper,strict_positive=lower>0))
assert out[2]["lower"]==.1 and out[3]["lower"]==0
print(json.dumps({"nominal_contrast":round(contrast(values),3),"sensitivity":out,"data_type":"approximate visual-summary values, not individual data"},indent=2))
