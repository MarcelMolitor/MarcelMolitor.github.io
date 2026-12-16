"""Repair known legacy EPUB packaging defects without rewriting book chapters."""
from pathlib import Path
import re
import tempfile
import zipfile
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1] / "ecs-lesereihe"
BOOKS = {
    "bildatlas.epub": {"empty_date": True},
    "ecs-darm-en.epub": {"cover": "text/series-cover.xhtml"},
    "ecs-darm.epub": {"cover": "text/series-cover.xhtml", "svg": 2},
    "ecs-grundlagen.epub": {"svg": 1},
    "ecs-rezeptoren-en.epub": {"cover": "text/series-cover.xhtml"},
    "ecs-rezeptoren.epub": {"cover": "text/series-cover.xhtml", "svg": 1},
    "kuechenlabor-v2.epub": {"cover": "cover.xhtml"},
    "kuechenlabor.epub": {"empty_date": True},
}
def repair(path, rules):
    with zipfile.ZipFile(path) as src:
        assert src.testzip() is None, path
        entries = src.infolist()
        before = {e.filename: src.read(e) for e in entries}
    assert len(before) == len(entries), "Duplicate ZIP entries"
    after = before.copy()
    changes = []
    if rules.get("empty_date"):
        opf = next(n for n in before if n.endswith(".opf"))
        s = before[opf].decode("utf-8")
        new, count = re.subn(r'<dc:date id="epub-date">\s*</dc:date>', "", s)
        assert count <= 1
        if count:
            after[opf] = new.encode("utf-8")
            changes.append(opf)
    if rules.get("svg"):
        svgs = [n for n in before if re.search(r"/media/file\d+\.svg$", n)]
        assert len(svgs) == rules["svg"], (path, svgs)
        for n in svgs:
            s = before[n].decode("utf-8")
            if not re.match(r'^<svg\b[^>]*\bxmlns=', s):
                s, count = re.subn(r'^<svg\s', '<svg xmlns="http://www.w3.org/2000/svg" ', s, count=1)
                assert count == 1, n
            s = re.sub(r'\bviewbox=', 'viewBox=', s)
            if s.encode("utf-8") != before[n]:
                after[n] = s.encode("utf-8")
                changes.append(n)
            assert ET.fromstring(after[n]).tag == "{http://www.w3.org/2000/svg}svg"
    if "cover" in rules:
        nav = next(n for n in before if n.endswith("/nav.xhtml"))
        target = rules["cover"]
        assert str(Path(nav).parent / target) in before
        s = before[nav].decode("utf-8")
        if f'href="{target}"' not in s:
            label = "Cover" if "-en.epub" in path.name else "Buchcover"
            link = f'<li><a href="{target}" epub:type="cover">{label}</a></li>'
            if 'epub:type="landmarks"' in s:
                s, count = re.subn(r'(<nav\b[^>]*epub:type="landmarks"[^>]*>\s*<ol>)', lambda m: m[0] + link, s, count=1)
                assert count == 1
            else:
                assert s.count("</body>") == 1
                s = s.replace("</body>", '<nav epub:type="landmarks" id="landmarks" hidden="hidden"><ol>' + link + '</ol></nav></body>')
            after[nav] = s.encode("utf-8")
            changes.append(nav)
    if not changes:
        print(f"{path.name}: already repaired")
        return
    for n in changes:
        ET.fromstring(after[n])
    assert before["mimetype"] == b"application/epub+zip"
    with tempfile.NamedTemporaryFile(dir=path.parent, suffix=".epub", delete=False) as t:
        temp = Path(t.name)
    try:
        with zipfile.ZipFile(temp, "w") as out:
            mime = zipfile.ZipInfo("mimetype")
            mime.compress_type = zipfile.ZIP_STORED
            out.writestr(mime, after["mimetype"])
            for item in entries:
                if item.filename != "mimetype":
                    out.writestr(item, after[item.filename])
        with zipfile.ZipFile(temp) as check:
            assert check.testzip() is None
            assert check.infolist()[0].filename == "mimetype"
            assert check.infolist()[0].compress_type == zipfile.ZIP_STORED
            assert {n: check.read(n) for n in check.namelist()} == after
            assert {n for n in before if before[n] != after[n]} == set(changes)
        temp.replace(path)
    finally:
        temp.unlink(missing_ok=True)
    print(f"{path.name}: {', '.join(changes)}; {len(before)-len(changes)} entries unchanged")

if __name__ == "__main__":
    for name, rules in BOOKS.items():
        repair(ROOT / name, rules)
