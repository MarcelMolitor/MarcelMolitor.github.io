import json
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlparse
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
        require(rid not in ids, "Duplicate publication ID: " + rid)
        ids.add(rid)
        require(r["verification_status"] in {"pending", "verified"}, rid + ": invalid verification status")
        require(isinstance(r["peer_reviewed"], bool), rid + ": invalid peer review flag")
        require(all(isinstance(r.get(k), str) and r[k].strip()
                    for k in ("title", "publication_status", "creator")), rid + ": required metadata missing")
        validate_metadata(r, root)
        if r.get("url"):
            u = urlparse(r["url"])
            require(u.scheme == "https" and bool(u.netloc), rid + ": invalid archive URL")
        if r.get("candidate_doi"):
            require(not r.get("doi"), rid + ": candidate DOI must not be a verified DOI")
        if r.get("doi"):
            require(r["verification_status"] == "verified", rid + ": unverified DOI")
            doi = r["doi"]
            require(re.fullmatch(r"10\.5281/zenodo\.\d+", doi) is not None, rid + ": invalid Zenodo DOI")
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
