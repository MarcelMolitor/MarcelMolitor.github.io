#!/usr/bin/env python3
"""Reproduce the GSE90046 GPR18/Nlrc5/Aars1 QC sensitivity audit.

Input: GEO GSE90046_RAW.tar (21 per-sample gzipped NCBI Gene-ID count tables).
The GEO sample metadata are encoded from the sample labels: A=LPS+IFNg,
C=vehicle, L=LPS; suffix 32/34/39/43=KO and 33/35/44=WT. This is the
six-cell primary design. Repeated suffixes are not assumed to be paired;
suffix-block models are exploratory only.

QC covariates: log10 raw library total and detected-gene count. PCs use the
top 2,000 residual-variance genes after removing six-cell and QC effects,
excluding Gpr18/Nlrc5/Aars1. At n=21, at most two PCs are used. Approximate
partial-r t tests; BH within each two-target model and across all 12 tests.
"""
import argparse, gzip, io, os, tarfile
import numpy as np
import pandas as pd
from scipy.stats import t as tdist
from sklearn.decomposition import PCA
from statsmodels.stats.multitest import multipletests

GENE_IDS = {'Gpr18':110168, 'Nlrc5':434341, 'Aars1':234734}
GENOTYPE = {'32':'KO','33':'WT','34':'KO','35':'WT','39':'KO','43':'KO','44':'WT'}
TREATMENT = {'A':'LPS_IFNg','C':'Vehicle','L':'LPS'}

def load_tar(path):
    samples, series = [], []
    with tarfile.open(path, 'r:*') as tf:
        members = [m for m in tf.getmembers() if m.isfile() and m.name.endswith('_counts.txt.gz')]
        for m in sorted(members, key=lambda x:x.name):
            name = os.path.basename(m.name)
            sample = name.split('_')[1]
            raw = tf.extractfile(m).read()
            d = pd.read_csv(io.BytesIO(gzip.decompress(raw)), sep='\t')
            if d.shape[1] != 2 or d.columns[0] != 'NCBI':
                raise ValueError(f'Unexpected table structure: {name}')
            d['NCBI'] = pd.to_numeric(d['NCBI'], errors='coerce')
            d = d.dropna(subset=['NCBI'])
            d['NCBI'] = d['NCBI'].astype(int)
            d[sample] = pd.to_numeric(d.iloc[:,1], errors='raise')
            series.append(d[['NCBI',sample]].set_index('NCBI')[sample])
            samples.append(sample)
    if len(samples) != 21 or len(set(samples)) != 21:
        raise ValueError(f'Expected 21 unique samples, got {len(samples)}')
    counts = pd.concat(series, axis=1).fillna(0)
    counts = counts.groupby(level=0).sum().astype(float)
    counts.columns = samples
    return counts

def metadata_for(samples, counts):
    m = pd.DataFrame({'sample':samples})
    m['treatment'] = m['sample'].str[0].map(TREATMENT)
    m['suffix'] = m['sample'].str[1:]
    m['genotype'] = m['suffix'].map(GENOTYPE)
    if m[['treatment','genotype']].isna().any().any():
        raise ValueError('Unknown sample metadata label')
    m['cell'] = m['genotype'] + '_' + m['treatment']
    m['library_size'] = counts.sum(axis=0).reindex(m['sample']).values
    m['detected_genes'] = (counts>0).sum(axis=0).reindex(m['sample']).values
    return m.set_index('sample')

def dummies(df, cols):
    d = pd.get_dummies(df[cols].astype(str), drop_first=True, dtype=float)
    return np.column_stack([np.ones(len(df)), d.values])

def residualize(y, X):
    X = np.asarray(X,float); y = np.asarray(y,float)
    return y - X @ np.linalg.lstsq(X,y,rcond=None)[0]

def model_results(name, X, expr, meta):
    rank = np.linalg.matrix_rank(X); df = len(meta)-rank-1
    resid = {g:residualize(expr[g].values,X) for g in expr.columns}
    rows = []
    for target in ['Nlrc5','Aars1']:
        r = float(np.corrcoef(resid['Gpr18'],resid[target])[0,1])
        p = float(2*tdist.sf(abs(r)*np.sqrt(df/max(1-r*r,1e-15)),df))
        rows.append({'model':name,'target':target,'n':len(meta),'rank':rank,'df':df,'r':r,'p':p})
    q = multipletests([r['p'] for r in rows],method='fdr_bh')[1]
    for row,qq in zip(rows,q): row['q_pair'] = float(qq)
    return rows,resid

def analyze(counts):
    samples = list(counts.columns); meta = metadata_for(samples,counts)
    for g,gid in GENE_IDS.items():
        if gid not in counts.index: raise ValueError(f'Missing target NCBI Gene ID {gid} ({g})')
        meta[g+'_counts'] = counts.loc[gid].reindex(meta.index).values
    lib = counts.sum(axis=0).reindex(meta.index)
    logcpm = np.log2(counts.div(lib,axis=1)*1e6+1)
    expr = logcpm.loc[list(GENE_IDS.values())].T.copy(); expr.columns = list(GENE_IDS)
    cellX = dummies(meta.reset_index(),['cell'])
    qc = meta[['library_size','detected_genes']].copy()
    qc['log_library'] = np.log10(qc.pop('library_size'))
    qc = (qc-qc.mean())/qc.std(ddof=0)
    Xqc = np.column_stack([cellX,qc.values])
    outputs = []
    for name,X in [('six_cell',cellX),('six_cell_plus_QC',Xqc)]:
        rows,_ = model_results(name,X,expr,meta); outputs += rows
    gene_mat = logcpm.drop(index=list(GENE_IDS.values()),errors='ignore')
    Y = gene_mat.T.values
    Yres = Y - Xqc @ np.linalg.lstsq(Xqc,Y,rcond=None)[0]
    idx = np.argsort(Yres.var(axis=0))[-min(2000,Yres.shape[1]):]
    Ysel = Yres[:,idx]
    sd = Ysel.std(axis=0,ddof=0)
    Yz = Ysel/np.where(sd==0,1,sd)
    pca = PCA(n_components=2,svd_solver='full')
    pcs = pca.fit_transform(Yz)
    for name,X in [('six_cell_QC_PC1',np.column_stack([Xqc,pcs[:,[0]]])),
                   ('six_cell_QC_PC1_PC2',np.column_stack([Xqc,pcs[:,:2]]))]:
        rows,_ = model_results(name,X,expr,meta); outputs += rows
    blockX = dummies(meta.reset_index(),['suffix','treatment'])
    rows,_ = model_results('suffix_block_plus_treatment',blockX,expr,meta); outputs += rows
    rows,_ = model_results('suffix_block_treatment_plus_QC',np.column_stack([blockX,qc.values]),expr,meta); outputs += rows
    result = pd.DataFrame(outputs)
    result['q_all_12'] = multipletests(result['p'],method='fdr_bh')[1]
    return result,meta,pca.explained_variance_ratio_

if __name__ == '__main__':
    ap=argparse.ArgumentParser(); ap.add_argument('tar'); ap.add_argument('--prefix',default='MOLITOR_GSE90046')
    a=ap.parse_args(); counts=load_tar(a.tar); result,meta,variance=analyze(counts)
    result.to_csv(a.prefix+'_quality_sensitivity.csv',index=False)
    meta.reset_index().to_csv(a.prefix+'_sample_QC.csv',index=False)
    print(result.to_string(index=False)); print('PC variance explained:',variance)
