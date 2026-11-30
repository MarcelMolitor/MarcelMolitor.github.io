"""Compare prespecified scoring schemes using archived BIO-001 inputs."""
import itertools
import json
import sys
from pathlib import Path
from bio001 import TARGETS, read_fasta, global_alignment

SCHEMES = {"baseline": (1,-1,-2), "lower_gap_cost": (1,-1,-1), "higher_gap_cost": (1,-1,-4), "higher_match_reward": (2,-1,-2)}

def analyze(root):
    sequences = {name: read_fasta((root / (acc + ".fasta")).read_text(encoding="utf-8"), acc) for name, acc in TARGETS.items()}
    pairs = {}
    for a,b in itertools.combinations(TARGETS, 2):
        rows = {name: global_alignment(sequences[a], sequences[b], *params) for name,params in SCHEMES.items()}
        identities = [row["identity_fraction_all_columns"] for row in rows.values()]
        pairs[a+"/"+b] = {"schemes": rows, "identity_min": min(identities), "identity_max": max(identities), "identity_range": max(identities)-min(identities)}
    return {"protocol":"BIO-001-sensitivity-v1","scoring_parameters":{name:dict(zip(("match","mismatch","gap"),p)) for name,p in SCHEMES.items()},"pairs":pairs,"limitations":"Parameter sensitivity, not statistical confidence intervals or biological validation."}

if __name__ == "__main__":
    print(json.dumps(analyze(Path(sys.argv[1])), indent=2))
