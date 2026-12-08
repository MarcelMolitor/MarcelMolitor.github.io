"""Zenodo integration: authenticated read, explicitly requested draft and publication.
Never print credentials or private API response bodies. No external actions on import.
"""
import argparse
import datetime as dt
import hashlib
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
import zipfile
from pathlib import Path

BASE = "https://zenodo.org"
DEPOSITS = "/api/deposit/depositions"
ROOT = Path(__file__).resolve().parents[1]
FOLDER = ROOT / "research-notes"
ORCID = "0009-0001-4573-3131"

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None

def request(method, path, *, payload=None, data=None, token=True):
    url = BASE + path if path.startswith("/") else path
    u = urllib.parse.urlsplit(url)
    if u.scheme != "https" or u.netloc != "zenodo.org" or not u.path.startswith("/api/") or u.query or u.fragment:
        raise ValueError("Unexpected Zenodo endpoint")
    headers = {"User-Agent":"MOLITOR-Research/1.0 (+https://marcelmolitor.github.io/)", "Accept":"application/json"}
    if token:
        secret = os.environ.get("ZENODO_API_TOKEN")
        if not secret:
            raise RuntimeError("ZENODO_API_TOKEN missing")
        headers["Authorization"] = "Bearer " + secret
    if payload is not None:
        data = json.dumps(payload).encode()
        headers["Content-Type"] = "application/json"
    elif data is not None:
        headers["Content-Type"] = "application/octet-stream"
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=90) as response:
            return json.loads(response.read(20_000_000))
    except urllib.error.HTTPError as error:
        raise RuntimeError(f"Zenodo {method} returned HTTP {error.code}; inspect record before retrying writes") from None
    except urllib.error.URLError:
        raise RuntimeError("Zenodo network request failed; inspect record before retrying writes") from None

def digest(data):
    return hashlib.sha256(data).hexdigest()

def canonical(data):
    return json.dumps(data, sort_keys=True, ensure_ascii=False, separators=(",",":")).encode()

def record_id(value):
    value=str(value)
    if not re.fullmatch(r"[1-9][0-9]{0,15}",value):
        raise ValueError("Numeric Zenodo ID required")
    return value

def clean_title(s):
    return " ".join(s.casefold().split())

def license_id(metadata):
    value=metadata.get("license")
    return value.get("id") if isinstance(value,dict) else value

def creator_matches(metadata):
    return any(c.get("orcid","").removeprefix("https://orcid.org/")==ORCID for c in metadata.get("creators",[]))

def summarize_record(record):
    m=record["metadata"]
    return {"record_id":str(record["id"]),"title":m["title"],"doi":record.get("doi") or m.get("doi"),"version":m.get("version"),"publication_date":m.get("publication_date"),"license":license_id(m),"author_orcid_matches":creator_matches(m),"resource_type":m.get("resource_type"),"stats":{k:record.get("stats",{}).get(k) for k in ("views","downloads","unique_views","unique_downloads")},"files":[{"key":f.get("key"),"size":f.get("size"),"checksum":f.get("checksum")} for f in record.get("files",[])]}

