import argparse, hashlib
import numpy as np
import pandas as pd
from scipy.stats import t
from statsmodels.stats.multitest import multipletests

parser = argparse.ArgumentParser()
parser.add_argument("csv")
args = parser.parse_args()
d = pd.read_csv(args.csv)
assert len(d) == 15936 and d.SYMBOL.is_unique
r = d[["corrected_r","lognorm_r"]].to_numpy()
assert np.isfinite(r).all() and (abs(r) <= 1).all()
p = 2*t.sf(abs(r)*np.sqrt(18/np.maximum(1-r*r,1e-15)),18)
joint = multipletests(p.ravel(),method="fdr_bh")[1].reshape(p.shape)
separate = np.column_stack([multipletests(p[:,i],method="fdr_bh")[1] for i in range(2)])
archived = d[["corrected_q","lognorm_q"]].to_numpy()
print("SHA256", hashlib.sha256(open(args.csv,"rb").read()).hexdigest())
for name,q in [("joint",joint),("separate",separate)]:
    print(name, "max error", np.max(abs(q-archived)), "matches", np.isclose(q,archived,rtol=0,atol=1e-10).sum(), "counts", (q<.05).sum(0), "both", d.SYMBOL[(q<.05).all(1)].tolist())
assert np.allclose(joint,archived,rtol=0,atol=1e-10)
