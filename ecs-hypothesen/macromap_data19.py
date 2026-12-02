"""DATA-19 same-dataset sensitivity analysis; not independent replication.
Run: python macromap_data19.py MacroMap_raw_expression.txt.gz output.json
Dependencies: numpy, scipy. Source estimator: DATA-15 / DATA-18.
"""
import argparse, collections, gzip, hashlib, json, re
from pathlib import Path
import numpy as np
import scipy
from scipy.stats import rankdata

IDS={'CNR2':'ENSG00000188822','PTGES':'ENSG00000148344','GPR55':'ENSG00000135898','NFKBIA':'ENSG00000100906','PTGS2':'ENSG00000073756'}
TIMES=['6','24']
CONDS=[(s,t) for s in ['R848','sLPS'] for t in TIMES]
SEED=20261215
BOOTSTRAP=3000

def score(A,B,E,F,alpha):
 r=(A/E).sum(axis=1,keepdims=True)/(B/F).sum(axis=1,keepdims=True)
 k=r*E/F; mu=(A+B)/(1+k); ma=k*mu
 var=ma+k*k*mu+alpha*(ma*ma+k*k*mu*mu)
 return np.divide(A-k*B,np.sqrt(var),out=np.zeros_like(var),where=var>0)
def corr(a,b,z=None):
 a=rankdata(a,axis=1); b=rankdata(b,axis=1); a-=a.mean(1,keepdims=True); b-=b.mean(1,keepdims=True)
 if z is not None:
  z=rankdata(z,axis=1);z-=z.mean(1,keepdims=True); zz=(z*z).sum(1,keepdims=True)
  a-=z*np.divide((a*z).sum(1,keepdims=True),zz,out=np.zeros_like(zz),where=zz>0); b-=z*np.divide((b*z).sum(1,keepdims=True),zz,out=np.zeros_like(zz),where=zz>0)
 den=np.sqrt((a*a).sum(1)*(b*b).sum(1));return np.divide((a*b).sum(1),den,out=np.full(len(a),np.nan),where=den>0)

def load_cohort(path, stims, expected):
    with gzip.open(path,'rt') as f:
        names=f.readline().rstrip('\n').split('\t')[6:]
        if len(names)!=4698 or len(set(names))!=len(names):
            raise ValueError('Unexpected matrix header')
        groups=collections.defaultdict(list)
        for j,name in enumerate(names):
            m=re.fullmatch(r'(.+)_([^_]+)_(6|24)_([^_]+)',name)
            if m:
                groups[(m[1],m[4],m[2],m[3])].append(j)
        keys=sorted({k[:2] for k in groups if all(len(groups.get(k[:2]+(s,t),[]))==1 for s in stims+['Ctrl'] for t in TIMES)})
        if len(keys)!=expected or len({k[0] for k in keys})!=expected:
            raise ValueError('Unexpected inferred cohort size or duplicate prefix')
        selected=sorted({groups[k+(s,t)][0] for k in keys for s in stims+['Ctrl'] for t in TIMES})
        ix={j:i for i,j in enumerate(selected)}
        total=np.zeros(len(selected))
        rows=[]
        targets={}
        for line in f:
            fields=line.rstrip('\n').split('\t',6)
            ident=fields[1].split('.')[0]
            vals=np.fromstring(fields[6],sep='\t',dtype=np.int64)
            if len(vals)!=len(names) or np.any(vals<0):
                raise ValueError('Invalid count row: '+ident)
            v=vals[selected]
            total+=v
            if ident not in IDS.values() and np.mean(v>0)>=.8:
                rows.append(v.astype(np.float32))
            for gene,gid in IDS.items():
                if ident==gid:
                    if gene in targets:
                        raise ValueError('Duplicate target: '+gene)
                    targets[gene]=v
        if set(targets)!=set(IDS) or not rows or np.any(total<=0):
            raise ValueError('Missing targets, background or library totals')
    idx={c:np.array([ix[groups[k+c][0]] for k in keys]) for c in CONDS+[('Ctrl',t) for t in TIMES]}
    return keys,np.array(rows),targets,total/1e6,idx

def estimate(path, stims, expected):
    keys,bg,targets,offset,idx=load_cohort(path,stims,expected)
    n=len(keys)
    rng=np.random.default_rng(SEED)
    samples=np.vstack([np.arange(n),rng.integers(0,n,(BOOTSTRAP,n))])
    cs=[]
    for s,t in CONDS:
        a,b=idx[s,t],idx['Ctrl',t]
        z=np.median(np.log2(bg[:,a]/offset[a]+.1)-np.log2(bg[:,b]/offset[b]+.1),axis=0)[samples]
        E,F=offset[a][samples],offset[b][samples]
        with np.errstate(divide='ignore',invalid='ignore'):
            v=[score(targets[g][a][samples],targets[g][b][samples],E,F,.1) for g in ['CNR2','PTGS2']]
        # Degenerate pooled ratios are not valid bootstrap estimates.
        bad=np.zeros(len(samples),dtype=bool)
        for g in ['CNR2','PTGS2']:
            bad |= ((targets[g][b][samples]/F).sum(axis=1)<=0)
        c=corr(v[0],v[1],z)
        c[bad]=np.nan
        cs.append(c)
    d=cs[1]-cs[0]-cs[3]+cs[2]
    valid=d[1:][np.isfinite(d[1:])]
    if not np.isfinite(d[0]) or len(valid)<.95*BOOTSTRAP:
        raise ValueError('Nonfinite point estimate or excessive invalid bootstrap draws')
    result=dict(n=n,background_genes=len(bg),conditions=CONDS,correlations=[float(c[0]) for c in cs],contrast=float(d[0]),ci95=np.quantile(valid,[.025,.975]).tolist(),valid_bootstrap=len(valid),invalid_bootstrap=BOOTSTRAP-len(valid))
    return keys,result

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('matrix',type=Path)
    parser.add_argument('output',type=Path)
    args=parser.parse_args()
    if args.output.exists():
        raise FileExistsError('Refusing to overwrite existing output')
    with args.matrix.open('rb') as f:
        checksum=hashlib.file_digest(f,'sha256').hexdigest()
    a,original=estimate(args.matrix,['R848','sLPS','P3C','PIC'],138)
    b,expanded=estimate(args.matrix,['R848','sLPS'],164)
    if not set(a).issubset(b) or len(set(b)-set(a))!=26:
        raise ValueError('Unexpected cohort nesting')
    # Gate: original specification must reproduce the published DATA-18 values.
    reference=np.array([.479986,.186760,.755490])
    actual=np.array([original['contrast'],*original['ci95']])
    reproduced=bool(np.allclose(actual,reference,atol=5e-6,rtol=0) and original['background_genes']==18971 and original['valid_bootstrap']==3000)
    out=dict(analysis='DATA-19 same-dataset sensitivity',matrix_sha256=checksum,numpy=np.__version__,scipy=scipy.__version__,seed=SEED,bootstrap=BOOTSTRAP,normalization='CPM',alpha=.1,adjust=True,original=original,expanded=expanded,original_reproduced=reproduced,additional_keys=26,notes='Inferred keys, not verified donors. Cohort-dependent background selection. Nominal intervals, no multiplicity correction or independent replication. If original_reproduced is false, investigate before interpreting expanded results.')
    with args.output.open('x',encoding='utf-8') as f:
        json.dump(out,f,indent=2,allow_nan=False)
    print(json.dumps(out,indent=2,allow_nan=False))
    if not reproduced:
        raise SystemExit('Original DATA-18 reproduction failed; output retained for audit.')

if __name__=='__main__':
    main()