def sync(output):
    registry=json.loads((FOLDER/"publications.json").read_text(encoding="utf-8"))
    results=[]
    for r in registry["publications"]:
        if not r.get("url"): continue
        u=urllib.parse.urlsplit(r["url"])
        if u.scheme!="https" or u.netloc!="zenodo.org" or not re.fullmatch(r"/records/[1-9][0-9]*",u.path):
            raise ValueError("Unexpected archive URL")
        rid=record_id(u.path.rsplit("/",1)[1])
        try:
            actual=summarize_record(request("GET","/api/records/"+rid))
            actual["publication_id"]=r["id"]
            actual["title_matches"]=clean_title(actual["title"])==clean_title(r["title"])
            actual["doi_matches"]=actual["doi"]=="10.5281/zenodo."+rid
            actual["association_review_required"]=not(actual["title_matches"] and actual["author_orcid_matches"] and actual["doi_matches"])
            results.append(actual)
        except RuntimeError as error:
            results.append({"publication_id":r["id"],"record_id":rid,"error":str(error)})
    Path(output).write_text(json.dumps({"checked_at":dt.datetime.now(dt.timezone.utc).isoformat(),"records":results},ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print("Record checks:",len(results),"; review artifact before changing publication associations.")
    if any("error" in r for r in results): raise SystemExit(1)

def validate_package(path, metadata):
    raw=Path(path).read_bytes()
    with zipfile.ZipFile(path) as z:
        names=z.namelist()
        if len(set(names))!=len(names): raise ValueError("Duplicate archive names")
        manifest=json.loads(z.read("MANIFEST.json"))
        if manifest.get("status")!="unpublished candidate": raise ValueError("Expected reviewed archive candidate")
        files=manifest["files"]
        if not files or set(names)!={f["path"] for f in files}|{"MANIFEST.json","SHA256SUMS"}:
            raise ValueError("Archive manifest does not match contents")
        for f in files:
            name=f["path"]
            if name.startswith("/") or "\\" in name or ".." in Path(name).parts or not f.get("license"): raise ValueError("Unsafe path or absent license")
            data=z.read(name)
            if digest(data)!=f["sha256"] or len(data)!=f["bytes"]: raise ValueError("Checksum mismatch")
        if metadata.get("version")!=manifest["version"]: raise ValueError("Version mismatch")
    if metadata.get("access_right")!="open" or not metadata.get("license") or not creator_matches(metadata):
        raise ValueError("Open access, reviewed license and author ORCID required")
    if not all(metadata.get(k) for k in ("title","description","upload_type","creators","version")):
        raise ValueError("Incomplete metadata")
    return raw

def draft(package, metadata_path, output, confirmation):
    metadata=json.loads(Path(metadata_path).read_text(encoding="utf-8"))
    raw=validate_package(package,metadata)
    if confirmation!="UPLOAD "+digest(raw): raise ValueError("Upload confirmation must match package SHA-256")
    # No automatic retry of POST: a timeout may have created a draft.
    created=request("POST",DEPOSITS,payload={"metadata":metadata})
    rid=record_id(created["id"])
    print("Draft created:",rid,"; inspect it on Zenodo if a subsequent step fails.")
    bucket=created["links"]["bucket"]
    u=urllib.parse.urlsplit(bucket)
    if not re.fullmatch(r"/api/files/[0-9a-fA-F-]+",u.path): raise ValueError("Unexpected bucket")
    name=Path(package).name
    uploaded=request("PUT",bucket+"/"+urllib.parse.quote(name,safe=""),data=raw)
    if uploaded.get("checksum")!="md5:"+hashlib.md5(raw).hexdigest(): raise ValueError("Remote file checksum mismatch")
    preview(rid,output)

def preview(rid,output):
    rid=record_id(rid)
    dep=request("GET",DEPOSITS+"/"+rid)
    if dep.get("submitted") is not False or dep.get("state")!="unsubmitted": raise ValueError("Not an unpublished draft")
    m=dep["metadata"]
    files=dep.get("files",[])
    if not files or not m.get("title") or not creator_matches(m) or m.get("access_right")!="open" or not license_id(m):
        raise ValueError("Draft lacks files, title, author ORCID, open access or license")
    # Bind approval to full current draft metadata and files, not just the ID.
    fingerprint=digest(canonical({"id":rid,"metadata":m,"files":files,"modified":dep.get("modified")}))
    result={"id":rid,"title":m["title"],"version":m.get("version"),"license":license_id(m),"files":[{"name":f.get("filename") or f.get("name") or f.get("key"),"checksum":f.get("checksum"),"size":f.get("filesize") or f.get("size")} for f in files],"approval":"PUBLISH "+rid+" "+fingerprint}
    if output: Path(output).write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print("Draft",rid,"review fingerprint:",fingerprint)
    return result

def publish(rid,confirmation,output):
    result=preview(rid,None)
    if confirmation!=result["approval"]: raise ValueError("Approval does not match current draft; preview again")
    dep=request("POST",DEPOSITS+"/"+record_id(rid)+"/actions/publish",payload={})
    # HTTP 202 is acceptance, not proof of public availability.
    report={"id":str(rid),"request_accepted":True,"public_verified":False}
    try:
        actual=summarize_record(request("GET","/api/records/"+record_id(rid)))
        report["record"]=actual
        report["public_verified"]=bool(actual["doi"] and actual["author_orcid_matches"] and clean_title(actual["title"])==clean_title(result["title"]))
    except RuntimeError as error:
        report["verification_error"]=str(error)
    Path(output).write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print("Publish request accepted; public record verified:",report["public_verified"])
    if not report["public_verified"]: raise SystemExit(1)

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("action",choices=("check","sync","draft","preview","publish"))
    parser.add_argument("--id",default="")
    parser.add_argument("--package",default="")
    parser.add_argument("--metadata",default="")
    parser.add_argument("--confirmation",default="")
    parser.add_argument("--output",default="zenodo-result.json")
    a=parser.parse_args()
    if a.action=="check":
        result=request("GET",DEPOSITS)
        if not isinstance(result,list): raise ValueError("Unexpected account response")
        print("Zenodo authenticated read successful.")
    elif a.action=="sync": sync(a.output)
    elif a.action=="draft": draft(a.package,a.metadata,a.output,a.confirmation)
    elif a.action=="preview": preview(a.id,a.output)
    else: publish(a.id,a.confirmation,a.output)

if __name__=="__main__":
    try: main()
    except (ValueError,RuntimeError,KeyError,OSError) as exc:
        # Never log server responses, tokens, or arbitrary request headers.
        print("Zenodo operation stopped:",str(exc) if isinstance(exc,RuntimeError) else type(exc).__name__,file=sys.stderr)
        raise SystemExit(1)
