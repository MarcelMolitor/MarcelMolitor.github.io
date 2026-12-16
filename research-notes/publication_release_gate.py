"""Fail closed before generating public catalogues. No directory auto-discovery."""
import hashlib
import re
from datetime import date
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse, unquote

HOST = "marcelmolitor.github.io"
# Only previously public records at migration; this is not new author approval.
LEGACY = {
  "MOL-PUB-001": [
    "1.0",
    "2026-11-30",
    "https://marcelmolitor.github.io/research-notes/",
    "https://marcelmolitor.github.io/research-notes/?lang=de"
  ],
  "MOL-PUB-002": [
    "1.0.0",
    "2026-12-03",
    "https://marcelmolitor.github.io/research-notes/gpr55-publication.html",
    "https://marcelmolitor.github.io/research-notes/gpr55-publication-de.html"
  ],
  "MOL-PUB-003": [
    "1.0.0",
    "2026-12-05",
    "https://marcelmolitor.github.io/research-notes/gpr55-transcript-report.html",
    ""
  ],
  "MOL-PUB-005": [
    "",
    "2026-12-16",
    "https://marcelmolitor.github.io/research-notes/napepld-faah-abschlussbericht.html",
    "https://marcelmolitor.github.io/research-notes/napepld-faah-abschlussbericht-de.html"
  ],
  "MOL-PUB-006": [
    "",
    "2026-12-16",
    "https://marcelmolitor.github.io/research-notes/mol-ecs-003-abschlussbericht.html?lang=en#en",
    "https://marcelmolitor.github.io/research-notes/mol-ecs-003-abschlussbericht.html?lang=de#de"
  ],
  "MOL-PUB-007": [
    "",
    "2026-12-16",
    "https://marcelmolitor.github.io/research-notes/mol-ecs-002-abschlussbericht.html?lang=en#en",
    "https://marcelmolitor.github.io/research-notes/mol-ecs-002-abschlussbericht.html?lang=de#de"
  ],
  "MOL-AGE-001": [
    "",
    "2026-12-16",
    "https://marcelmolitor.github.io/research-notes/ecs-aging-clock.html?lang=en#final-report",
    "https://marcelmolitor.github.io/research-notes/ecs-aging-clock.html?lang=de#final-report"
  ]
}

class Anchors(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
    def handle_starttag(self, tag, attrs):
        self.ids.update(v for k,v in attrs if k in ("id","name") and v)

def require(condition, message):
    if not condition:
        raise ValueError(message)

def local_target(root, url):
    u = urlparse(url)
    require(u.scheme == "https" and u.netloc == HOST, "Invalid local publication URL: "+url)
    p = (root / unquote(u.path).lstrip("/")).resolve()
    require(p.is_relative_to(root.resolve()), "Path outside repository: "+url)
    if p.is_dir():
        p = p / "index.html"
    require(p.is_file(), "Missing publication target: "+url)
    if u.fragment:
        parser = Anchors()
        parser.feed(p.read_text(encoding="utf-8"))
        require(unquote(u.fragment) in parser.ids, "Missing fragment: "+url)
    return p

def blob_sha(path):
    b = path.read_bytes()
    return hashlib.sha1(("blob "+str(len(b))+"\0").encode()+b).hexdigest()

STANDING_POLICY = "MOLITOR-WEB-2026-12-16"
STANDING_CHECKS = {
    "source_provenance", "reproducibility", "counterevidence_uncertainty",
    "scientific_gates", "rights", "privacy_ai_disclosure", "bilingual_links"
}

def nonempty_string(value):
    return isinstance(value, str) and bool(value.strip())

def validate_standing_receipt(receipt, key):
    # This validates a documented review, not its scientific truth.
    require(receipt.get("policy_id") == STANDING_POLICY, key+": unknown standing policy")
    require(receipt.get("approved_on") == "2026-12-16", key+": wrong policy authorization date")
    reviewed = date.fromisoformat(receipt.get("reviewed_on", ""))
    require(date(2026,12,16) <= reviewed <= date.today(), key+": invalid review date")
    require(nonempty_string(receipt.get("review_reference")), key+": missing private review reference")
    roles = receipt.get("reviewer_roles")
    require(isinstance(roles,list) and {"data_analysis","research_development","release_owner"}.issubset(roles),
            key+": required review roles missing")
    checks = receipt.get("quality_checks")
    require(isinstance(checks,dict) and set(checks)==STANDING_CHECKS, key+": incomplete quality checklist")
    for name in STANDING_CHECKS:
        check = checks[name]
        require(isinstance(check,dict) and check.get("status")=="passed" and nonempty_string(check.get("evidence")),
                key+": incomplete or failed check: "+name)

def validate_release(row, root):
    key = row["id"]
    receipt = row.get("website_release", {})
    if receipt.get("status") == "existing_public":
        fields = [row.get("version",""),row.get("report_date",""),row["report_url"],row.get("report_url_de","")]
        require(key in LEGACY and fields == LEGACY[key] and not row.get("website_version"),
                key+": existing-public exception cannot approve a new report/version")
        return
    require(receipt.get("status") == "approved", key+": website authorization missing")
    require(receipt.get("approved_by") == "Marcel Molitor", key+": owner approval missing")
    require(receipt.get("scope") == "website_and_catalogue", key+": wrong approval scope")
    require(bool(row.get("website_version")) and receipt.get("version") == row["website_version"],
            key+": approval version mismatch")
    require(bool(str(receipt.get("approval_reference","")).strip()), key+": approval reference missing")
    date.fromisoformat(receipt.get("approved_on",""))
    mode = receipt.get("approval_mode", "manual")
    require(mode in {"manual", "standing_policy"}, key+": unknown approval mode")
    if mode == "standing_policy":
        validate_standing_receipt(receipt,key)
    for k in ("label_de","label_en","summary_de","summary_en","publication_status_de","publication_status_en",
              "report_url","report_url_de","validation_protocol_url","validation_protocol_url_de"):
        require(isinstance(row.get(k),str) and bool(row[k].strip()), key+": missing "+k)
    targets = {local_target(root,row[k]) for k in ("report_url","report_url_de","validation_protocol_url","validation_protocol_url_de")}
    pins = receipt.get("git_blobs",{})
    required = {p.relative_to(root.resolve()).as_posix() for p in targets}
    require(isinstance(pins,dict), key+": missing blob pins")
    if mode == "standing_policy":
        manifest = receipt.get("release_files")
        require(isinstance(manifest,list) and all(nonempty_string(x) for x in manifest), key+": missing release manifest")
        require(len(manifest)==len(set(manifest)) and set(manifest)==set(pins) and required.issubset(pins),
                key+": manifest must pin all release, report and protocol files")
        for name in manifest:
            p = (root/name).resolve()
            require(p.is_relative_to(root.resolve()) and p.is_file() and p.relative_to(root.resolve()).as_posix()==name,
                    key+": invalid release file: "+name)
            targets.add(p)
    else:
        require(set(pins)==required, key+": approval must pin all report and protocol files")
    for p in targets:
        name = p.relative_to(root.resolve()).as_posix()
        require(bool(re.fullmatch(r"[a-f0-9]{40}",str(pins[name]))) and blob_sha(p)==pins[name],
                key+": approved file revision mismatch: "+name)

def validate_releases(rows, root):
    ids=set()
    for r in rows:
        require(r["id"] not in ids, "Duplicate publication ID: "+r["id"])
        ids.add(r["id"])
        validate_release(r,root)
