#!/usr/bin/env python3
"""Check provisional batch/hash aggregates. Passing does not establish animal identity."""
import argparse
import json
import math
from collections import Counter

def audit(data):
    groups = data.get("microglia_groups")
    if not isinstance(groups, dict) or not groups:
        raise ValueError("Missing or empty microglia_groups")
    errors = []
    ages, batches = [], Counter()
    cells = 0
    identities = set()
    panel = set("Cnr1 Cnr2 Gpr55 Gpr18 Dagla Daglb Napepld Faah Mgll Abhd6 Abhd12 Trem2 P2ry12 Aif1 Tmem119".split())
    for name, g in groups.items():
        try:
            age = float(g["age"])
            n = g["cells"]
            lib = g["library_total"]
            batch, tag = g["batch"], g["hash"]
            if not isinstance(batch, str) or not isinstance(tag, str) or not batch.strip() or not tag.strip():
                raise ValueError("Ambiguous group identity")
            identity = (batch, tag)
            if identity in identities:
                raise ValueError("Duplicate batch/hash identity")
            identities.add(identity)
            if not math.isfinite(age) or age <= 0 or not isinstance(n, int) or n <= 0 or not math.isfinite(lib) or lib <= 0:
                raise ValueError("Invalid age, cell count or library size")
            counts, detected = g["gene_counts"], g["detected_cells"]
            if set(counts) != panel or set(detected) != panel:
                raise ValueError("Missing or unexpected genes")
            if sum(counts.values()) > lib:
                raise ValueError("Panel counts exceed total library counts")
            for gene in panel:
                c, d = counts[gene], detected[gene]
                if not all(math.isfinite(v) and v >= 0 and v == int(v) for v in (c,d)) or d > n or d > c or c > lib or (c > 0) != (d > 0):
                    raise ValueError("Inconsistent counts: " + gene)
            cells += n
            ages.append(age)
            batches[batch] += 1
        except (KeyError, TypeError, ValueError, OverflowError) as exc:
            errors.append(f"{name}: {exc}")
    excluded = data.get("excluded_microglia")
    if not isinstance(excluded,int) or excluded < 0 or cells + excluded != 3844:
        errors.append("Microglia accounting differs from original audit")
    if len(groups) > 28:
        errors.append("More provisional groups than published animals")
    return {"groups":len(groups),"cells_accounted":cells,"excluded":excluded,"batch_group_counts":dict(batches),"distinct_ages":len(set(ages)),"errors":errors,"structural_checks_pass":not errors,"animal_mapping_verified":False,"age_model_authorized":False,"limitation":"Structural checks only. Requires independently verified animal mapping and identifiable batch-adjusted design."}

if __name__ == "__main__":
    p=argparse.ArgumentParser()
    p.add_argument("audit_json")
    a=p.parse_args()
    with open(a.audit_json,encoding="utf-8") as f:
        result=audit(json.load(f))
    print(json.dumps(result,indent=2))
    raise SystemExit(1 if result["errors"] else 0)
