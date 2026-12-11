import gzip,csv,sys,json,hashlib,collections,math,statistics
norm,soft=sys.argv[1:]
meta={}; cur=None
with gzip.open(soft,'rt') as f:
 for l in f:
  if l.startswith('^SAMPLE = '):cur={}
  if cur is None:continue
  if l.startswith('!Sample_title = '):
   cur['id']=l.split(' = ',1)[1].strip().split('_')[0];meta[cur['id']]=cur
  if l.startswith('!Sample_characteristics_ch1 = '):
   k,v=l.split(' = ',1)[1].strip().split(': ',1);cur[k]=v
with gzip.open(norm,'rt') as f:
 reader=csv.DictReader(f,delimiter='\t'); rows=[r for r in reader if r['SYMBOL']=='Cnr2']
assert len(rows)==1
r=rows[0]; assert all(s in r for s in meta)
groups=collections.defaultdict(list)
for sid,m in meta.items():groups[(m['genotype'],m['agent'])].append((sid,float(r[sid])))
out={}
for agent in ('none','LPS_IFNg','CpG','Poly_IC'):
 wt=groups['WT',agent];ko=groups['CB2-/-',agent]
 a=statistics.mean(x[1] for x in wt);b=statistics.mean(x[1] for x in ko)
 out[agent]={'WT':wt,'KO':ko,'WT_mean':a,'KO_mean':b,'ratio':b/a,'log2_ratio':math.log2((b+.5)/(a+.5))}
print(json.dumps({'sha256':{x:hashlib.sha256(open(x,'rb').read()).hexdigest() for x in (norm,soft)},'feature':r['GENEID'],'groups':out},indent=2))
