#!/usr/bin/env python3
"""MOLITOR BIO-001: descriptive canonical protein sequence comparison.
Python 3 standard library only. Run with --fetch to retrieve UniProt FASTA;
otherwise reuse cached inputs. No inference of binding or receptor function.
"""
import argparse
import hashlib
import itertools
import json
from pathlib import Path
from urllib.request import urlopen
from collections import Counter

TARGETS = {"CB1": "P21554", "CB2": "P34972", "GPR55": "Q9Y2T6"}
AA = set("ACDEFGHIKLMNPQRSTVWY")

def read_fasta(text, accession):
    lines = text.strip().splitlines()
    if not lines or not lines[0].startswith(">sp|" + accession + "|"):
        raise ValueError("Unexpected reviewed UniProt FASTA header")
    sequence = "".join(lines[1:]).upper()
    if not sequence or set(sequence) - AA:
        raise ValueError("Invalid canonical protein sequence")
    return sequence

def global_alignment(a, b, match=1, mismatch=-1, gap=-2):
    if not a or not b:
        raise ValueError('Both sequences must be nonempty')
    # Needleman-Wunsch, match +1, mismatch -1, linear gap -2.
    # Deterministic tie order: diagonal, up, left.
    n, m = len(a), len(b)
    score = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(n + 1):
        score[i][0] = gap * i
    for j in range(m + 1):
        score[0][j] = gap * j
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            score[i][j] = max(score[i-1][j-1] + (match if a[i-1] == b[j-1] else mismatch), score[i-1][j]+gap, score[i][j-1]+gap)
    i, j = n, m
    matches = columns = gaps = 0
    while i or j:
        columns += 1
        if i and j and score[i][j] == score[i-1][j-1] + (match if a[i-1] == b[j-1] else mismatch):
            matches += a[i-1] == b[j-1]
            i -= 1
            j -= 1
        elif i and score[i][j] == score[i-1][j]+gap:
            i -= 1
            gaps += 1
        else:
            j -= 1
            gaps += 1
    return {"score": score[n][m], "matches": matches, "columns": columns, "gap_columns": gaps, "identity_fraction_all_columns": matches / columns}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fetch", action="store_true")
    parser.add_argument("--cache", type=Path, default=Path("bio001-input"))
    args = parser.parse_args()
    args.cache.mkdir(parents=True, exist_ok=True)
    records, sequences = {}, {}
    for name, accession in TARGETS.items():
        url = f"https://rest.uniprot.org/uniprotkb/{accession}.fasta"
        path = args.cache / (accession + ".fasta")
        if args.fetch:
            with urlopen(url, timeout=30) as response:
                raw = response.read()
            read_fasta(raw.decode("utf-8"), accession)
            path.write_bytes(raw)
        raw = path.read_bytes()
        seq = read_fasta(raw.decode("utf-8"), accession)
        sequences[name] = seq
        records[name] = {"accession": accession, "source": url, "fasta_sha256": hashlib.sha256(raw).hexdigest(), "length": len(seq), "composition": dict(sorted(Counter(seq).items()))}
    pairs = {a + "/" + b: global_alignment(sequences[a], sequences[b]) for a,b in itertools.combinations(TARGETS, 2)}
    print(json.dumps({"protocol": "BIO-001-v1", "proteins": records, "alignments": pairs, "limitations": "Descriptive global alignment, scoring-dependent, not a binding or functional assay."}, indent=2))

if __name__ == "__main__":
    main()
