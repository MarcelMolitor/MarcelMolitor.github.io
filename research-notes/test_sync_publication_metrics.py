import unittest
from unittest.mock import patch
from sync_publication_metrics import match_orcid, orcid_dois, build_snapshot, association_key, ORCID

VERSION = "10.5281/zenodo.123"
CONCEPT = "10.5281/zenodo.122"

class OrcidMatchTests(unittest.TestCase):
    def test_version(self):
        self.assertEqual(match_orcid(VERSION, {VERSION}, CONCEPT), ("present", "version"))

    def test_concept(self):
        self.assertEqual(match_orcid(VERSION, {CONCEPT}, CONCEPT), ("present", "concept"))

    def test_unrelated(self):
        self.assertEqual(match_orcid(VERSION, {"10.5281/zenodo.999"}, CONCEPT), ("not_publicly_found", None))

    def test_missing_concept(self):
        self.assertEqual(match_orcid(VERSION, {CONCEPT}), ("not_publicly_found", None))

    def test_invalid_concept(self):
        self.assertEqual(match_orcid(VERSION, {"invalid"}, "invalid"), ("not_publicly_found", None))

    def test_relationship_and_normalization(self):
        identifiers = [
            {"external-id-type": "DOI", "external-id-relationship": "self",
             "external-id-value": "https://doi.org/" + VERSION},
            {"external-id-type": "doi", "external-id-relationship": "part-of",
             "external-id-value": CONCEPT}
        ]
        data = {"group": [{"work-summary": [{"external-ids": {"external-id": identifiers}}]}]}
        self.assertEqual(orcid_dois(data), {VERSION})

