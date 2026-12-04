"""Technical pilot for 10x H5 matrices; not microglia-specific or donor inference."""
import argparse
import hashlib
import json
from pathlib import Path
import h5py
import numpy as np
from scipy.sparse import csc_matrix

def inspect(path):
    digest = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            digest.update(chunk)
    with h5py.File(path, "r") as f:
        m = f["matrix"]
        features = m["features"]
        names = features["name"].asstr()[:]
        ids = features["id"].asstr()[:]
        types = features["feature_type"].asstr()[:]
        shape = tuple(map(int, m["shape"][:]))
        counts = m["data"][:]
        if np.any(counts < 0) or not np.all(np.isfinite(counts)) or not np.all(counts == np.floor(counts)):
            raise ValueError("Expected nonnegative integer UMI counts")
        matrix = csc_matrix((counts.astype(np.int64), m["indices"][:], m["indptr"][:]), shape=shape)
        matrix.check_format(full_check=True)
        matrix.sum_duplicates()
        gene = types == "Gene Expression"
        if not gene.any():
            raise ValueError("No Gene Expression features")
        totals = np.asarray(matrix[gene].sum(axis=0)).ravel()
        eligible = totals >= 1000
        denominator = int(totals[eligible].sum())
        result = {"file": Path(path).name, "sha256": digest.hexdigest(), "barcodes": shape[1], "eligible_barcodes": int(eligible.sum()), "total_eligible_gene_umis": denominator, "targets": {}, "scope": "all eligible barcodes; cell type and donor identity unverified"}
        vectors = {}
        for target in ("GPR55", "CNR1", "CNR2"):
            rows = np.flatnonzero(gene & (names == target))
            if len(rows) != 1:
                result["targets"][target] = {"status": "missing" if len(rows) == 0 else "ambiguous", "feature_ids": ids[rows].tolist()}
                continue
            v = np.asarray(matrix[rows].sum(axis=0)).ravel()[eligible]
            vectors[target] = v
            result["targets"][target] = {"status": "observed_feature", "feature_id": str(ids[rows[0]]), "umis": int(v.sum()), "positive_barcodes": int((v > 0).sum()), "detection_fraction": float((v > 0).mean()) if len(v) else None, "aggregate_cpm": float(v.sum() * 1e6 / denominator) if denominator else None}
        result["gpr55_cnr2_double_detection"] = int(((vectors["GPR55"] > 0) & (vectors["CNR2"] > 0)).sum()) if "GPR55" in vectors and "CNR2" in vectors else None
        return result

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+")
    args = parser.parse_args()
    print(json.dumps([inspect(p) for p in args.files], indent=2, allow_nan=False))
