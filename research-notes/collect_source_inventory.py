"""Collect candidate source identifiers with provenance; no evidence validation."""
import argparse
import html
import json
from pathlib import Path
import re
import subprocess

DOI = re.compile(r'\b10\.\d{4,9}/[-._;()/:A-Z0-9]+', re.I)
PMID = re.compile(r'(?:pubmed\.ncbi\.nlm\.nih\.gov/|\bPMID\s*[:=]?\s*)(\d+)\b', re.I)

def normalize_doi(value):
    value = value.rstrip('.,;:')
    while value.endswith(')') and value.count(')') > value.count('('):
        value = value[:-1]
    return value.lower()

def extract(text):
    text = html.unescape(text)
    return ({normalize_doi(m.group()) for m in DOI.finditer(text)},
            {m.group(1) for m in PMID.finditer(text)})

def inventory(root):
    paths = subprocess.check_output(['git', 'ls-files', '-z', '--', 'research-notes'], cwd=root).decode().split('\0')
    records = {}
    scanned = []
    skipped = []
    for name in sorted(set(paths) - {''}):
        p = root / name
        if p.suffix.lower() not in {'.md', '.html'} and name != 'research-notes/dataset.json':
            continue
        if p.is_symlink() or not p.is_file() or p.stat().st_size > 2_000_000:
            skipped.append(name)
            continue
        text = p.read_text(encoding='utf-8')
        scanned.append(name)
        dois, pmids = extract(text)
        if name == 'research-notes/dataset.json':
            for entry in json.loads(text)['literature']:
                pmid = str(entry.get('pmid', ''))
                if re.fullmatch(r'[0-9]+', pmid):
                    pmids.add(pmid)
        for kind, values in [('doi', dois), ('pmid', pmids)]:
            for value in values:
                records.setdefault((kind, value), set()).add(name)
    return {'scope': 'tracked research-notes Markdown, HTML and dataset.json; candidate identifiers only',
            'scanned_files': scanned, 'skipped_files': skipped,
            'sources': [{'kind': k, 'identifier': v, 'files': sorted(files), 'status': 'unverified_candidate'}
                        for (k, v), files in sorted(records.items())]}

def self_test():
    assert extract('https://doi.org/10.1000/ABC. PMID: 123') == ({'10.1000/abc'}, {'123'})
    assert extract('[article](https://doi.org/10.1000/a(b))') == ({'10.1000/a(b)'}, set())
    assert extract('https://pubmed.ncbi.nlm.nih.gov/42/ PMID 42') == (set(), {'42'})
    assert extract('GSE173337 and 2026') == (set(), set())
    print('4 synthetic extraction tests passed')

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--self-test', action='store_true')
    args = parser.parse_args()
    if args.self_test:
        self_test()
    else:
        print(json.dumps(inventory(Path(__file__).resolve().parents[1]), indent=2))
