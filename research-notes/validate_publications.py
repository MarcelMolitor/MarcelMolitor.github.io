import json
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlparse, urljoin, unquote
from datetime import date
import re
from publication_release_gate import validate_releases, local_target, require


class PublicationCards(HTMLParser):
    """Read exact catalogue card IDs, never matching substrings."""
    def __init__(self):
        super().__init__()
        self.ids = []

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if tag == "article" and "data-publication-status" in values:
            self.ids.append(values.get("id"))


def validate_catalogue_outputs(records, root):
    expected = [r["id"] for r in records]
    for name in ("publications.html", "publications-de.html",
                 "publications.bib", "publications.ris"):
        data = (root / "research-notes" / name).read_text(encoding="utf-8")
        if name.endswith(".html"):
            parser = PublicationCards()
            parser.feed(data)
            parser.close()
            actual = parser.ids
        elif name.endswith(".bib"):
            actual = re.findall(r"^@[A-Za-z]+\s*\{\s*([^,\s]+)\s*,", data, re.M)
        else:
            actual = re.findall(r"^ID  - ([^\r\n]+)$", data, re.M)
            starts = re.findall(r"^TY  - ", data, re.M)
            ends = re.findall(r"^ER  -\s*$", data, re.M)
            if len(starts) != len(expected) or len(ends) != len(expected):
                raise ValueError(f"{name}: RIS entry boundaries do not match registry")
        if actual != expected:
            raise ValueError(f"{name}: exact publication IDs/order differ; "
                             f"expected {expected!r}, found {actual!r}")
        if name.endswith((".bib", ".ris")):
            for r in records:
                candidate = r.get("candidate_doi")
                if candidate and candidate in data:
                    raise ValueError(f"{name}: unverified candidate DOI exported")


CATALOGUE_BASE = "https://marcelmolitor.github.io/research-notes/"
SITE_HOST = "marcelmolitor.github.io"
ID_PATTERN = r"[A-Za-z0-9][A-Za-z0-9._-]*"
DOI_PATTERN = r"10\.5281/zenodo\.[1-9][0-9]*"

def single_line(value):
    return isinstance(value, str) and bool(value.strip()) and not any(
        ord(ch) < 32 or ord(ch) == 127 or ch in "\u0085\u2028\u2029" for ch in value)

def safe_catalogue_url(raw, key):
    # Reject ambiguous browser normalization, unsafe schemes and credentials.
    require(single_line(raw) and not any(ch.isspace() or ch in "\\{}" for ch in raw),
            key + ": invalid catalogue URL")
    require(not raw.startswith("//"), key + ": protocol-relative catalogue URL")
    url = urljoin(CATALOGUE_BASE, raw)
    parsed = urlparse(url)
    require(parsed.scheme == "https" and bool(parsed.hostname) and
            parsed.username is None and parsed.password is None and parsed.port in (None, 443),
            key + ": catalogue URL must use HTTPS without credentials")
    return url, parsed

def dynamic_register_fragment(root, parsed):
    # The only declared dynamic-anchor exception: actual JSON-backed register IDs.
    if parsed.path not in ("/research-notes/", "/research-notes/index.html") or not parsed.fragment:
        return False
    target = root / "research-notes/index.html"
    if not target.is_file():
        return False
    source = target.read_text(encoding="utf-8")
    if "const rows=" not in source or "a.id=r[0]" not in source:
        return False
    try:
        rows, _ = json.JSONDecoder().raw_decode(source.split("const rows=",1)[1].lstrip())
        return isinstance(rows,list) and any(isinstance(row,list) and row and row[0]==unquote(parsed.fragment) for row in rows)
    except (ValueError,TypeError):
        return False

def validate_catalogue_link(raw, row, root):
    key = row["id"]
    url, parsed = safe_catalogue_url(raw, key)
    if parsed.hostname == SITE_HOST:
        # Validate the file and anchor, allowing the actual register's generated IDs.
        if dynamic_register_fragment(root, parsed):
            local_target(root, url.split("#",1)[0])
        else:
            local_target(root, url)
    elif parsed.hostname == "doi.org" and parsed.path.lower().startswith("/10.5281/zenodo."):
        require(row.get("verification_status")=="verified" and row.get("doi") and
                url=="https://doi.org/"+row["doi"], key+": unrelated or unverified archive DOI link")
    elif parsed.hostname == "zenodo.org":
        require(url==row.get("url") and re.fullmatch(r"https://zenodo\.org/records/[1-9][0-9]*",url),
                key+": unrelated or noncanonical archive link")
    return url

