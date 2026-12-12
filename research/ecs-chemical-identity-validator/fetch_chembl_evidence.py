#!/usr/bin/env python3
"""Retrieve ChEMBL activity, assay and document records for a bounded ECS pilot.

Read-only downloader. Uses Python standard library only; writes raw JSON cache and
flat CSV exports. It does not interpret potency or validate a biological edge.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode, urljoin
from urllib.request import Request, urlopen

BASE = "https://www.ebi.ac.uk/chembl/api/data/"
DEFAULT_MOLECULES = ["CHEMBL15848", "CHEMBL122972"]
DEFAULT_TARGETS = ["CHEMBL218", "CHEMBL253", "CHEMBL3571", "CHEMBL5373", "CHEMBL2470"]
ACTIVITY_FIELDS = [
    "activity_id", "assay_chembl_id", "document_chembl_id",
    "molecule_chembl_id", "target_chembl_id", "target_organism",
    "assay_type", "standard_type", "standard_relation", "standard_value",
    "standard_units", "pchembl_value", "activity_comment",
    "data_validity_comment", "bao_label",
]
ASSAY_FIELDS = [
    "assay_chembl_id", "description", "assay_type", "assay_category",
    "assay_organism", "assay_tissue", "assay_cell_type",
    "assay_subcellular_fraction", "confidence_score",
    "confidence_description", "target_chembl_id", "document_chembl_id",
    "bao_format", "bao_label",
]
DOCUMENT_FIELDS = [
    "document_chembl_id", "title", "authors", "journal", "year",
    "doi", "pubmed_id", "doc_type", "src_short_name",
]


def build_activity_url(molecules: list[str], targets: list[str], limit: int = 1000) -> str:
    """Build a reproducible ChEMBL activity query for explicit IDs."""
    query = {
        "molecule_chembl_id__in": ",".join(molecules),
        "target_chembl_id__in": ",".join(targets),
        "limit": str(limit),
        "only": ",".join(ACTIVITY_FIELDS),
        "order_by": "activity_id",
    }
    return BASE + "activity.json?" + urlencode(query)


def request_json(url: str, cache_dir: Path, delay: float = 0.35) -> dict:
    """GET JSON with URL-hash cache, polite delay and bounded retries."""
    cache_dir.mkdir(parents=True, exist_ok=True)
    key = hashlib.sha256(url.encode("utf-8")).hexdigest()
    cache_file = cache_dir / (key + ".json")
    if cache_file.exists():
        return json.loads(cache_file.read_text(encoding="utf-8"))

    last_error = None
    for attempt in range(3):
        try:
            time.sleep(delay)
            request = Request(url, headers={"Accept": "application/json", "User-Agent": "MOLITOR-ECS-Evidence-Register/1.0"})
            with urlopen(request, timeout=45) as response:
                payload = json.loads(response.read().decode("utf-8"))
            cache_file.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
            return payload
        except (HTTPError, URLError, TimeoutError, json.JSONDecodeError) as exc:
            last_error = exc
            if attempt < 2:
                time.sleep(1.0 * (attempt + 1))
    raise RuntimeError(f"ChEMBL request failed after 3 attempts: {url}: {last_error}")


def paged_records(url: str, collection: str, cache_dir: Path, delay: float):
    """Yield every record while following ChEMBL page_meta.next."""
    next_url = url
    seen = set()
    while next_url:
        if next_url in seen:
            raise RuntimeError("Pagination loop detected")
        seen.add(next_url)
        payload = request_json(next_url, cache_dir, delay)
        yield from payload.get(collection, [])
        next_path = (payload.get("page_meta") or {}).get("next")
        next_url = urljoin(BASE, next_path) if next_path else None


def write_csv(path: Path, fields: list[str], records: list[dict]) -> None:
    with path.open("w", newline="", encoding="utf-8-sig") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        for record in records:
            writer.writerow({field: record.get(field, "") for field in fields})


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--molecules", nargs="+", default=DEFAULT_MOLECULES)
    parser.add_argument("--targets", nargs="+", default=DEFAULT_TARGETS)
    parser.add_argument("--outdir", default="chembl-pilot-output")
    parser.add_argument("--delay", type=float, default=0.35, help="Seconds between uncached requests (default: 0.35)")
    args = parser.parse_args()
    if args.delay < 0.2:
        parser.error("--delay must be at least 0.2 seconds")

    outdir = Path(args.outdir)
    cache_dir = outdir / "cache"
    outdir.mkdir(parents=True, exist_ok=True)

    activity_url = build_activity_url(args.molecules, args.targets)
    activities = list(paged_records(activity_url, "activities", cache_dir, args.delay))
    assay_ids = sorted({r.get("assay_chembl_id") for r in activities if r.get("assay_chembl_id")})
    document_ids = sorted({r.get("document_chembl_id") for r in activities if r.get("document_chembl_id")})

    assays = []
    for assay_id in assay_ids:
        payload = request_json(urljoin(BASE, f"assay/{assay_id}.json"), cache_dir, args.delay)
        assays.append(payload)
    documents = []
    for document_id in document_ids:
        payload = request_json(urljoin(BASE, f"document/{document_id}.json"), cache_dir, args.delay)
        documents.append(payload)

    write_csv(outdir / "chembl_activity_records.csv", ACTIVITY_FIELDS, activities)
    write_csv(outdir / "chembl_assay_records.csv", ASSAY_FIELDS, assays)
    write_csv(outdir / "chembl_document_records.csv", DOCUMENT_FIELDS, documents)

    manifest = {
        "retrieved_at_utc": datetime.now(timezone.utc).isoformat(),
        "api_base": BASE,
        "molecule_chembl_ids": args.molecules,
        "target_chembl_ids": args.targets,
        "activity_query_url": activity_url,
        "activity_record_count": len(activities),
        "unique_assay_count": len(assays),
        "unique_document_count": len(documents),
        "notes": [
            "Read-only retrieval; no upstream data are modified.",
            "One ChEMBL activity record is one measurement, not an independent biological replicate.",
            "Do not average Ki, Kd, IC50, EC50 or pChEMBL across assay systems without a pre-specified protocol.",
            "Review assay target, organism, construct, cell system and source document before mapping an activity to a source edge.",
            "An absent ChEMBL record does not establish biological absence.",
        ],
    }
    (outdir / "retrieval_manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(manifest, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
