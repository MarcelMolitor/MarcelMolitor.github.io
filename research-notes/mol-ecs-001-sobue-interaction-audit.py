import json
from scipy.stats import f
items=[('Tnf',3.072,.0950),('Cxcl10',4.150,.0551),('Psmb8',12.14,.0023),('H2d',3.957,.0605)]
out={}
for name,F,p in items:
 pp=float(f.sf(F,1,20));assert abs(pp-p)<.0002
 out[name]={'F':F,'df':[1,20],'reported_p':p,'recomputed_p':pp,'partial_eta2':F/(F+20)}
q=1
for i,k in reversed(list(enumerate(sorted(out,key=lambda k:out[k]['recomputed_p']),1))):
 q=min(q,out[k]['recomputed_p']*len(out)/i);out[k]['bh_q']=q
print(json.dumps(out,indent=2))
