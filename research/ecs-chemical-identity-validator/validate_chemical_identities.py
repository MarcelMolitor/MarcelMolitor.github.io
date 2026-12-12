#!/usr/bin/env python3
"""Read-only ECS chemical identity and edge-label audit. Python standard library only."""
from __future__ import annotations
import argparse, csv, hashlib, json, time
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen

PROPERTIES = "ConnectivitySMILES,SMILES,InChIKey,MolecularFormula,IUPACName,ExactMass"
BASE = "https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/{cid}/property/" + PROPERTIES + "/JSON"

def read_csv(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def pubchem(cid, cache_dir, delay):
    cache = cache_dir / f"pubchem_cid_{cid}.json"
    if cache.exists():
        return json.loads(cache.read_text(encoding="utf-8"))
    url = BASE.format(cid=quote(str(cid), safe=""))
    req = Request(url, headers={"User-Agent": "MOLITOR-ECS-Chemical-Identity-Validator/0.1 (research QA; contact: repository maintainer)"})
    last_error = None
    for attempt in range(3):
        try:
            with urlopen(req, timeout=30) as response:
                payload = json.loads(response.read().decode("utf-8"))
            cache.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
            time.sleep(delay)
            return payload
        except (HTTPError, URLError, TimeoutError, json.JSONDecodeError) as exc:
            last_error = f"{type(exc).__name__}: {exc}"
            if isinstance(exc, HTTPError) and exc.code == 404:
                break
            time.sleep(2 ** attempt)
    return {"_error": last_error or "Unknown PubChem retrieval error"}

def first_property(payload):
    try:
        return payload["PropertyTable"]["Properties"][0]
    except (KeyError, IndexError, TypeError):
        return {}

def duplicate_values(values):
    """Return sorted values occurring more than once, excluding blank values."""
    seen, duplicates = set(), set()
    for value in values:
        value = (value or "").strip()
        if not value:
            continue
        if value in seen:
            duplicates.add(value)
        seen.add(value)
    return sorted(duplicates)

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--nodes", required=True, help="Original ecs_chemical_nodes.csv")
    ap.add_argument("--edges", required=True, help="Original ecs_protein_to_chemical_edges.csv")
    ap.add_argument("--manifest", required=True, help="Human-reviewed identity manifest CSV")
    ap.add_argument("--outdir", default="audit-output")
    ap.add_argument("--delay", type=float, default=0.35, help="Delay between uncached PubChem requests (default 0.35 s)")
    args = ap.parse_args()
    nodes_path, edges_path, manifest_path = map(Path, (args.nodes, args.edges, args.manifest))
    out = Path(args.outdir); cache = out / "cache"
    out.mkdir(parents=True, exist_ok=True); cache.mkdir(exist_ok=True)
    nodes, edges, manifest_rows = read_csv(nodes_path), read_csv(edges_path), read_csv(manifest_path)
    required = {
        "nodes": {"Chemical", "PubChem CID", "MolFormula", "IUPAC Name", "SMILES"},
        "edges": {"Chemical", "Protein"},
        "manifest": {"chemical_label", "expected_entity", "expected_pubchem_cid", "review_status"}
    }
    for name, rows, columns in (
        ("nodes", nodes, required["nodes"]),
        ("edges", edges, required["edges"]),
        ("manifest", manifest_rows, required["manifest"])
    ):
        present = set(rows[0].keys()) if rows else set()
        missing = sorted(columns - present)
        if missing:
            raise SystemExit(f"{name} input missing required columns: {', '.join(missing)}")
    manifest_duplicates = duplicate_values([r.get("chemical_label", "") for r in manifest_rows])
    manifest = {r["chemical_label"]: r for r in manifest_rows}
    results = []
    for row in nodes:
        label = row.get("Chemical", "").strip()
        cid = row.get("PubChem CID", "").strip()
        item = {"chemical_label": label, "repository_cid": cid, "repository_formula": row.get("MolFormula",""),
                "repository_iupac": row.get("IUPAC Name",""), "repository_smiles": row.get("SMILES",""),
                "manifest_status": manifest.get(label, {}).get("review_status", "missing_manifest_row"),
                "expected_entity": manifest.get(label, {}).get("expected_entity", ""),
                "expected_pubchem_cid": manifest.get(label, {}).get("expected_pubchem_cid", ""),
                "flags": []}
        if label not in manifest:
            item["flags"].append("MANIFEST_ROW_MISSING")
        if not cid.isdigit():
            item["flags"].append("INVALID_OR_MISSING_REPOSITORY_CID")
            results.append(item); continue
        payload = pubchem(cid, cache, args.delay)
        if "_error" in payload:
            item["flags"].append("PUBCHEM_LOOKUP_FAILED")
            item["pubchem_error"] = payload["_error"]
            results.append(item); continue
        p = first_property(payload)
        if not p:
            item["flags"].append("PUBCHEM_PROPERTY_RESPONSE_EMPTY")
            results.append(item); continue
        item["pubchem"] = p
        if row.get("MolFormula","").strip() and p.get("MolecularFormula") and row["MolFormula"].strip() != p["MolecularFormula"]:
            item["flags"].append("FORMULA_MISMATCH")
        if item["expected_pubchem_cid"] and item["expected_pubchem_cid"] != cid:
            item["flags"].append("CID_DIFFERS_FROM_HUMAN_REVIEWED_EXPECTATION")
        source_smiles = row.get("SMILES", "").strip()
        pubchem_smiles = {p.get("SMILES", ""), p.get("ConnectivitySMILES", "")}
        if source_smiles and all(source_smiles != value for value in pubchem_smiles if value):
            item["flags"].append("SMILES_STRING_DIFFERS_REVIEW_REQUIRED")
        if row.get("IUPAC Name","").strip() and p.get("IUPACName") and row["IUPAC Name"].strip().casefold() != p["IUPACName"].casefold():
            item["flags"].append("IUPAC_NAME_DIFFERS_REVIEW_REQUIRED")
        if not item["flags"]:
            item["flags"].append("NO_AUTOMATED_DISCREPANCY_DETECTED_NOT_IDENTITY_VALIDATION")
        results.append(item)

    node_labels = {r.get("Chemical","").strip() for r in nodes}
    edge_pairs = [(e.get("Chemical", "").strip(), e.get("Protein", "").strip()) for e in edges]
    duplicate_node_labels = duplicate_values([r.get("Chemical", "") for r in nodes])
    duplicate_cids = duplicate_values([r.get("PubChem CID", "") for r in nodes])
    duplicate_edges = duplicate_values([f"{c}::{p}" for c, p in edge_pairs])
    edge_results = []
    for e in edges:
        chemical = e.get("Chemical","").strip()
        protein = e.get("Protein", "").strip()
        edge_results.append({"chemical_label": chemical, "protein_label": protein,
                             "label_exists_in_node_table": chemical in node_labels,
                             "duplicate_edge": f"{chemical}::{protein}" in duplicate_edges,
                             "evidence_status": "NOT_ASSESSED_NO_ASSAY_OR_ACTIVITY_PROVENANCE_IN_EDGE_FILE"})
    summary = {
        "tool": "MOLITOR ECS Chemical Identity Validator",
        "version": "0.2.0",
        "mode": "read-only; no automatic identity correction or edge validation",
        "input_sha256": {str(p): sha256(p) for p in (nodes_path, edges_path, manifest_path)},
        "counts": {"chemical_nodes": len(nodes), "protein_chemical_edges": len(edges),
                                      "manifest_rows": len(manifest_rows),
                   "duplicate_manifest_labels": len(manifest_duplicates),
                   "duplicate_chemical_labels": len(duplicate_node_labels),
                   "duplicate_repository_cids": len(duplicate_cids),
                   "duplicate_protein_chemical_edges": len(duplicate_edges),
                   "chemical_rows_with_formula_mismatch": sum("FORMULA_MISMATCH" in r["flags"] for r in results),
                   "chemical_rows_with_pubchem_lookup_failure": sum("PUBCHEM_LOOKUP_FAILED" in r["flags"] for r in results),
                   "edges_with_unknown_chemical_label": sum(not r["label_exists_in_node_table"] for r in edge_results),
                   "edges_with_blank_protein_label": sum(not r["protein_label"] for r in edge_results)},
        "limitations": ["CID property agreement does not prove that the CID represents the intended label.",
                        "SMILES string differences can reflect serialization/canonicalization; review structures before classifying.",
                        "IUPAC-name differences are review flags, not proof of distinct identity.",
                        "Protein-chemical edges are not validated; source file lacks assay-level provenance.",
                        "No ChEMBL evidence, target mapping, species, assay type, activity value, units, relation operator or publication PMID is assessed.",
                        "Duplicate labels, CIDs and edge pairs are structural warnings and require manual review.",
                        "Human-reviewed manifest fields must be populated from authoritative evidence; unresolved remains the default."],
        "chemical_results": results,
        "edge_results": edge_results
    }
    (out / "audit_report.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
    with open(out / "chemical_identity_flags.csv", "w", newline="", encoding="utf-8") as f:
        fields = ["chemical_label","repository_cid","repository_formula","manifest_status","expected_entity","expected_pubchem_cid","flags"]
        w = csv.DictWriter(f, fieldnames=fields); w.writeheader()
        for r in results:
            w.writerow({k: (";".join(r["flags"]) if k=="flags" else r.get(k,"")) for k in fields})
    with open(out / "protein_chemical_edge_label_audit.csv", "w", newline="", encoding="utf-8") as f:
        fields = ["chemical_label","protein_label","label_exists_in_node_table","duplicate_edge","evidence_status"]
        w = csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(edge_results)
    print(json.dumps(summary["counts"], indent=2))
    print(f"Report: {out / 'audit_report.json'}")
    print("Interpret all flags manually; no record or edge has been automatically corrected.")

if __name__ == "__main__":
    main()
