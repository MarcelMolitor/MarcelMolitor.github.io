"""Audit reported deCODE AZGP1 summary statistics; not independent replication.
Run: python azgp1_replication_audit.py
Inputs transcribed from project working notes; original file and effect allele
convention still require verification. No pooling across variants.
"""
import json
import math

rows = [
    dict(rsid="rs324420", beta=-0.0092, se=0.010782, reported_p=0.393522, n=35939),
    dict(rsid="rs61381915", beta=0.0097, se=0.012807, reported_p=0.448812, n=35936),
]
for row in rows:
    z = row["beta"] / row["se"]
    row.update(z=z, approximate_p=math.erfc(abs(z)/math.sqrt(2)),
               ci95=[row["beta"]-1.959964*row["se"], row["beta"]+1.959964*row["se"]])
print(json.dumps({"protein":"AZGP1","source":"deCODE; transcribed working notes",
                  "status":"source verification pending; no independent replication",
                  "results":rows}, indent=2))
