import json
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlparse
import re
from publication_release_gate import validate_releases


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


def validate_metadata(r, root):
    rid = r['id']
    match = re.fullmatch(r'https://orcid\.org/(\d{4}-\d{4}-\d{4}-\d{3}[\dX])', r.get('orcid', ''))
    assert match, (rid, 'invalid ORCID format')
    digits = match.group(1).replace('-', '')
    total = 0
    for digit in digits[:-1]:
        total = (total + int(digit)) * 2
    check = (12 - total % 11) % 11
    assert digits[-1] == ('X' if check == 10 else str(check)), (rid, 'invalid ORCID checksum')
    if r.get('report_url_de'):
        u = urlparse(r['report_url_de'])
        assert u.scheme == 'https' and u.netloc == 'marcelmolitor.github.io', (rid, 'invalid German report URL')
        path = (root / u.path.lstrip('/')).resolve()
        assert path.is_relative_to(root.resolve()), (rid, 'report path outside repository')
        assert (path / 'index.html' if path.is_dir() else path).is_file(), path
    status = r.get('license_status')
    assert status in {'verified', 'review_required'}, (rid, 'invalid license status')
    if status == 'verified':
        assert isinstance(r.get('license'), str) and r['license'].strip(), (rid, 'verified license missing')
        assert r['verification_status'] == 'verified' and r.get('verification_source'), (rid, 'license verification evidence missing')

root = Path(__file__).resolve().parents[1]
records = json.loads((root / "research-notes/publications.json").read_text(encoding="utf-8"))["publications"]
validate_releases(records, root)
ids, dois = set(), set()
for r in records:
    validate_metadata(r, root)
    assert r["id"] not in ids, r["id"]
    ids.add(r["id"])
    assert r["verification_status"] in {"pending", "verified"}, r["id"]
    assert isinstance(r["peer_reviewed"], bool), r["id"]
    assert r["title"] and r["publication_status"] and r["creator"], r["id"]
    for field in ("url", "report_url"):
        if field == "url" and not r.get(field):
            continue
        u = urlparse(r[field])
        assert u.scheme == "https", (r["id"], field)
        if field == "report_url":
            assert u.netloc == "marcelmolitor.github.io", r["id"]
            path = root / u.path.lstrip("/")
            assert (path / "index.html" if path.is_dir() else path).is_file(), path
    if r.get("candidate_doi"):
        assert not r.get("doi"), r["id"]
    if r.get("doi"):
        assert r["verification_status"] == "verified", r["id"]
        doi = r["doi"]
        assert re.fullmatch(r"10\.5281/zenodo\.\d+", doi), doi
        assert doi not in dois, doi
        dois.add(doi)
        assert r["url"].endswith("/" + doi.rsplit(".", 1)[1]), doi
    if r["verification_status"] == "verified":
        assert r.get("verified_on") and r.get("verification_source") and r.get("doi"), r["id"]
for page in ("index.html", "de.html"):
    html = (root / page).read_text(encoding="utf-8")
    assert "/research-notes/publications.json" in html, page
    assert "/research-notes/PUBLICATION-PROTOCOL.md" in html, page
validate_catalogue_outputs(records, root)
print(f"Publication registry: {len(records)} entries; local checks passed. External metadata not verified by this test.")
