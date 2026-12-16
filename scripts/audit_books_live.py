"""Check actual public Pages delivery, not merely the local checkout.

Uses only the Python standard library. The reader check is an HTTP smoke test;
it does not execute JavaScript or certify visual EPUB rendering.
"""
import argparse
import concurrent.futures
import hashlib
import html.parser
import json
from pathlib import Path
import subprocess
import time
import urllib.parse
import urllib.request

BASE = "https://marcelmolitor.github.io"
ROOT = Path(__file__).resolve().parents[1]
DE = ("ecs-grundlagen.epub", "ecs-darm.epub", "ecs-rezeptoren.epub",
      "kuechenlabor-v2.epub", "gegenprobe.epub", "bildatlas.epub", "rs324420.epub")
EN = ("ecs-grundlagen-en.epub", "ecs-darm-en.epub", "ecs-rezeptoren-en.epub",
      "kuechenlabor-en.epub", "gegenprobe-en.epub", "bildatlas-en.epub", "rs324420-en.epub")
REPORT = ROOT / "books-live-report.json"
class Links(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.hrefs = []
    def handle_starttag(self, tag, attrs):
        if tag == "a":
            self.hrefs += [v for k, v in attrs if k == "href" and v]
def get(url, token):
    p = urllib.parse.urlsplit(url)
    q = urllib.parse.parse_qsl(p.query, keep_blank_values=True)
    q.append(("_molitor_book_audit", token))
    request = urllib.request.Request(
        urllib.parse.urlunsplit(p._replace(query=urllib.parse.urlencode(q))),
        headers={"User-Agent": "MOLITOR-Books-delivery-audit/1.0", "Cache-Control":"no-cache"})
    with urllib.request.urlopen(request, timeout=15) as response:
        if response.status != 200 or urllib.parse.urlsplit(response.geturl()).netloc != "marcelmolitor.github.io":
            raise ValueError(f"Unexpected response: {response.status}, {response.geturl()}")
        return response.read(10_000_001)
def checked_catalog(lang, route, books, token):
    url = BASE + route
    p = Links()
    p.feed(get(url, token).decode("utf-8"))
    links = [urllib.parse.urlsplit(urllib.parse.urljoin(url, h)) for h in p.hrefs]
    result = []
    for book in books:
        target = "/ecs-lesereihe/" + book
        download = any(x.netloc == "marcelmolitor.github.io" and x.path == target for x in links)
        readers = [x for x in links if x.netloc == "marcelmolitor.github.io"
                   and x.path == "/epub-leser/"
                   and urllib.parse.parse_qs(x.query).get("book") == [target]
                   and urllib.parse.parse_qs(x.query).get("lang") == [lang]]
        if not download or not readers:
            raise ValueError(f"Missing download or matching reader link: {lang} {book}")
        result.append((lang, book, urllib.parse.urlunsplit(readers[0])))
    return result
def checked_file(item, token):
    lang, book, reader = item
    expected = (ROOT / "ecs-lesereihe" / book).read_bytes()
    actual = get(BASE + "/ecs-lesereihe/" + book, token)
    if actual != expected:
        raise ValueError(f"Published EPUB differs from checked-out bytes: {book}")
    shell = get(reader, token).decode("utf-8")
    if "<html" not in shell.lower() or "epub" not in shell.lower():
        raise ValueError(f"Reader route did not return an EPUB reader HTML document: {book}")
    return {"language":lang, "file":book, "bytes":len(actual),
            "sha256":hashlib.sha256(actual).hexdigest(), "download_http":200,
            "reader_http":200, "exact_match":True}
def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--attempts", type=int, default=1)
    parser.add_argument("--delay", type=int, default=15)
    args = parser.parse_args()
    commit = subprocess.check_output(["git","rev-parse","HEAD"],text=True).strip()
    report = {"commit":commit, "scope":"Live HTTP and binary byte comparison; not visual rendering",
              "attempts":[], "success":False}
    for i in range(args.attempts):
        token = f"{commit[:12]}-{i}-{int(time.time())}"
        try:
            items = checked_catalog("de", "/ecs-lesereihe/", DE, token)
            items += checked_catalog("en", "/ecs-lesereihe/en.html", EN, token)
            with concurrent.futures.ThreadPoolExecutor(max_workers=7) as pool:
                results = list(pool.map(lambda item: checked_file(item,token),items))
            report["files"] = results
            report["success"] = len(results) == 14
            REPORT.write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
            print(json.dumps(report,indent=2,ensure_ascii=False))
            return
        except Exception as exc:
            report["attempts"].append({"attempt":i+1,"error":str(exc)})
            REPORT.write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
            print(f"Attempt {i+1}: {exc}",flush=True)
            if i+1 < args.attempts:
                time.sleep(args.delay)
    raise SystemExit("Live delivery could not be verified; see report.")
if __name__ == "__main__":
    main()
