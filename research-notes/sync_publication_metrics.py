"""Read-only public ORCID and Zenodo metrics. Never modify bibliographic registry."""
import datetime as dt
import json
import hashlib
import re
import urllib.request
from pathlib import Path
from zenodo_api import request, summarize_record, clean_title

FOLDER = Path(__file__).resolve().parent
ORCID = "0009-0001-4573-3131"
TARGET = FOLDER / "publication-metrics.json"

def orcid_dois(data):
    result = set()
    for group in data["group"]:
        for work in group.get("work-summary", []):
            for identifier in (work.get("external-ids") or {}).get("external-id", []):
                if identifier.get("external-id-type", "").casefold() == "doi" and identifier.get("external-id-relationship") == "self":
                    value = identifier.get("external-id-value", "").strip().lower()
                    result.add(re.sub(r"^https?://(?:dx\.)?doi\.org/", "", value))
    return result

def get_orcid():
    req = urllib.request.Request("https://pub.orcid.org/v3.0/" + ORCID + "/works", headers={"Accept":"application/json","User-Agent":"MOLITOR-Research/1.0"})
    with urllib.request.urlopen(req, timeout=45) as response:
        return orcid_dois(json.load(response))

def match_orcid(doi, dois, conceptdoi=None):
    """Match only the registered DOI or a verified Zenodo concept DOI."""
    if doi.lower() in dois:
        return "present", "version"
    if isinstance(conceptdoi, str):
        concept = conceptdoi.strip().lower()
        if re.fullmatch(r"10\.5281/zenodo\.[1-9][0-9]*", concept) and concept in dois:
            return "present", "concept"
    return "not_publicly_found", None

def counters(stats):
    result = {}
    for key in ("views", "downloads", "unique_views", "unique_downloads"):
        v = stats.get(key)
        if type(v) is int and v >= 0:
            result[key] = v
    if not {"views","downloads"} <= result.keys():
        raise ValueError("Missing counters")
    if any(result.get("unique_" + key, 0) > result[key] for key in ("views", "downloads")):
        raise ValueError("Inconsistent unique counters")
    return result

def association_key(row):
    """Fingerprint the exact registry association; never use DOI alone for cache reuse."""
    identity = [row["id"], row["doi"], clean_title(row["title"]), ORCID]
    return hashlib.sha256(json.dumps(identity, ensure_ascii=False, separators=(",", ":")).encode("utf-8")).hexdigest()

def retryable_read_failure(exc):
    if isinstance(exc, (TimeoutError, ConnectionError)):
        return True
    if isinstance(exc, RuntimeError):
        # zenodo_api.request wraps HTTP and URL errors in RuntimeError.
        message = str(exc)
        match = re.match(r"Zenodo GET returned HTTP (\d{3});", message)
        return message.startswith("Zenodo network request failed;") or bool(
            match and (int(match[1]) == 429 or 500 <= int(match[1]) <= 599))
    return False

def cached_counters(oldrow, key):
    # Legacy snapshots lacking the association fingerprint cannot establish cache identity.
    if oldrow.get("association_key") != key or oldrow.get("zenodo_status") not in {"ok", "stale"}:
        return {}, None
    try:
        stamp = oldrow["stats_checked_at"]
        parsed = dt.datetime.fromisoformat(stamp)
        if parsed.tzinfo is None:
            raise ValueError("Missing timezone")
        return counters(oldrow["stats"]), stamp
    except (KeyError, TypeError, ValueError, AttributeError):
        return {}, None

def build_snapshot(rows, old, now):
    eligible = [r for r in rows if r["verification_status"] == "verified" and r.get("doi")]
    if len({r["id"] for r in eligible}) != len(eligible) or len({r["doi"] for r in eligible}) != len(eligible):
        raise ValueError("Duplicate publication ID or DOI")
    if any(not re.fullmatch(r"10\.5281/zenodo\.[1-9][0-9]*", r["doi"]) for r in eligible):
        raise ValueError("Invalid archive DOI")
    previous = {}
    duplicates = set()
    for r in old.get("records", []):
        doi = r["doi"]
        if doi in previous:
            duplicates.add(doi)
        previous[doi] = r
    for doi in duplicates:
        previous.pop(doi, None)
    errors = 0
    try:
        dois = get_orcid()
        orcid_status = "ok"
    except Exception as exc:
        print("ORCID read failed:", type(exc).__name__)
        dois = set()
        orcid_status = "unavailable"
        errors += 1
    records = []
    for r in eligible:
        doi = r["doi"]
        key = association_key(r)
        item = {"id":r["id"], "doi":doi,"label_en":r["label_en"],"label_de":r["label_de"],
                "association_key":key,"orcid_status":"unavailable","orcid_match_type":None,
                "zenodo_status":"unavailable","stats":{},"stats_checked_at":None}
        record_id = doi.rsplit(".",1)[1]
        try:
            raw = request("GET","/api/records/"+record_id,token=False)
        except Exception as exc:
            print("Zenodo read failed:", r["id"], type(exc).__name__)
            errors += 1
            if retryable_read_failure(exc):
                stats, stamp = cached_counters(previous.get(doi, {}), key)
                if stamp:
                    item.update(zenodo_status="stale", stats=stats, stats_checked_at=stamp)
                # A direct public DOI match is still independently confirmable;
                # a concept match requires the current verified Zenodo association.
                if orcid_status == "ok" and doi.lower() in dois:
                    item.update(orcid_status="present", orcid_match_type="version")
            records.append(item)
            continue
        try:
            actual = summarize_record(raw)
            if (actual["record_id"] != record_id or actual["doi"] != doi or
                clean_title(actual["title"]) != clean_title(r["title"]) or not actual["author_orcid_matches"]):
                raise ValueError("Archive association requires review")
        except Exception as exc:
            print("Zenodo association requires review:", r["id"], type(exc).__name__)
            errors += 1
            item["zenodo_status"] = "association_review"
            records.append(item)
            continue
        if orcid_status == "ok":
            item["orcid_status"], item["orcid_match_type"] = match_orcid(doi, dois, raw.get("conceptdoi"))
        try:
            item["stats"] = counters(actual["stats"])
            item["stats_checked_at"] = now
            item["zenodo_status"] = "ok"
        except Exception as exc:
            print("Zenodo counters invalid:", r["id"], type(exc).__name__)
            errors += 1
            item["zenodo_status"] = "invalid_stats"
        records.append(item)
    return {"schema_version":1,"checked_at":now,"orcid":ORCID,"orcid_api_status":orcid_status,"records":records}, errors

def main():
    now = dt.datetime.now(dt.timezone.utc).isoformat()
    rows = json.loads((FOLDER/"publications.json").read_text(encoding="utf-8"))["publications"]
    old = json.loads(TARGET.read_text(encoding="utf-8")) if TARGET.exists() else {"records":[]}
    payload, errors = build_snapshot(rows, old, now)
    temporary = TARGET.with_suffix(".json.tmp")
    temporary.write_text(json.dumps(payload,ensure_ascii=False,indent=2)+"\n", encoding="utf-8")
    temporary.replace(TARGET)
    records = payload["records"]
    print("Public DOI matches:",sum(r["orcid_status"]=="present" for r in records),"/",len(records))
    print("Fresh Zenodo records:",sum(r["zenodo_status"]=="ok" for r in records),"/",len(records))
    return errors

if __name__ == "__main__":
    raise SystemExit(1 if main() else 0)
