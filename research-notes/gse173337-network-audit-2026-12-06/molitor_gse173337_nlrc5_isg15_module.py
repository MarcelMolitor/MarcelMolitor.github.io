#!/usr/bin/env python3
"""Exploratory GSE173337 NLRC5/ISG15 module analysis.
Usage: python molitor_gse173337_nlrc5_isg15_module.py GSE173337_norm_count.txt.gz GSE173337_sample_manifest.csv
Requires pandas, numpy, statsmodels.
"""
import sys
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from statsmodels.stats.multitest import multipletests

if len(sys.argv) != 3:
    raise SystemExit(__doc__)
matrix_path, manifest_path = sys.argv[1:]
matrix = pd.read_csv(matrix_path, sep="\t", compression="infer")
manifest = pd.read_csv(manifest_path)
genes = ["Nlrc5","Isg15","Gpr18","Ctsd","Ctsb","Ctsc","Lamp1","Cd63","Hexb","Npc2","Ciita","Gbp2","Gbp3","Gbp5","Stat1","Irf1","Irf8","Tap1","B2m","H2-K1"]
rows = []
for gene in genes:
    hit = matrix[matrix["SYMBOL"].astype(str).str.lower() == gene.lower()]
    if hit.empty:
        continue
    row = hit.iloc[0]
    for _, sample in manifest.iterrows():
        sample_id = str(sample["matrix_id"])
        rows.append({"gene": gene, "sample": sample_id, "genotype": sample["genotype"],
                     "agent": sample["agent"], "strain": sample["strain"],
                     "log2_norm_count": np.log2(float(row[sample_id]) + 1.0)})
data = pd.DataFrame(rows)
data = data[data["agent"].isin(["none", "LPS_IFNg"])].copy()

def fit_panel(frame, label):
    results = []
    for gene in genes:
        x = frame[frame["gene"] == gene].copy()
        if x.empty:
            continue
        x["ko"] = (x["genotype"] == "CB2-/-").astype(int)
        x["stim"] = (x["agent"] == "LPS_IFNg").astype(int)
        model = smf.ols("log2_norm_count ~ ko * stim", data=x).fit()
        term = "ko:stim"
        low, high = model.conf_int().loc[term]
        results.append({"gene": gene, "subset": label, "n": len(x),
                        "interaction_log2": model.params[term], "ci_low": low,
                        "ci_high": high, "p": model.pvalues[term]})
    out = pd.DataFrame(results)
    out["q_bh"] = multipletests(out["p"], method="fdr_bh")[1]
    return out

all_samples = fit_panel(data, "all_WT_unstim_n6")
balanced = data[~data["sample"].isin(["2186", "2187", "2188"])]
balanced = fit_panel(balanced, "balanced_n3_per_group")
result = all_samples.merge(balanced, on="gene", suffixes=("_all", "_balanced"))
result.to_csv("MOLITOR_GSE173337_NLRC5_ISG15_interactions.csv", index=False)
print(result[["gene","interaction_log2_all","p_all","q_bh_all",
              "interaction_log2_balanced","p_balanced","q_bh_balanced"]].to_string(index=False))
