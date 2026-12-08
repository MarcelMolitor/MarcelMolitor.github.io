"""Build an unpublished archive candidate from rights-reviewed Git files."""
import argparse, hashlib, json, subprocess, zipfile
from pathlib import Path, PurePosixPath
p=argparse.ArgumentParser()
for key in ("ref","version","id","manifest","output"): p.add_argument("--"+key,required=True)
a=p.parse_args()
rev=subprocess.check_output(["git","rev-parse","--verify",a.ref+"^{commit}"],text=True).strip()
items=json.loads(Path(a.manifest).read_text(encoding="utf-8"))
assert items and len({i["path"] for i in items})==len(items)
files=[]
for i in sorted(items,key=lambda x:x["path"]):
    name=i["path"]; path=PurePosixPath(name)
    assert not path.is_absolute() and ".." not in path.parts and name not in {"MANIFEST.json","SHA256SUMS"}
    assert i["rights_reviewed"] is True and i["license"],name
    data=subprocess.check_output(["git","show",rev+":"+name])
    files.append((name,data,{"path":name,"license":i["license"],"sha256":hashlib.sha256(data).hexdigest(),"bytes":len(data)}))
with zipfile.ZipFile(a.output,"x") as z:
    for name,data,meta in files:z.writestr(zipfile.ZipInfo(name,(1980,1,1,0,0,0)),data)
    z.writestr(zipfile.ZipInfo("MANIFEST.json",(1980,1,1,0,0,0)),json.dumps({"id":a.id,"version":a.version,"commit":rev,"status":"unpublished candidate","files":[m for _,_,m in files]},indent=2))
    z.writestr(zipfile.ZipInfo("SHA256SUMS",(1980,1,1,0,0,0)),"".join(m["sha256"]+"  "+n+"\n" for n,_,m in files))
print("Unpublished archive candidate:",a.output)
