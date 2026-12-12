"""Draft literature candidate importer; no scientific claims are validated."""
import argparse
import json
import pathlib
import time
import urllib.parse
import urllib.request
from datetime import datetime, timezone

ENDPOINT = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"
QUERY = 'TITLE_ABS:(endocannabinoid* OR "cannabinoid receptor" OR anandamide OR "2-arachidonoylglycerol" OR "fatty acid amide hydrolase" OR "monoacylglycerol lipase")'

def identity(row):
    doi = (row.get("doi") or "").strip().lower()
    pmid = str(row.get("pmid") or "").strip()
    if doi:
        return "doi:" + doi
    if pmid:
        return "pmid:" + pmid
    return str(row["source"]) + ":" + str(row["id"])

def collect(max_pages):
    records, aliases = {}, {}
    cursor = "*"
    stamp = datetime.now(timezone.utc).isoformat()
    hit_count = None
    exhausted = False
    for _ in range(max_pages):
        params = dict(query=QUERY, format="json", resultType="lite",
                      pageSize=100, cursorMark=cursor)
        with urllib.request.urlopen(ENDPOINT + "?" + urllib.parse.urlencode(params), timeout=45) as response:
            page = json.load(response)
        hit_count = page["hitCount"]
        rows = page["resultList"]["result"]
        for row in rows:
            key = identity(row)
            keys = {key, str(row["source"]) + ":" + str(row["id"])}
            if row.get("pmid"):
                keys.add("pmid:" + str(row["pmid"]))
            if row.get("doi"):
                keys.add("doi:" + row["doi"].strip().lower())
            matches = {aliases[k] for k in keys if k in aliases}
            if len(matches) > 1:
                raise ValueError("Conflicting identifier groups require review: " + repr(matches))
            target = next(iter(matches), key)
            if target not in records:
                records[target] = dict(id=target, title=row.get("title"), doi=row.get("doi"),
                    pmid=row.get("pmid"), year=row.get("pubYear"), source="Europe PMC",
                    source_url="https://europepmc.org/article/" + row["source"] + "/" + row["id"],
                    review_status="unreviewed", retrieved_at=stamp, identifiers=[])
            rec = records[target]
            for field in ("doi", "pmid", "title"):
                if not rec.get(field) and row.get(field):
                    rec[field] = row[field]
            rec["identifiers"] = sorted(set(rec["identifiers"]) | keys)
            for k in keys:
                aliases[k] = target
        nxt = page.get("nextCursorMark")
        if not rows or not nxt or nxt == cursor:
            exhausted = True
            break
        cursor = nxt
        time.sleep(0.5)
    return dict(query=QUERY, endpoint=ENDPOINT, retrieved_at=stamp,
                reported_hits=hit_count, unique_candidates=len(records),
                pagination_exhausted=exhausted, records=list(records.values()))

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-pages", type=int, default=3, choices=range(1,101))
    parser.add_argument("--output", type=pathlib.Path, required=True)
    args = parser.parse_args()
    result = collect(args.max_pages)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    tmp = args.output.with_suffix(args.output.suffix + ".tmp")
    tmp.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    tmp.replace(args.output)
    print("Unreviewed candidates:", result["unique_candidates"])
