import numpy as np
import pandas as pd
from pathlib import Path
from scipy.stats import t
from statsmodels.stats.multitest import multipletests

# Recomputes GPR18–NLRC5 partial correlations from the local GSE173337 matrices.
# Corrected inference uses df = n - rank(full nuisance design) - 2,
# where the full nuisance design contains genotype×stimulus cell fixed effects
# plus the selected covariates. This avoids the previous off-by-one df error.

p = Path(__file__).parent
norm = pd.read_csv(p / "GSE173337_norm_count.txt.gz", sep="\t").set_index("GENEID")
corrected = pd.read_csv(p / "GSE173337_batch_corrected.txt.gz", index_col=0)
manifest = pd.read_csv(p / "GSE173337_sample_manifest.csv", dtype={"matrix_id": str})
cols = manifest.matrix_id.tolist()
go = pd.read_csv(p / "MOLITOR_GO0034340.csv")
ids = go.loc[~go.SYMBOL.isin(["Nlrc5", "Gpr18", "Gpr65"]), "GENEID"].tolist()
assert len(ids) == 77, f"Expected 77 IFN proxy genes, got {len(ids)}"

gene_rows = {}
for symbol in ["Gpr18", "Nlrc5", "Gpr65"]:
    ix = norm.index[(norm.SYMBOL == symbol) & (norm.GENETYPE == "protein_coding")]
    assert len(ix) == 1, f"Expected unique protein-coding row for {symbol}"
    gene_rows[symbol] = ix[0]

results = []
for matrix_name, matrix in [
    ("corrected", corrected[cols]),
    ("lognorm", np.log2(norm[cols] + 1)),
]:
    def calculate(keep, adjustment):
        z = matrix.loc[ids + [gene_rows["Gpr18"], gene_rows["Nlrc5"], gene_rows["Gpr65"]], cols].to_numpy(float)[:, keep]
        meta = manifest.iloc[np.flatnonzero(keep)].copy()
        cell = meta["genotype"].astype(str) + "::" + meta["agent"].astype(str)
        cell_design = pd.get_dummies(cell, drop_first=False, dtype=float).to_numpy()
        for indices in meta.groupby(["genotype", "agent"], sort=False).indices.values():
            z[:, indices] -= z[:, indices].mean(axis=1, keepdims=True)
        sd = z.std(axis=1)
        if np.any(sd == 0):
            raise ValueError("A target/proxy has zero variance after within-cell centering")
        z /= sd[:, None]
        gpr18, nlrc5, gpr65 = z[-3:]
        ifn_proxy = z[:-3].mean(axis=0)
        covariates = [ifn_proxy, gpr65]
        D = np.column_stack([covariates[i] for i in adjustment]) if adjustment else np.empty((len(gpr18), 0))
        nuisance = np.column_stack([cell_design, D])
        nuisance_rank = np.linalg.matrix_rank(nuisance)
        if D.shape[1]:
            gpr18 = gpr18 - D @ np.linalg.lstsq(D, gpr18, rcond=None)[0]
            nlrc5 = nlrc5 - D @ np.linalg.lstsq(D, nlrc5, rcond=None)[0]
        r = np.corrcoef(gpr18, nlrc5)[0, 1]
        df = len(gpr18) - nuisance_rank - 2
        if df <= 0 or not np.isfinite(r) or abs(r) >= 1:
            raise ValueError(f"Invalid partial-correlation inference: r={r}, df={df}")
        statistic = abs(r) * np.sqrt(df / (1 - r * r))
        pvalue = 2 * t.sf(statistic, df)
        return r, pvalue, df, nuisance_rank

    specifications = [
        ("group_only", []),
        ("IFN_without_NLRC5", [0]),
        ("GPR65", [1]),
        ("IFN_and_GPR65", [0, 1]),
    ]
    for label, adjustment in specifications:
        keep = np.ones(len(cols), dtype=bool)
        r, pvalue, df, rank = calculate(keep, adjustment)
        loo = []
        for i in range(len(cols)):
            subset = keep.copy()
            subset[i] = False
            loo.append(calculate(subset, adjustment)[0])
        results.append({
            "matrix": matrix_name,
            "adjustment": label,
            "r": r,
            "p": pvalue,
            "df": df,
            "nuisance_rank": rank,
            "loo_min": min(loo),
            "loo_max": max(loo),
        })

out = pd.DataFrame(results)
out["q_BH_8"] = multipletests(out.p, method="fdr_bh")[1]
out.to_csv(p / "MOLITOR_GPR18_NLRC5_partial_corrected.csv", index=False)
print(out.to_string(index=False))
