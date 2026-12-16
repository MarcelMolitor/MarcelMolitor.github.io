#!/usr/bin/env python3
"""Normalize browser favicons on tracked website HTML documents."""
import argparse
import pathlib
import re
import subprocess

ICON = '<link rel="icon" type="image/svg+xml" href="/molitor-logo.svg?v=1">'
HEAD = re.compile(r'<head\b[^>]*>[\s\S]*?</head\s*>', re.I)
LINK = re.compile(r'<link\b[^>]*>', re.I)
REL = re.compile(r"""\brel\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s>]+))""", re.I)

def is_icon(tag):
    match = REL.search(tag)
    return bool(match and "icon" in next(v for v in match.groups() if v is not None).lower().split())

def normalize_head(match):
    head = match.group()
    icons = [m.group() for m in LINK.finditer(head) if is_icon(m.group())]
    if icons == [ICON]:
        return head
    head = LINK.sub(lambda m: "" if is_icon(m.group()) else m.group(), head)
    return re.sub(r'<head\b[^>]*>', lambda m: m.group() + "\n" + ICON, head, count=1, flags=re.I)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--fix", action="store_true")
    args = parser.parse_args()
    assert pathlib.Path("molitor-logo.svg").is_file(), "Canonical favicon missing"
    changed = []
    checked = 0
    for raw in subprocess.check_output(["git", "ls-files", "-z", "--", "*.html"]).split(b"\0"):
        if not raw:
            continue
        path = pathlib.Path(raw.decode("utf-8"))
        if re.fullmatch(r"google[0-9a-f]+\.html", path.name, re.I):
            continue
        original = path.read_bytes()
        text = original.decode("utf-8")
        if not HEAD.search(text):
            continue
        checked += 1
        updated = HEAD.sub(normalize_head, text, count=1)
        if updated != text:
            changed.append(str(path))
            if args.fix:
                path.write_bytes(updated.encode("utf-8"))
    print(f"Checked {checked} HTML documents; {'normalized' if args.fix else 'noncompliant'}: {len(changed)}")
    for path in changed:
        print(path)
    return 0 if args.fix or not changed else 1

if __name__ == "__main__":
    raise SystemExit(main())
