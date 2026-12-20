import unittest
from sync_publication_surfaces import update_hypothesis_navigation


class NavigationTests(unittest.TestCase):
    def setUp(self):
        self.hyp = {"id":"P1","type":"hypothesis","project_id":"P1"}
        self.pub = {"id":"PUB-P1","type":"publication","publication_id":"R1","project_id":"P1"}
        self.data = {"id":"D1","type":"data","project_id":"P1","de":"Quelldaten","en":"Source data"}

    def card(self, lang="en"):
        page = "data-de.html" if lang=="de" else "data.html"
        return ('<article id="P1" data-type="hypothesis"><h3>Unchanged scientific text</h3>'
                f'<p class="research-record-links"><a href="/research-notes/?lang={lang}#P1">Project</a> · '
                f'<a href="/research-fields/{page}?q=P1&amp;type=data#data-catalogue">Find data</a></p></article>')

    def test_no_data_dead_end(self):
        out=update_hypothesis_navigation(self.card(),[self.hyp],"en")
        self.assertNotIn("?q=",out)
        self.assertIn("Unchanged scientific text",out)

    def test_direct_data_and_publication(self):
        out=update_hypothesis_navigation(self.card(),[self.hyp,self.pub,self.data],"en")
        self.assertIn("publications.html#R1",out)
        self.assertIn("data.html?q=D1&amp;type=data",out)
        self.assertNotIn("?q=P1",out)
        self.assertIn("Source data",out)

    def test_german_and_idempotent(self):
        entries=[self.hyp,self.pub,self.data]
        out=update_hypothesis_navigation(self.card("de"),entries,"de")
        self.assertIn("publications-de.html#R1",out)
        self.assertIn("data-de.html?q=D1",out)
        self.assertIn("Quelldaten",out)
        self.assertEqual(update_hypothesis_navigation(out,entries,"de"),out)

    def test_deduplicate_explicit_publication(self):
        out=update_hypothesis_navigation(self.card(),[self.hyp|{"publication_id":"R1"},self.pub],"en")
        self.assertEqual(out.count("publications.html#R1"),1)

    def test_unrelated_data_not_linked(self):
        out=update_hypothesis_navigation(self.card(),[self.hyp,self.data|{"project_id":"P2"}],"en")
        self.assertNotIn("?q=",out)

    def test_unmanaged_link_preserved_by_blocking(self):
        bad=self.card().replace("Find data</a>","Find data</a> · <a href=\"/other\">Other</a>")
        with self.assertRaisesRegex(ValueError,"Unmanaged"):
            update_hypothesis_navigation(bad,[self.hyp],"en")


if __name__=="__main__":
    unittest.main()