class SnapshotTests(unittest.TestCase):
    NOW = "2026-12-20T12:00:00+00:00"
    PRIOR = "2026-12-19T12:00:00+00:00"

    def setUp(self):
        self.row = {"id":"MOL-PUB-TEST", "doi":VERSION, "title":"Test study", "label_en":"Test", "label_de":"Test", "verification_status":"verified"}
        self.raw = {"id":123,"doi":VERSION,"conceptdoi":CONCEPT,
                    "metadata":{"title":"Test study","creators":[{"orcid":ORCID}]},
                    "stats":{"views":10,"downloads":5,"unique_views":8,"unique_downloads":4}}
        self.prior = {"id":self.row["id"], "doi":VERSION, "association_key":association_key(self.row),
                      "zenodo_status":"ok","stats":{"views":9,"downloads":4},"stats_checked_at":self.PRIOR}

    def run_snapshot(self, raw=None, error=None, old=None, rows=None, orcid=None, orcid_error=None):
        with patch("sync_publication_metrics.request",return_value=self.raw if raw is None else raw,side_effect=error) as request_mock, patch(
            "sync_publication_metrics.get_orcid",return_value={CONCEPT} if orcid is None else orcid,side_effect=orcid_error):
            data,errors=build_snapshot([self.row] if rows is None else rows, {"records":[self.prior]} if old is None else old,self.NOW)
            if data["records"]:
                request_mock.assert_called_with("GET","/api/records/123",token=False)
            return data["records"][0],errors

    def test_verified_fresh_and_concept(self):
        r,e=self.run_snapshot()
        self.assertEqual((r["zenodo_status"],r["orcid_status"],r["orcid_match_type"],e),("ok","present","concept",0))
        self.assertEqual(r["association_key"],association_key(self.row))
        self.assertEqual(r["stats_checked_at"],self.NOW)
        self.assertEqual(r["stats"]["views"],10)

    def test_network_failure_keeps_verified_cache_only(self):
        for error in [RuntimeError("Zenodo network request failed; inspect record before retrying writes"),RuntimeError("Zenodo GET returned HTTP 503; inspect record before retrying writes"),RuntimeError("Zenodo GET returned HTTP 429; inspect record before retrying writes"),TimeoutError()]:
            with self.subTest(error=error):
                r,e=self.run_snapshot(error=error)
                self.assertEqual((r["zenodo_status"],r["stats"],r["stats_checked_at"],e),("stale",self.prior["stats"],self.PRIOR,1))
                self.assertEqual(r["orcid_status"],"unavailable")

    def test_missing_legacy_fingerprint_no_cache(self):
        old={**self.prior};old.pop("association_key")
        r,e=self.run_snapshot(error=TimeoutError(),old={"records":[old]})
        self.assertEqual((r["zenodo_status"],r["stats"],r["stats_checked_at"],e),("unavailable",{},None,1))

    def test_registry_reassociation_no_cache(self):
        for change in [{"title":"Other study"},{"id":"MOL-PUB-OTHER"}]:
            with self.subTest(change=change):
                r,e=self.run_snapshot(error=TimeoutError(),rows=[{**self.row,**change}])
                self.assertEqual((r["zenodo_status"],r["stats"],e),("unavailable",{},1))

    def test_doi_title_author_record_mismatches_clear_cache(self):
        for raw in [{**self.raw,"doi":"10.5281/zenodo.999"},{**self.raw,"id":999},
                    {**self.raw,"metadata":{"title":"Different","creators":[{"orcid":ORCID}]}},
                    {**self.raw,"metadata":{"title":"Test study","creators":[]}}]:
            with self.subTest(raw=raw):
                r,e=self.run_snapshot(raw=raw,orcid={VERSION})
                self.assertEqual((r["zenodo_status"],r["stats"],r["stats_checked_at"],r["orcid_status"],e),("association_review",{},None,"unavailable",1))

    def test_not_found_never_reuses_cache(self):
        r,e=self.run_snapshot(error=RuntimeError("Zenodo GET returned HTTP 404; inspect record before retrying writes"))
        self.assertEqual((r["zenodo_status"],r["stats"],e),("unavailable",{},1))

    def test_bad_stats_never_reuses_cache(self):
        for stats in [{"views":False,"downloads":2},{"views":4,"downloads":-1},{"views":2,"downloads":1,"unique_views":3}]:
            r,e=self.run_snapshot(raw={**self.raw,"stats":stats})
            self.assertEqual((r["zenodo_status"],r["stats"],r["stats_checked_at"],e),("invalid_stats",{},None,1))

    def test_direct_orcid_match_can_survive_transient_read(self):
        r,e=self.run_snapshot(error=TimeoutError(),orcid={VERSION})
        self.assertEqual((r["orcid_status"],r["orcid_match_type"]),("present","version"))

    def test_orcid_unavailable_independent_of_fresh_stats(self):
        r,e=self.run_snapshot(orcid_error=TimeoutError())
        self.assertEqual((r["zenodo_status"],r["orcid_status"],e),("ok","unavailable",1))

    def test_wrong_timestamp_or_invalid_cache_never_shown(self):
        for old in [{**self.prior,"stats_checked_at":"broken"},{**self.prior,"stats":{"views":-1,"downloads":1}},{**self.prior,"zenodo_status":"association_review"}]:
            r,e=self.run_snapshot(error=TimeoutError(),old={"records":[old]})
            self.assertEqual((r["zenodo_status"],r["stats"],e),("unavailable",{},1))

    def test_duplicate_old_dois_not_reused(self):
        r,e=self.run_snapshot(error=TimeoutError(),old={"records":[self.prior,self.prior]})
        self.assertEqual((r["zenodo_status"],r["stats"],e),("unavailable",{},1))

    def test_duplicate_registry_dois_rejected_before_fetch(self):
        with patch("sync_publication_metrics.request") as request_mock:
            with self.assertRaises(ValueError):
                build_snapshot([self.row,{**self.row,"id":"another"}],{"records":[]},self.NOW)
            request_mock.assert_not_called()

if __name__ == "__main__":
    unittest.main()
