"""Structural audit of the BIO-005 catalog, not external scientific validation."""
import argparse
import hashlib
import json
import re
from pathlib import Path
from urllib.parse import urlparse

GROUPS = ("functional_evidence","additional_human_evidence","direct_anandamide_evidence","measurement_validation","signal_review")
def https_url(value):
    if not isinstance(value, str):
        return False
    try:
        p = urlparse(value)
        return p.scheme == "https" and bool(p.hostname) and p.username is None and p.password is None
    except ValueError:
        return False

def audit(data):
    if data.get("protocol") != "BIO-005-v1":
        raise ValueError("Unexpected protocol")
    errors, warnings, rows, identifiers = [], [], [], set()
    for key in ("variants","pending_non_rsid_variants"):
        if not isinstance(data.get(key, []), list):
            raise ValueError("Invalid collection: "+key)
    entries = data.get("variants",[]) + data.get("pending_non_rsid_variants",[])
    if not entries:
        raise ValueError("Empty catalog")
    for v in entries:
        if not isinstance(v,dict):
            errors.append("Non-object variant")
            continue
        label = v.get("rsid") or v.get("clinvar") or "unknown"
        gene = v.get("gene")
        if not isinstance(gene,str) or not re.fullmatch(r"[A-Z0-9-]+",gene):
            errors.append(f"{label}: invalid gene symbol")
        ids = []
        for key, pattern in (("rsid",r"rs[0-9]+"),("clinvar",r"VCV[0-9]+(?:\.[0-9]+)?")):
            if key in v:
                value = v[key]
                if not isinstance(value,str) or not re.fullmatch(pattern,value):
                    errors.append(f"{label}: invalid {key}")
                else:
                    ids.append(value.split(".")[0])
        if not ids:
            errors.append(f"{label}: missing identifier")
        for identifier in ids:
            if identifier in identifiers:
                errors.append(f"{label}: duplicate identifier {identifier}")
            identifiers.add(identifier)
        linked = https_url(v.get("source"))
        if not linked:
            errors.append(f"{label}: missing or malformed reference URL")
        coords = (v.get("assembly") in ("GRCh37","GRCh38") and
                  str(v.get("chromosome")) in {str(n) for n in range(1,23)} | {"X","Y","MT"} and
                  type(v.get("position_1_based")) is int and v["position_1_based"] > 0 and
                  all(isinstance(v.get(k),str) and re.fullmatch(r"[ACGT]+",v[k]) for k in ("reference","alternate")) and
                  v.get("reference") != v.get("alternate"))
        if not coords:
            warnings.append(f"{label}: complete genomic reference not recorded")
        candidate = v.get("coordinate_candidate")
        if candidate is not None:
            if not isinstance(candidate,dict):
                errors.append(f"{label}: invalid provisional coordinate object")
            elif not (type(candidate.get("position_1_based")) is int
                      and candidate["position_1_based"] > 0
                      and str(candidate.get("chromosome")) in {str(n) for n in range(1,23)} | {"X","Y","MT"}
                      and https_url(candidate.get("source"))
                      and isinstance(candidate.get("status"),str)
                      and candidate["status"].strip()):
                errors.append(f"{label}: incomplete provisional coordinate provenance")
        coordinate_status = "recorded" if coords else "provisional" if isinstance(candidate,dict) else "missing"
        count = 0
        for group in GROUPS:
            value = v.get(group,[])
            if isinstance(value,dict):
                value = [value]
            if not isinstance(value,list):
                errors.append(f"{label}: invalid evidence collection {group}")
                continue
            for record in value:
                if not isinstance(record,dict):
                    errors.append(f"{label}: invalid evidence record")
                    continue
                count += 1
                if not any(https_url(record.get(k)) for k in ("source","url")):
                    errors.append(f"{label}: evidence record lacks HTTPS source")
        if not count:
            warnings.append(f"{label}: no study records")
        rows.append({"gene":gene,"identifier":label,"coordinates_recorded":bool(coords),"coordinate_status":coordinate_status,"reference_url_recorded":linked,"study_records":count})
    return {"protocol":"BIO-005-audit-v1","entries":len(rows),"errors":errors,"warnings":warnings,"records":rows,
            "limitations":"Structural checks only. URL syntax is not source verification. Study records are not unique publications or evidence grades."}

if __name__ == "__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("catalog",type=Path)
    args=p.parse_args()
    raw=args.catalog.read_bytes()
    report=audit(json.loads(raw))
    report["input_sha256"]=hashlib.sha256(raw).hexdigest()
    print(json.dumps(report,indent=2))
    raise SystemExit(1 if report["errors"] else 0)
