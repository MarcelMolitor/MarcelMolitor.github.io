"""Exploratory comparison of group median TPM and marker trajectories."""
import csv,gzip,hashlib,json,sys
from pathlib import Path
from statistics import median
from scipy.stats import spearmanr
p=Path(sys.argv[1])
groups={"iMG":[f"human_iMG{i}" for i in range(1,7)],"oMG":[f"human_oMG{i}" for i in range(1,7)]}
for suffix,n in [("P7",3),("P12",4),("3week",3),("8week",3)]:
    groups["xMG_"+suffix]=[f"human_xMG{i}_{suffix}" for i in range(1,n+1)]
genes=['GPR55','CNR2','P2RY12','TMEM119','SALL1','CX3CR1','AIF1']
with gzip.open(p,'rt') as f:
    r=csv.reader(f,delimiter='\t');h=next(r)
    rows={g:[] for g in genes}
    for row in r:
        if row[7] in rows: rows[row[7]].append(row)
assert all(len(v)==1 for v in rows.values())
out={'scope':'Post hoc group summaries; descriptive Spearman correlations across four xenograft time-group medians only; no inference or paired longitudinal samples.','sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'median_tpm':{},'xenograft_group_rank_associations':{}}
for g in genes:
    vals={n:float(rows[g][0][h.index(n)]) for names in groups.values() for n in names}
    out['median_tpm'][g]={k:median(vals[n] for n in names) for k,names in groups.items()}
time=list(groups)[2:]
for g in genes:
    y=[out['median_tpm'][g][t] for t in time]
    out['xenograft_group_rank_associations'][g]={'vs_ordered_time':float(spearmanr(range(4),y).statistic),'vs_GPR55':float(spearmanr([out['median_tpm']['GPR55'][t] for t in time],y).statistic)}
print(json.dumps(out,indent=2,allow_nan=False))
