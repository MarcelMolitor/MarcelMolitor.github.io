"""Offline regression tests for provider identity and batch coverage."""
import io
import json
import unittest
from unittest.mock import patch
from audit_source_status import audit_pubmed, audit_pmid, audit, classify, search_pmids
from run_inventory_audit import validate_coverage, plan

DOI = "10.1000/example"

def article(pmid, doi=DOI, pubtype="Journal Article"):
    types = f"<PublicationTypeList><PublicationType>{pubtype}</PublicationType></PublicationTypeList>" if pubtype else ""
    return f'<PubmedArticle><MedlineCitation><PMID>{pmid}</PMID><Article>{types}</Article></MedlineCitation><PubmedData><ArticleIdList><ArticleId IdType="doi">{doi}</ArticleId></ArticleIdList></PubmedData></PubmedArticle>'

def xml(*articles):
    return io.BytesIO(("<PubmedArticleSet>"+"".join(articles)+"</PubmedArticleSet>").encode())

class SourceTests(unittest.TestCase):
    def lookup(self, ids, count, *articles):
        search = io.BytesIO(json.dumps({"esearchresult":{"idlist":ids,"count":str(count)}}).encode())
        with patch("audit_source_status.urlopen", side_effect=[search,xml(*articles)]), patch("audit_source_status.time.sleep"):
            return audit_pubmed(DOI)

    def test_exact_complete_doi_match(self):
        r=self.lookup(["12","34"],2,article("34","10.1000/other"),article("12"))
        self.assertEqual((r["status"],r["pmid"]),("no_update_reported_not_clearance","12"))

    def test_partial_or_unexpected_results_are_unverified(self):
        for articles in [(article("12"),),(article("12"),article("56")),(article("12"),article("12"))]:
            with self.subTest(articles=articles):
                self.assertEqual(self.lookup(["12","34"],2,*articles)["status"],"unverified")

    def test_missing_types_and_ambiguous_doi(self):
        self.assertEqual(self.lookup(["12"],1,article("12",pubtype=""))["status"],"unverified")
        self.assertEqual(self.lookup(["12","34"],2,article("12"),article("34"))["status"],"unverified")

    def test_bad_search_counts_and_identifiers(self):
        for ids,count in [(["12"],2),(["12","34"],1),(["12","12"],2),(["0"],1),(["012"],1)]:
            with self.subTest(ids=ids,count=count), self.assertRaises(ValueError):
                search_pmids({"idlist":ids,"count":count})

    def test_pmid_exact_identity_and_retraction(self):
        with patch("audit_source_status.urlopen",return_value=xml(article("12",pubtype="Retracted Publication"))),patch("audit_source_status.time.sleep"):
            self.assertEqual(audit_pmid("12")["status"],"retraction_or_withdrawal_flag")
        with patch("audit_source_status.urlopen",return_value=xml(article("12"),article("34"))),patch("audit_source_status.time.sleep"):
            self.assertEqual(audit_pmid("12")["status"],"unverified")

    def test_crossref_outgoing_update_requires_review(self):
        self.assertEqual(classify({"update-to":[{"type":"retraction"}]}),"update_requires_review")
        for payload in [{"updated-by":[None]},{"update-to":"invalid"}]:
            with self.assertRaises(ValueError):classify(payload)

    def test_crossref_doi_mismatch(self):
        with patch("audit_source_status.urlopen",return_value=io.BytesIO(b'{"message":{"DOI":"10.1000/wrong"}}')):
            self.assertEqual(audit(DOI)["status"],"unverified")

class CoverageTests(unittest.TestCase):
    def setUp(self):
        self.selected={("pmid","12"),("doi",DOI)}
        self.rows=[{"identifier":x,"crossref":{"status":"unverified"},"pubmed":{"status":"unverified"}} for x in ["PMID:12","DOI:"+DOI]]

    def test_exact_coverage_even_if_unverified(self):
        self.assertTrue(validate_coverage(self.selected,self.rows))

    def test_missing_duplicate_unexpected_rejected(self):
        for rows in [self.rows[:1],self.rows+[self.rows[0]],self.rows+[{"identifier":"PMID:999"}]]:
            with self.assertRaises(ValueError):validate_coverage(self.selected,rows)

    def test_unknown_status_rejected(self):
        self.rows[0]["crossref"]["status"]="cleared"
        with self.assertRaises(ValueError):validate_coverage(self.selected,self.rows)

    def test_invalid_batch_parameters(self):
        with self.assertRaises(ValueError):plan({"sources":[]},0,0)

if __name__=="__main__":
    unittest.main()
