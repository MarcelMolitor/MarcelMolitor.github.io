"""Read-only public ORCID and Zenodo metrics. Never modify bibliographic registry."""
import datetime as dt
import json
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
    return result

def main():
    now = dt.datetime.now(dt.timezone.utc).isoformat()
    rows = json.loads((FOLDER/"publications.json").read_text())["publications"]
    old = json.loads(TARGET.read_text()) if TARGET.exists() else {"records":[]}
    previous = {r["doi"]:r for r in old["records"]}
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
    for r in rows:
        if r["verification_status"] != "verified" or not r.get("doi"):
            continue
        doi = r["doi"]
        if not re.fullmatch(r"10\.5281/zenodo\.[1-9][0-9]*", doi):
            raise ValueError("Invalid archive DOI")
        oldrow = previous.get(doi, {})
        item = {"id":r["id"], "doi":doi,"label_en":r["label_en"],"label_de":r["label_de"],
                "orcid_status":("present" if doi.lower() in dois else "not_publicly_found") if orcid_status == "ok" else "unavailable",
                "zenodo_status":"ok"}
        try:
            raw = request("GET","/api/records/"+doi.rsplit(".",1)[1],token=False)
            actual = summarize_record(raw)
            if actual["doi"] != doi or clean_title(actual["title"]) != clean_title(r["title"]) or not actual["author_orcid_matches"]:
                raise ValueError("Archive association requires review")
            if orcid_status == "ok":
                item["orcid_status"], item["orcid_match_type"] = match_orcid(
                    doi, dois, raw.get("conceptdoi"))
            item["stats"] = counters(actual["stats"])
            item["stats_checked_at"] = now
        except Exception as exc:
            print("Zenodo read failed:",r["id"],type(exc).__name__)
            errors += 1
            item["zenodo_status"] = "stale"
            if item["orcid_status"] != "present" and orcid_status == "ok":
                item["orcid_status"] = "unavailable"
            item["stats"] = oldrow.get("stats",{})
            item["stats_checked_at"] = oldrow.get("stats_checked_at")
        records.append(item)
    payload = {"schema_version":1,"checked_at":now,"orcid":ORCID,"orcid_api_status":orcid_status,"records":records}
    TARGET.write_text(json.dumps(payload,ensure_ascii=False,indent=2)+"\n")
    print("Public DOI matches:",sum(r["orcid_status"]=="present" for r in records),"/",len(records))
    print("Fresh Zenodo records:",sum(r["zenodo_status"]=="ok" for r in records),"/",len(records))
    # Preserve last known values on temporary failures, and flag the workflow separately.
    return errors

if __name__ == "__main__":
    raise SystemExit(1 if main() else 0)
