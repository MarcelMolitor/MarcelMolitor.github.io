"""Fail-closed metadata regression tests, no network or publication writes."""
import tempfile
import unittest
from pathlib import Path
from validate_publications import validate_registry_metadata
from generate_publications import bib_text


class MetadataTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        (self.root / "report.html").write_text('<h1 id="en">EN</h1><h1 id="de">DE</h1>',encoding="utf-8")
        self.r = dict(id="TEST-001", title="Synthetic", publication_status="Exploratory", creator="Marcel Molitor",
                      label_en="Synthetic", label_de="Synthetisch",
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


    def link(self, url, label="Source"):
        self.check(catalog_link_groups_en=[{"links":[{"url":url,"label":label}]}])

    def test_valid_local_and_external_links(self):
        self.link("/report.html#en")
        self.link("https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE123")
        self.link("https://doi.org/"+self.r["doi"])

    def test_unsafe_links_rejected(self):
        for url in ("javascript:alert(1)", "data:text/html,test", "http://example.org",
                    "//example.org/x", "https://user@example.org/path", "https://example.org/a\nb",
                    "https://example.org/{x}", "https://example.org\\bad"):
            with self.subTest(url=url), self.assertRaises(ValueError):
                self.link(url)

    def test_missing_local_link_or_fragment(self):
        for url in ("/missing.html","/report.html#absent"):
            with self.subTest(url=url), self.assertRaises(ValueError):
                self.link(url)

    def test_dynamic_register_validates_actual_ids(self):
        folder=self.root/"research-notes"
        folder.mkdir()
        (folder/"index.html").write_text('<script>const rows=[["MOL-TEST-1"]]; a.id=r[0]</script>',encoding="utf-8")
        self.link("/research-notes/?lang=en#MOL-TEST-1")
        with self.assertRaises(ValueError):
            self.link("/research-notes/?lang=en#MOL-TEST-2")

    def test_unrelated_archive_links_rejected(self):
        for url in ("https://doi.org/10.5281/zenodo.999","https://zenodo.org/records/999"):
            with self.subTest(url=url), self.assertRaises(ValueError):
                self.link(url)

    def test_duplicate_relative_absolute_link_rejected(self):
        links=[{"url":"/report.html#en","label":"A"},{"url":"https://marcelmolitor.github.io/report.html#en","label":"B"}]
        with self.assertRaisesRegex(ValueError,"duplicate catalogue target"):
            self.check(catalog_link_groups_en=[{"links":links}])

    def test_malformed_groups_and_blank_label(self):
        for value in (None, {}, [{"links":[]}], [{"links":[{"url":"/report.html","label":" "}]}]):
            with self.subTest(value=value), self.assertRaises(ValueError):
                self.check(catalog_link_groups_en=value)

    def test_citation_id_and_multiline_fields(self):
        for change in ({"id":"BAD,ID"}, {"title":"Title\nER  - "},
                       {"citation_note":"Note\nDO  - 10.1/test"}, {"label_de":" "},{"report_date":"2026-02-30"}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                self.check(**change)

    def test_missing_protocol_link(self):
        with self.assertRaises(ValueError):
            self.check(validation_protocol_url="https://marcelmolitor.github.io/absent.html")

    def test_single_author_identity_cannot_silently_change(self):
        for change in ({"creator":"Other author"},{"orcid":"https://orcid.org/0000-0002-1825-0097"}):
            with self.subTest(change=change), self.assertRaisesRegex(ValueError,"author identity"):
                self.check(**change)

    def test_bibtex_preserves_special_characters(self):
        self.assertEqual(bib_text(r"Ca_{2+} & 5% \ test"),r"Ca\_\{2+\} \& 5\% \textbackslash{} test")

class PublicationMetricsAssetTests(unittest.TestCase):
    def test_generator_tracks_renderer_bytes_in_both_languages(self):
        import generate_publications as generator
        from publication_release_gate import blob_sha
        from unittest.mock import patch
        with tempfile.TemporaryDirectory() as directory:
            folder=Path(directory)
            for lang in ("en","de"):
                template="publication-template-"+lang+".txt"
                (folder/template).write_bytes((generator.FOLDER/template).read_bytes())
            renderer=folder/"publication-metrics.js"
            renderer.write_bytes(b"first renderer")
            with patch.object(generator,"FOLDER",folder):
                first=generator.outputs([])
                version1=blob_sha(renderer)[:12]
                renderer.write_bytes(b"second renderer")
                second=generator.outputs([])
                version2=blob_sha(renderer)[:12]
            self.assertNotEqual(version1, version2)
            for name in ("publications.html","publications-de.html"):
                with self.subTest(page=name):
                    self.assertEqual(first[name].count('src="publication-metrics.js?v='+version1+'"'),1)
                    self.assertEqual(second[name].count('src="publication-metrics.js?v='+version2+'"'),1)
                    self.assertEqual(first[name].replace(version1,version2),second[name])
            for name in ("publications.bib","publications.ris"):
                self.assertEqual(first[name],second[name])

    def test_generator_rejects_missing_or_duplicate_metrics_placeholder(self):
        import generate_publications as generator
        from unittest.mock import patch
        with tempfile.TemporaryDirectory() as directory:
            folder=Path(directory)
            (folder/"publication-metrics.js").write_bytes(b"renderer")
            valid = '<script src="publication-metrics.js?v=@@METRICS_VERSION@@"></script>'
            (folder/"publication-template-en.txt").write_text(valid,encoding="utf-8")
            for invalid in (valid.replace("@@METRICS_VERSION@@","obsolete"), valid+"@@METRICS_VERSION@@"):
                (folder/"publication-template-de.txt").write_text(invalid,encoding="utf-8")
                with self.subTest(template=invalid), patch.object(generator,"FOLDER",folder), self.assertRaisesRegex(ValueError,"metrics version placeholder"):
                    generator.outputs([])


if __name__ == "__main__":
    unittest.main()
