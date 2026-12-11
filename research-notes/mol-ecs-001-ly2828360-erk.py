import csv, math, json
from pathlib import Path
# Published Emax summary, not individual measurements. Table 1 and 2, PMC5749492.
rows=[("mouse",5,136.2,4.1,4.1,2.5),("mouse",20,20.3,43.6,3.4,2.3),("human",5,95.7,22.1,9.1,5.8),("human",30,49.4,32.3,1.6,1.9)]
out={}
for species in ("mouse","human"):
    e,l=[r for r in rows if r[0]==species]
    gap=lambda r: r[3]-r[2]
    # Figure 3D explicitly describes mouse late CP effect as a decrease.
    out[species]={"minutes":[e[1],l[1]],"early_magnitude_gap":round(gap(e),1),"late_magnitude_gap":round(gap(l),1),"change_in_magnitude_gap":round(gap(l)-gap(e),1),"late_CP_negative_scenario":round(l[3]+l[2]-gap(e),1),"covariance_free_se_upper_bound":round(e[4]+e[5]+l[4]+l[5],1)}
assert out["mouse"]["change_in_magnitude_gap"]==155.4
assert out["human"]["change_in_magnitude_gap"]==56.5
print(json.dumps(out,indent=2))
