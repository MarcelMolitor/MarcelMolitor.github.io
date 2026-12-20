"""Check bilingual protocol source links and their pinned Git objects."""
import argparse
from html.parser import HTMLParser
from pathlib import Path
import re
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
PAGES = ("research-notes/protocols-evidence-de.html",
         "research-notes/protocols-evidence.html")
PREFIX = "https://github.com/MarcelMolitor/MarcelMolitor.github.io/blob/"
PIN = re.compile(re.escape(PREFIX) + r"([0-9a-f]{40})/(research/[A-Za-z0-9_./-]+\.md)")
GOVERNANCE = "protocol-governance"


class Records(HTMLParser):
    def __init__(self):
        super().__init__()
        self.records = {}
        self.active = None
        self.errors = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        record = a.get("id")
        if (tag == "article" and "record" in (a.get("class") or "").split()
                or tag == "section" and record == GOVERNANCE):
            if not record or record in self.records or self.active:
                self.errors.append(f"Missing, duplicate or nested record ID: {record}")
            else:
                self.active = (tag, record)
                self.records[record] = []
        if tag == "a" and self.active:
            href = a.get("href") or ""
            if href.startswith(PREFIX):
                self.records[self.active[1]].append(href)

    def handle_endtag(self, tag):
        if self.active and tag == self.active[0]:
            self.active = None


def extract(html):
    parser = Records()
    parser.feed(html)
    parser.close()
    errors = list(parser.errors)
    refs = {}
    if GOVERNANCE not in parser.records or len(parser.records) < 2:
        errors.append("Missing governance or evidence records")
    for record, links in parser.records.items():
        if len(links) != 1:
            errors.append(f"{record}: expected exactly one technical source, found {len(links)}")
            continue
        match = PIN.fullmatch(links[0])
        if not match:
            errors.append(f"{record}: source must be a version-pinned research Markdown file")
            continue
        sha, path = match.groups()
        if any(part in (".", "..", "") for part in path.split("/")):
            errors.append(f"{record}: invalid source path")
            continue
        refs[record] = (sha, path)
    return refs, errors


def compare(de, en):
    left, errors = extract(de)
    right, other_errors = extract(en)
    problems = ["DE: " + e for e in errors] + ["EN: " + e for e in other_errors]
    for record in sorted(left.keys() | right.keys()):
        if left.get(record) != right.get(record):
            problems.append(f"{record}: source differs between DE and EN")
    return left, problems


def git(root, *args):
    return subprocess.run(["git", *args], cwd=root, capture_output=True, text=True, timeout=60)


def check_objects(refs, root=ROOT, fetch_missing=True):
    errors = []
    for sha in sorted({sha for sha, _ in refs.values()}):
        if git(root, "cat-file", "-t", sha).stdout.strip() != "commit":
            if fetch_missing:
                # A shallow Actions checkout need not contain the pinned historical commit.
                result = git(root, "fetch", "--no-tags", "--depth=1", "origin", sha)
                if result.returncode:
                    errors.append(f"Cannot fetch pinned commit {sha}: {result.stderr.strip()}")
                    continue
            if git(root, "cat-file", "-t", sha).stdout.strip() != "commit":
                errors.append(f"Pinned commit unavailable: {sha}")
                continue
        for record, (ref, path) in sorted(refs.items()):
            if ref == sha and git(root, "cat-file", "-t", f"{sha}:{path}").stdout.strip() != "blob":
                errors.append(f"{record}: missing source blob {sha}:{path}")
    return errors


class Tests(unittest.TestCase):
    def fixture(self):
        link = PREFIX + "a" * 40 + "/research/source.md"
        return (f'<article class="record" id="example"><a href="{link}">source</a></article>'
                f'<section id="{GOVERNANCE}"><a href="{link}">template</a></section>')

    def test_valid(self):
        refs, errors = compare(self.fixture(), self.fixture())
        self.assertEqual(errors, [])
        self.assertEqual(len(refs), 2)

    def test_unpinned(self):
        self.assertTrue(extract(self.fixture().replace("a" * 40, "main"))[1])

    def test_missing(self):
        self.assertTrue(extract(self.fixture().replace(PREFIX, "https://example.org/"))[1])

    def test_duplicate_link(self):
        html = self.fixture().replace("</article>", self.fixture().split("</article>")[0].split(">", 1)[1] + "</article>")
        self.assertTrue(extract(html)[1])

    def test_duplicate_record(self):
        html = self.fixture()
        self.assertTrue(extract(html + html.split("</article>")[0] + "</article>")[1])

    def test_mismatch(self):
        self.assertTrue(compare(self.fixture(), self.fixture().replace("source.md", "other.md"))[1])

    def test_path_escape(self):
        self.assertTrue(extract(self.fixture().replace("research/source.md", "research/../source.md"))[1])

    def test_governance_missing(self):
        self.assertTrue(extract(self.fixture().split("</article>")[0] + "</article>")[1])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        return 0 if unittest.TextTestRunner(verbosity=2).run(
            unittest.defaultTestLoader.loadTestsFromTestCase(Tests)).wasSuccessful() else 1
    try:
        refs, errors = compare(*((ROOT / page).read_text(encoding="utf-8") for page in PAGES))
        if not errors:
            errors.extend(check_objects(refs))
    except (OSError, subprocess.TimeoutExpired) as exc:
        print(f"Evidence source check could not complete: {exc}", file=sys.stderr)
        return 1
    for error in errors:
        print(error, file=sys.stderr)
    print(f"Protocol sources: {len(refs)} records, {len(errors)} errors")
    return int(bool(errors))


if __name__ == "__main__":
    sys.exit(main())
