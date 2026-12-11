import sys,json,hashlib,itertools
import numpy as np
import openpyxl
p=sys.argv[1]
w=openpyxl.load_workbook(p,read_only=True,data_only=True)
groups={}
for sid,g,_,s,*_ in list(w['Sample ID'].values)[1:]:
 if g.startswith('WT') or g=='CNR2 k/o':
  groups.setdefault(('KO' if g=='CNR2 k/o' else 'WT',s.split()[0]),[]).append(sid.replace('-',''))
keys=[('KO','DD'),('WT','DD'),('KO','UnD'),('WT','UnD')]
assert [len(groups[k]) for k in keys]==[6,3,5,5]
panel=['Gpr18','Npc2','Tnf','Ctsd','Ctsb','Ctsc','Lamp1','Cd63','Hexb','Nlrc5','Isg15','Ciita','Gbp2','Gbp3','Gbp5','Stat1','Irf1','Irf8','Tap1','B2m','H2-K1']
it=w['Normalized data'].iter_rows(max_col=63,values_only=True);h=next(it)
out={}
def effect(a):return float(np.array([x.mean() for x in a])@[1,-1,-1,1])
def summary(x,ref):
 return {'min':float(min(x)),'max':float(max(x)),'same_sign':sum(bool(v*ref>0) for v in x),'n':len(x)}
for r in it:
 g=r[2]
 if g not in panel:continue
 assert g not in out
 a=[np.log2(np.array([r[h.index('tpm_'+sid)] for sid in groups[k]],float)+.5) for k in keys]
 ref=effect(a)
 single=[]
 for k in range(4):
  for i in range(len(a[k])):
   b=list(a);b[k]=np.delete(b[k],i);single.append((groups[keys[k]][i],effect(b)))
 combos=[effect([np.delete(x,i) for x,i in zip(a,ii)]) for ii in itertools.product(*(range(len(x)) for x in a))]
 assert len(single)==19 and len(combos)==450
 worst=max(single,key=lambda v:abs(v[1]-ref))
 out[g]={'full':ref,'single':summary([v for _,v in single],ref),'one_per_group':summary(combos,ref),'largest_single_change':{'sample':worst[0],'effect':worst[1]}}
assert set(out)==set(panel)
print(json.dumps({'sha256':hashlib.sha256(open(p,'rb').read()).hexdigest(),'results':out},indent=2))
