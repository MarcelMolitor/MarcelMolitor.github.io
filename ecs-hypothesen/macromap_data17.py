from pathlib import Path
source=Path(__file__).with_name('macromap_data15.py').read_text().split('res=[]')[0]
panel={'PTGS1':'ENSG00000095303','PTGS2':'ENSG00000073756','PTGES2':'ENSG00000148334','PTGES3':'ENSG00000110958','HPGD':'ENSG00000164120','HPGDS':'ENSG00000163106','FAAH':'ENSG00000117480','TNFAIP3':'ENSG00000118503'}
source=source.replace('# Fixed comparison panel:', 'ids.update(panel)\n# Fixed comparison panel:').replace('assert len(targets)==4','assert len(targets)==len(ids)').replace('20261215','20261217')
exec(source)
names=sorted(g for g in targets if g!='CNR2'); results=[]
offset=total/1e6; alpha=.1
cs={g:[] for g in names}
for s,t in conds:
 a=idx[s,t]; b=idx['Ctrl',t]; z=np.median(np.log2(bg[:,a]/offset[a]+.1)-np.log2(bg[:,b]/offset[b]+.1),axis=0)[samples]
 E,F=offset[a][samples],offset[b][samples]
 def sc(g):return score(targets[g][a][samples],targets[g][b][samples],E,F,alpha)
 c=sc('CNR2')
 for g in names:cs[g].append(corr(c,sc(g),z))
for g in names:
 v=cs[g]; d=v[1]-v[0]-v[3]+v[2]; valid=d[1:][np.isfinite(d[1:])]; q=[.05/(2*len(names)),1-.05/(2*len(names))]
 result=dict(gene=g,correlations=[float(c[0]) for c in v],delta=float(d[0]),ci95=np.quantile(valid,[.025,.975]).tolist(),bonferroni_interval=np.quantile(valid,q).tolist(),valid=len(valid));results.append(result);print(result,flush=True)
Path(__file__).with_name('macromap_data17_results.json').write_text(json.dumps(dict(n=n,background=len(bg),conditions=conds,alpha=alpha,bootstrap=3000,seed=20261217,ids=ids,results=results,notes='Exploratory small panel; CPM, median background adjustment; fixed dispersion, resample line keys jointly. Bonferroni percentile intervals approximate; same dataset, metadata not confirmed. No pathway enrichment or causal inference.'),indent=2))