def validate_catalogue_metadata(r, root):
    key = r["id"]
    require(isinstance(key,str) and re.fullmatch(ID_PATTERN,key), "Invalid citation ID")
    for field in ("title","creator","publication_status","label_en","label_de"):
        require(single_line(r.get(field)), key+": required metadata missing or multiline: "+field)
    for field in ("citation_note","version","website_version","publication_status_en","publication_status_de"):
        if r.get(field) is not None:
            require(single_line(r[field]), key+": invalid or multiline citation metadata: "+field)
    if r.get("report_date") is not None:
        value = r["report_date"]
        require(isinstance(value,str) and re.fullmatch(r"\d{4}-\d{2}-\d{2}",value),
                key+": invalid report date")
        date.fromisoformat(value)
    for field in ("report_url","report_url_de","validation_protocol_url","validation_protocol_url_de"):
        if r.get(field):
            absolute, parsed = safe_catalogue_url(r[field], key)
            require(absolute==r[field] and parsed.hostname==SITE_HOST,key+": report/protocol URL must be local and absolute")
            local_target(root,absolute)
    for lang in ("en","de"):
        groups = r.get("catalog_link_groups_"+lang,[])
        require(isinstance(groups,list), key+": invalid catalogue link groups")
        seen = set()
        for group in groups:
            require(isinstance(group,dict) and isinstance(group.get("links"),list) and bool(group["links"]),
                    key+": empty or malformed catalogue link group")
            if group.get("suffix") is not None:
                require(single_line(group["suffix"]),key+": invalid catalogue group suffix")
            for link in group["links"]:
                require(isinstance(link,dict) and single_line(link.get("label")), key+": missing catalogue link label")
                target = validate_catalogue_link(link.get("url"),r,root)
                require(target not in seen,key+": duplicate catalogue target: "+target)
                seen.add(target)

def validate_metadata(r, root):
    rid = r["id"]
    match = re.fullmatch(r"https://orcid\.org/(\d{4}-\d{4}-\d{4}-\d{3}[\dX])", r.get("orcid", ""))
    require(match is not None, rid + ": invalid ORCID format")
    digits = match.group(1).replace("-", "")
    total = 0
    for digit in digits[:-1]:
        total = (total + int(digit)) * 2
    check = (12 - total % 11) % 11
    require(digits[-1] == ("X" if check == 10 else str(check)), rid + ": invalid ORCID checksum")
    require(r["creator"]=="Marcel Molitor" and r["orcid"]=="https://orcid.org/0009-0001-4573-3131",
            rid + ": author identity differs from single-author citation schema")
    for field in ("report_url", "report_url_de"):
        if field == "report_url_de" and not r.get(field):
            continue  # historical monolingual record; approval gate handles new versions
        local_target(root, r[field])
    status = r.get("license_status")
    require(status in {"verified", "review_required"}, rid + ": invalid license status")
    if status == "verified":
        require(isinstance(r.get("license"), str) and r["license"].strip(), rid + ": verified license missing")
        require(r["verification_status"] == "verified" and r.get("verification_source"),
                rid + ": license verification evidence missing")


def validate_registry_metadata(records, root):
    """Metadata checks run before generation and cannot be disabled by python -O."""
    ids, dois = set(), set()
    for r in records:
        rid = r["id"]
        require(isinstance(rid,str) and re.fullmatch(ID_PATTERN,rid),"Invalid citation ID")
        require(rid not in ids, "Duplicate publication ID: " + rid)
        ids.add(rid)
        require(r["verification_status"] in {"pending", "verified"}, rid + ": invalid verification status")
        require(isinstance(r["peer_reviewed"], bool), rid + ": invalid peer review flag")
        require(all(isinstance(r.get(k), str) and r[k].strip()
                    for k in ("title", "publication_status", "creator")), rid + ": required metadata missing")
        validate_metadata(r, root)
        validate_catalogue_metadata(r, root)
        if r.get("url"):
            u = urlparse(r["url"])
            require(u.scheme == "https" and bool(u.netloc), rid + ": invalid archive URL")
            require(re.fullmatch(r"https://zenodo\.org/records/[1-9][0-9]*",r["url"]),rid+": invalid canonical Zenodo record URL")
            validate_catalogue_link(r["url"], r, root)
        if r.get("candidate_doi"):
            require(not r.get("doi"), rid + ": candidate DOI must not be a verified DOI")
            require(isinstance(r["candidate_doi"],str) and re.fullmatch(DOI_PATTERN,r["candidate_doi"]),rid+": invalid candidate DOI")
            if r.get("url"):
                require(r["url"]=="https://zenodo.org/records/"+r["candidate_doi"].rsplit(".",1)[1],rid+": candidate DOI and archive URL differ")
        if r.get("doi"):
            require(r["verification_status"] == "verified", rid + ": unverified DOI")
            doi = r["doi"]
            require(re.fullmatch(DOI_PATTERN, doi) is not None, rid + ": invalid Zenodo DOI")
            require(doi not in dois, rid + ": duplicate DOI")
            dois.add(doi)
            expected = "https://zenodo.org/records/" + doi.rsplit(".", 1)[1]
            require(r.get("url") == expected, rid + ": DOI and canonical Zenodo record URL differ")
        if r["verification_status"] == "verified":
            require(r.get("verified_on") and r.get("verification_source") and r.get("doi"),
                    rid + ": verification evidence missing")


def validate_registry(records, root):
    validate_releases(records, root)
    validate_registry_metadata(records, root)


def main():
    root = Path(__file__).resolve().parents[1]
    records = json.loads((root / "research-notes/publications.json").read_text(encoding="utf-8"))["publications"]
    validate_registry(records, root)
    for page in ("index.html", "de.html"):
        html = (root / page).read_text(encoding="utf-8")
        require("/research-notes/publications.json" in html, page + ": publication registry link missing")
        require("/research-notes/PUBLICATION-PROTOCOL.md" in html, page + ": publication protocol link missing")
    validate_catalogue_outputs(records, root)
    print(f"Publication registry: {len(records)} entries; local checks passed. External metadata not verified by this test.")


if __name__ == "__main__":
    main()
