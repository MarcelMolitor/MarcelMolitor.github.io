#!/usr/bin/env python3
"""BIO-003: descriptive global protein sequence comparison. Python standard library only."""
import hashlib
import itertools
import json
import urllib.request
from pathlib import Path

RECEPTORS = {"CB1":"P21554","CB2":"P34972","GPR55":"Q9Y2T6","GPR18":"Q14330","GPR119":"Q8TDV5"}

def download(accession):
    url = f"https://rest.uniprot.org/uniprotkb/{accession}.json"
    with urllib.request.urlopen(url, timeout=30) as response:
        obj = json.load(response)
    if obj["primaryAccession"] != accession or obj["organism"]["taxonId"] != 9606:
        raise ValueError("Unexpected accession or organism")
    sequence = obj["sequence"]["value"]
    if not sequence or any(c not in "ACDEFGHIKLMNPQRSTVWY" for c in sequence):
        raise ValueError("Unexpected amino acid alphabet")
    return {"accession":accession,"sequence":sequence,"length":len(sequence),
            "sequence_sha256":hashlib.sha256(sequence.encode()).hexdigest(),
            "sequence_version":obj.get("entryAudit",{}).get("sequenceVersion"),
            "source":url}

def align(a,b):
    # Needleman-Wunsch, match +2, mismatch -1, linear gap -2.
    n,m=len(a),len(b)
    score=[[0]*(m+1) for _ in range(n+1)]
    for i in range(n+1): score[i][0]=-2*i
    for j in range(m+1): score[0][j]=-2*j
    for i in range(1,n+1):
        for j in range(1,m+1):
            score[i][j]=max(score[i-1][j-1]+(2 if a[i-1]==b[j-1] else -1),score[i-1][j]-2,score[i][j-1]-2)
    i,j=n,m
    aa,bb=[],[]
    while i or j:
        if i and j and score[i][j]==score[i-1][j-1]+(2 if a[i-1]==b[j-1] else -1):
            aa.append(a[i-1]);bb.append(b[j-1]);i-=1;j-=1
        elif i and score[i][j]==score[i-1][j]-2:
            aa.append(a[i-1]);bb.append("-");i-=1
        else:
            aa.append("-");bb.append(b[j-1]);j-=1
    aa="".join(reversed(aa));bb="".join(reversed(bb))
    matches=sum(x==y for x,y in zip(aa,bb))
    return {"score":score[n][m],"matches":matches,"alignment_columns":len(aa),
            "identity_all_columns_percent":round(100*matches/len(aa),3),
            "alignment_a":aa,"alignment_b":bb}

def main():
    assert align("ACD","ACD")["identity_all_columns_percent"]==100
    assert align("AC","A")["identity_all_columns_percent"]==50
    records={name:download(acc) for name,acc in RECEPTORS.items()}
    comparisons=[{"a":a,"b":b,**align(records[a]["sequence"],records[b]["sequence"])}
                 for a,b in itertools.combinations(records,2)]
    report={"analysis_id":"MOL-ECS-BIO-004","method":"Global alignment; match +2, mismatch -1, gap -2; diagonal-first ties; identity denominator includes gap columns",
            "limitations":"Descriptive, scoring-dependent sequence comparison; not a phylogeny, binding prediction or functional validation.",
            "records":records,"comparisons":comparisons}
    Path("receptor-comparison-bio004.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")

if __name__=="__main__":
    main()
