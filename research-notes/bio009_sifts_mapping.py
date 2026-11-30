#!/usr/bin/env python3
"""Extract shared observed GPR55 residue mappings from downloaded SIFTS XML.gz.
Explicit author chains required. Reject ambiguous mappings, modified residue IDs,
and noncanonical residue correspondences. Review output before fitting.
"""
import argparse
import csv
import gzip
import re
import xml.etree.ElementTree as ET

def mapping(path, chain):
    with gzip.open(path, "rb") as f:
        root = ET.parse(f).getroot()
    result = {}
    seen = set()
    for residue in root.findall(".//{*}residue"):
        refs = residue.findall("{*}crossRefDb")
        pdb = [x for x in refs if x.get("dbSource")=="PDB" and x.get("dbChainId")==chain]
        uni = [x for x in refs if x.get("dbSource")=="UniProt" and x.get("dbAccessionId")=="Q9Y2T6"]
        if not pdb or not uni:
            continue
        if any("Not_Observed" in (x.text or "") for x in residue.findall("{*}residueDetail")):
            continue
        if len(pdb)!=1 or len(uni)!=1:
            raise ValueError("Ambiguous mapping")
        number = int(uni[0].get("dbResNum"))
        m = re.fullmatch(r"(-?\d+)([A-Za-z]?)", pdb[0].get("dbResNum",""))
        if not m or not 1<=number<=319:
            raise ValueError("Unexpected residue identifier")
        key = (int(m[1]),m[2])
        if number in result or key in seen:
            raise ValueError("Duplicate mapping")
        seen.add(key)
        result[number]=key
    if not result:
        raise ValueError("No matching observed residues")
    return result

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("a");p.add_argument("b")
    p.add_argument("--chain-a",required=True);p.add_argument("--chain-b",required=True)
    p.add_argument("--output",default="gpr55-mapping.csv")
    args=p.parse_args()
    a,b=mapping(args.a,args.chain_a),mapping(args.b,args.chain_b)
    common=sorted(a.keys() & b.keys())
    if len(common)<3:
        raise ValueError("Insufficient shared residues")
    with open(args.output,"w",newline="",encoding="utf-8") as f:
        w=csv.writer(f)
        w.writerow(["a_resseq","a_icode","b_resseq","b_icode","uniprot_position"])
        for n in common:
            w.writerow([*a[n],*b[n],n])
    print(f"{len(common)} shared mapped positions; review coordinate availability and sequence identity before fitting.")

if __name__=="__main__":
    main()
