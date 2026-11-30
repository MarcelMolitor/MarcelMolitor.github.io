"""Validate BIO-001 output against its archived FASTA inputs."""
import hashlib
import itertools
import json
import sys
from pathlib import Path
from collections import Counter
from bio001 import TARGETS, read_fasta, global_alignment

def validate(root):
    data = json.loads((root / "results.json").read_text(encoding="utf-8"))
    if data["protocol"] != "BIO-001-v1" or set(data["proteins"]) != set(TARGETS):
        raise ValueError("Unexpected protocol or protein set")
    sequences = {}
    for name, accession in TARGETS.items():
        raw = (root / "input" / (accession + ".fasta")).read_bytes()
        seq = read_fasta(raw.decode("utf-8"), accession)
        expected = {"accession": accession, "source": f"https://rest.uniprot.org/uniprotkb/{accession}.fasta", "fasta_sha256": hashlib.sha256(raw).hexdigest(), "length": len(seq), "composition": dict(sorted(Counter(seq).items()))}
        if data["proteins"][name] != expected:
            raise ValueError(f"Protein metadata mismatch: {name}")
        sequences[name] = seq
    expected_pairs = {a + "/" + b: global_alignment(sequences[a], sequences[b]) for a,b in itertools.combinations(TARGETS, 2)}
    if data["alignments"] != expected_pairs:
        raise ValueError("Alignment results differ from replay")
    for pair, row in expected_pairs.items():
        a,b = pair.split("/")
        if 2*row["columns"] - row["gap_columns"] != len(sequences[a])+len(sequences[b]):
            raise ValueError("Alignment length invariant failed")
        if not 0 <= row["matches"] <= row["columns"]-row["gap_columns"]:
            raise ValueError("Alignment match invariant failed")
    return {"status":"passed","proteins":len(sequences),"pairs":len(expected_pairs),"scope":"Replay and arithmetic consistency only; not independent algorithm or biological validation."}

if __name__ == "__main__":
    print(json.dumps(validate(Path(sys.argv[1])), indent=2))
