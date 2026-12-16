import tempfile
import unittest
from pathlib import Path
from publication_release_gate import validate_release,validate_releases,blob_sha

class TestReleaseGate(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.root=Path(self.temp.name)
        (self.root/"report.html").write_text('<h1 id="de">DE</h1><h1 id="en">EN</h1>',encoding="utf-8")
        (self.root/"audit.html").write_text('<h1 id="de">DE</h1><h1 id="en">EN</h1>',encoding="utf-8")
        self.r={"id":"TEST-001","website_version":"1.0","label_de":"Test","label_en":"Test",
                "summary_de":"Test","summary_en":"Test","publication_status_de":"Offen","publication_status_en":"Open",
                "report_url":"https://marcelmolitor.github.io/report.html?lang=en#en",
                "report_url_de":"https://marcelmolitor.github.io/report.html?lang=de#de",
                "validation_protocol_url":"https://marcelmolitor.github.io/audit.html?lang=en#en",
                "validation_protocol_url_de":"https://marcelmolitor.github.io/audit.html?lang=de#de"}
        self.r["website_release"]={"status":"approved","approved_by":"Marcel Molitor","approved_on":"2026-12-16",
            "version":"1.0","scope":"website_and_catalogue","approval_reference":"Synthetic test fixture only",
            "git_blobs":{p:blob_sha(self.root/p) for p in ("report.html","audit.html")}}
    def tearDown(self):
        self.temp.cleanup()
    def test_valid(self):
        validate_release(self.r,self.root)
    def test_missing_approval(self):
        self.r.pop("website_release")
        with self.assertRaises(ValueError): validate_release(self.r,self.root)
    def test_version_change(self):
        self.r["website_version"]="2.0"
        with self.assertRaises(ValueError): validate_release(self.r,self.root)
    def test_file_change(self):
        (self.root/"report.html").write_text('<h1 id="de">changed</h1><h1 id="en">EN</h1>')
        with self.assertRaises(ValueError): validate_release(self.r,self.root)
    def test_missing_fragment(self):
        self.r["report_url_de"]+="missing"
        with self.assertRaises(ValueError): validate_release(self.r,self.root)
    def test_new_legacy_rejected(self):
        self.r["website_release"]={"status":"existing_public"}
        with self.assertRaises(ValueError): validate_release(self.r,self.root)
    def test_duplicate(self):
        with self.assertRaises(ValueError): validate_releases([self.r,self.r],self.root)

if __name__=="__main__":
    unittest.main()
