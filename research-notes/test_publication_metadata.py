"""Fail-closed metadata regression tests, no network or publication writes."""
import tempfile
import unittest
from pathlib import Path
from validate_publications import validate_registry_metadata


class MetadataTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        (self.root / "report.html").write_text('<h1 id="en">EN</h1><h1 id="de">DE</h1>',encoding="utf-8")
        self.r = dict(id="TEST-001", title="Synthetic", publication_status="Exploratory", creator="Marcel Molitor",
                      orcid="https://orcid.org/0009-0001-4573-3131",
                      report_url="https://marcelmolitor.github.io/report.html#en",
                      report_url_de="https://marcelmolitor.github.io/report.html#de",
                      verification_status="verified", peer_reviewed=False, license_status="verified",
                      license="CC BY 4.0", verified_on="2026-12-16", verification_source="fixture",
                      doi="10.5281/zenodo.123", url="https://zenodo.org/records/123")

    def check(self, **changes):
        validate_registry_metadata([self.r | changes], self.root)

    def test_valid(self):
        self.check()

    def test_wrong_orcid_checksum(self):
        with self.assertRaisesRegex(ValueError,"checksum"):
            self.check(orcid="https://orcid.org/0009-0001-4573-3132")

    def test_bad_report_fragment(self):
        with self.assertRaisesRegex(ValueError,"fragment"):
            self.check(report_url="https://marcelmolitor.github.io/report.html#missing")

    def test_report_escape(self):
        with self.assertRaisesRegex(ValueError,"outside repository"):
            self.check(report_url="https://marcelmolitor.github.io/%2e%2e/report.html")

    def test_wrong_zenodo_host(self):
        with self.assertRaisesRegex(ValueError,"canonical Zenodo"):
            self.check(url="https://example.org/records/123")

    def test_wrong_zenodo_record(self):
        with self.assertRaisesRegex(ValueError,"canonical Zenodo"):
            self.check(url="https://zenodo.org/records/456")

    def test_duplicate_doi(self):
        with self.assertRaisesRegex(ValueError,"duplicate DOI"):
            validate_registry_metadata([self.r, self.r | {"id":"TEST-002"}],self.root)

    def test_unverified_doi(self):
        with self.assertRaisesRegex(ValueError,"unverified DOI"):
            self.check(verification_status="pending",license_status="review_required")

    def test_candidate_conflict(self):
        with self.assertRaisesRegex(ValueError,"candidate DOI"):
            self.check(candidate_doi="10.5281/zenodo.456")

    def test_missing_verified_license(self):
        with self.assertRaisesRegex(ValueError,"license missing"):
            self.check(license="")

    def test_invalid_peer_review_flag(self):
        with self.assertRaisesRegex(ValueError,"peer review"):
            self.check(peer_reviewed="false")

    def test_blank_title(self):
        with self.assertRaisesRegex(ValueError,"metadata missing"):
            self.check(title="   ")

    def test_unverified_pending_without_doi(self):
        self.check(verification_status="pending",license_status="review_required",doi=None,
                   url=None,verification_source=None,verified_on=None)


if __name__ == "__main__":
    unittest.main()
