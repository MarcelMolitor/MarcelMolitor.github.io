import sys,openpyxl,collections,json,hashlib,statistics
p=sys.argv[1];w=openpyxl.load_workbook(p,read_only=True,data_only=True)
groups=collections.defaultdict(list)
for sid,g,_,s,*_ in list(w['Sample ID'].values)[1:]:
 label='WT' if g.startswith('WT') else g.split()[0]
 groups[(label,s.split()[0])].append(sid.replace('-',''))
it=w['Normalized data'].iter_rows(max_col=93,values_only=True);h=next(it);out={}
for r in it:
 if r[2] not in ('Cnr1','Cnr2'):continue
 gene=r[2];assert gene not in out
 out[gene]={}
 for field in ('tpm','fpkm','read_count'):
  d={}
  for (g,s),ids in groups.items():
   v=[float(r[h.index(field+'_'+i)]) for i in ids]
   d[g+'_'+s]={'n':len(v),'values':v,'mean':statistics.mean(v),'positive':sum(x>0 for x in v)}
  for g in ('CNR1','CNR2'):
   for s in ('DD','UnD'):
    d[g+'_'+s]['ratio_to_WT']=d[g+'_'+s]['mean']/d['WT_'+s]['mean']
  out[gene][field]=d
 if len(out)==2:break
assert len(out)==2
print(json.dumps({'sha256':hashlib.sha256(open(p,'rb').read()).hexdigest(),'results':out},indent=2))
