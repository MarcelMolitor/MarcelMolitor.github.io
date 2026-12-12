#!/usr/bin/env python3
"""Conservative identity and graph-integrity audit for ECS network CSV exports.

No chemical identity is guessed or silently corrected. A curator-approved
reference manifest is required for identity comparisons.
Uses only the Python standard library.
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path

try:
    from rdkit import Chem
    from rdkit.Chem import inchi
    RDKIT_AVAILABLE = True
except ImportError:
    Chem = None
    inchi = None
    RDKIT_AVAILABLE = False

REQUIRED_NODE_COLUMNS = {"Chemical", "PubChem CID", "MolFormula", "SMILES"}
REQUIRED_MANIFEST_COLUMNS = {
    "Chemical", "Reference PubChem CID", "Reference InChIKey",
    "Reference MolecularFormula", "Reference SMILES", "Reference Source",
    "Curation Status",
}
REQUIRED_PROTEIN_COLUMNS = {"Protein", "UniProt ID"}
REQUIRED_PC_COLUMNS = {"Chemical", "Protein"}
REQUIRED_PPI_COLUMNS = {"Interacting Protein A", "Interacting Protein B"}

def read_csv(path: Path) -> tuple[list[dict[str, str]], list[str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames:
            raise ValueError(f"No CSV header found: {path}")
        return list(reader), list(reader.fieldnames)

def norm(value: str | None) -> str:
    return re.sub(r"\s+", " ", (value or "").strip())

def norm_formula(value: str | None) -> str:
    return re.sub(r"\s+", "", value or "")

def norm_cid(value: str | None) -> str:
    value = norm(value)
    return str(int(value)) if value.isdigit() else value

def write_csv(path: Path, rows: list[dict], columns: list[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--chemical-nodes", type=Path, required=True)
    parser.add_argument("--protein-nodes", type=Path, required=True)
    parser.add_argument("--protein-chemical-edges", type=Path, required=True)
    parser.add_argument("--protein-protein-edges", type=Path, required=True)
    parser.add_argument("--reference-manifest", type=Path, required=True)
    parser.add_argument("--outdir", type=Path, default=Path("identity-audit"))
    args = parser.parse_args()
    args.outdir.mkdir(parents=True, exist_ok=True)

    chemicals, ch = read_csv(args.chemical_nodes)
    proteins, ph = read_csv(args.protein_nodes)
    pc_edges, pch = read_csv(args.protein_chemical_edges)
    pp_edges, pph = read_csv(args.protein_protein_edges)
    manifest, mh = read_csv(args.reference_manifest)

    for label, headers, required in [
        ("chemical nodes", ch, REQUIRED_NODE_COLUMNS),
        ("protein nodes", ph, REQUIRED_PROTEIN_COLUMNS),
        ("protein-chemical edges", pch, REQUIRED_PC_COLUMNS),
        ("protein-protein edges", pph, REQUIRED_PPI_COLUMNS),
        ("reference manifest", mh, REQUIRED_MANIFEST_COLUMNS),
    ]:
        missing = sorted(required - set(headers))
        if missing:
            raise ValueError(f"{label}: missing columns: {', '.join(missing)}")

    chemical_by_name = {}
    for row in chemicals:
        name = norm(row.get("Chemical"))
        if name:
            chemical_by_name.setdefault(name.casefold(), []).append(row)
    protein_by_name = {}
    for row in proteins:
        name = norm(row.get("Protein"))
        if name:
            protein_by_name.setdefault(name.casefold(), []).append(row)
    manifest_by_name = {}
    for row in manifest:
        name = norm(row.get("Chemical"))
        if name:
            manifest_by_name.setdefault(name.casefold(), []).append(row)

    findings: list[dict[str, str]] = []
    def add(severity: str, code: str, chemical: str, source_value: str,
            reference_value: str, detail: str) -> None:
        findings.append({
            "severity": severity, "code": code, "chemical": chemical,
            "source_value": source_value, "reference_value": reference_value,
            "detail": detail,
        })

    source_cids = Counter(norm_cid(r.get("PubChem CID")) for r in chemicals if norm(r.get("PubChem CID")))
    for cid, count in source_cids.items():
        if count > 1:
            add("HIGH", "DUPLICATE_SOURCE_CID", "", cid, "",
                f"PubChem CID occurs in {count} chemical-node rows.")

    manifest_cids = Counter(norm_cid(r.get("Reference PubChem CID")) for r in manifest
                            if norm(r.get("Reference PubChem CID")))
    for cid, count in manifest_cids.items():
        if count > 1:
            add("HIGH", "DUPLICATE_REFERENCE_CID", "", cid, "",
                f"Reference CID occurs in {count} manifest rows.")

    reference_keys = Counter(norm(r.get("Reference InChIKey")).upper() for r in manifest
                             if norm(r.get("Reference InChIKey")))
    for key, count in reference_keys.items():
        if count > 1:
            add("REVIEW", "DUPLICATE_REFERENCE_INCHIKEY", "", key, "",
                f"Reference InChIKey occurs in {count} manifest rows; may indicate duplicate entities or salts.")

    audited = []
    for key, rows in chemical_by_name.items():
        if len(rows) != 1:
            add("HIGH", "DUPLICATE_CHEMICAL_LABEL", rows[0].get("Chemical", ""), str(len(rows)), "",
                "Chemical label is not unique in source node table.")
            continue
        source = rows[0]
        mrows = manifest_by_name.get(key, [])
        if len(mrows) == 0:
            add("BLOCKER", "MISSING_REFERENCE", source.get("Chemical", ""), "", "",
                "No curator-approved reference manifest row exists.")
            continue
        if len(mrows) > 1:
            add("BLOCKER", "AMBIGUOUS_REFERENCE", source.get("Chemical", ""), str(len(mrows)), "",
                "Multiple manifest rows use this label; resolve manually.")
            continue
        ref = mrows[0]
        status = norm(ref.get("Curation Status")).casefold()
        if status not in {"verified", "approved"}:
            add("BLOCKER", "REFERENCE_NOT_APPROVED", source.get("Chemical", ""), status, "verified/approved",
                "Identity comparisons are not accepted until a curator marks the reference verified.")
        src_cid = norm_cid(source.get("PubChem CID"))
        ref_cid = norm_cid(ref.get("Reference PubChem CID"))
        src_formula = norm_formula(source.get("MolFormula"))
        ref_formula = norm_formula(ref.get("Reference MolecularFormula"))
        cid_match = bool(src_cid and ref_cid and src_cid == ref_cid)
        formula_match = bool(src_formula and ref_formula and src_formula == ref_formula)
        if not src_cid:
            add("HIGH", "MISSING_SOURCE_CID", source.get("Chemical", ""), "", ref_cid,
                "Source node has no PubChem CID.")
        elif not ref_cid:
            add("BLOCKER", "MISSING_REFERENCE_CID", source.get("Chemical", ""), src_cid, "",
                "Approved reference row has no PubChem CID.")
        elif not cid_match:
            add("BLOCKER", "CID_MISMATCH", source.get("Chemical", ""), src_cid, ref_cid,
                "Source CID differs from curator-approved reference CID.")
        if not src_formula:
            add("HIGH", "MISSING_SOURCE_FORMULA", source.get("Chemical", ""), "", ref_formula,
                "Source node has no molecular formula.")
        elif not ref_formula:
            add("BLOCKER", "MISSING_REFERENCE_FORMULA", source.get("Chemical", ""), src_formula, "",
                "Reference row has no molecular formula.")
        elif not formula_match:
            add("BLOCKER", "FORMULA_MISMATCH", source.get("Chemical", ""), src_formula, ref_formula,
                "Source formula differs from curator-approved reference formula.")
        if not norm(ref.get("Reference InChIKey")):
            add("HIGH", "MISSING_REFERENCE_INCHIKEY", source.get("Chemical", ""), "", "",
                "Reference InChIKey is missing; structure-level identity check is incomplete.")
        source_smiles = norm(source.get("SMILES"))
        reference_smiles = norm(ref.get("Reference SMILES"))
        if not source_smiles:
            add("HIGH", "MISSING_SOURCE_SMILES", source.get("Chemical", ""), "", reference_smiles,
                "Source node has no SMILES.")
        if not reference_smiles:
            add("HIGH", "MISSING_REFERENCE_SMILES", source.get("Chemical", ""), "", "",
                "Reference SMILES is missing; structure-level identity check is incomplete.")
        structure_match = None
        if source_smiles and reference_smiles and RDKIT_AVAILABLE:
            source_mol = Chem.MolFromSmiles(source_smiles)
            reference_mol = Chem.MolFromSmiles(reference_smiles)
            if source_mol is None or reference_mol is None:
                add("BLOCKER", "INVALID_SMILES", source.get("Chemical", ""), source_smiles,
                    reference_smiles, "RDKit could not parse one or both SMILES strings.")
            else:
                source_key = inchi.MolToInchiKey(source_mol)
                reference_key = inchi.MolToInchiKey(reference_mol)
                structure_match = bool(source_key and reference_key and source_key == reference_key)
                if not structure_match:
                    add("BLOCKER", "STRUCTURE_INCHIKEY_MISMATCH", source.get("Chemical", ""),
                        source_key or "unavailable", reference_key or "unavailable",
                        "RDKit-derived InChIKeys from source/reference SMILES differ.")
        elif source_smiles and reference_smiles and not RDKIT_AVAILABLE:
            add("REVIEW", "STRUCTURE_CHECK_UNAVAILABLE", source.get("Chemical", ""), "", "",
                "Install RDKit to compare source and reference SMILES via derived InChIKey.")
        audited.append({
            "Chemical": source.get("Chemical", ""),
            "Source PubChem CID": src_cid,
            "Reference PubChem CID": ref_cid,
            "CID match": cid_match,
            "Source formula": src_formula,
            "Reference formula": ref_formula,
            "Formula match": formula_match,
            "Structure InChIKey match": structure_match,
            "Reference InChIKey": norm(ref.get("Reference InChIKey")),
            "Curation Status": norm(ref.get("Curation Status")),
        })

    # Manifest rows without a source node should not silently disappear.
    for key, rows in manifest_by_name.items():
        if key not in chemical_by_name:
            add("REVIEW", "REFERENCE_WITHOUT_SOURCE_NODE", rows[0].get("Chemical", ""), "", "",
                "Manifest entry has no matching chemical node.")

    protein_names = set(protein_by_name)
    chemical_names = set(chemical_by_name)
    pc_seen = Counter()
    pc_unmatched = []
    for row in pc_edges:
        chem = norm(row.get("Chemical"))
        prot = norm(row.get("Protein"))
        pair = (chem.casefold(), prot.casefold())
        pc_seen[pair] += 1
        if pair[0] not in chemical_names or pair[1] not in protein_names:
            pc_unmatched.append(row)
            add("HIGH", "UNMATCHED_PC_EDGE_ENDPOINT", chem, prot, "",
                "Protein-chemical edge endpoint is absent from the declared node tables.")
    for pair, count in pc_seen.items():
        if count > 1:
            add("REVIEW", "DUPLICATE_PC_EDGE", pair[0], str(count), "",
                f"Duplicate protein-chemical edge: {pair[0]} — {pair[1]}.")

    pp_seen = Counter()
    pp_unmatched = []
    for row in pp_edges:
        a = norm(row.get("Interacting Protein A"))
        b = norm(row.get("Interacting Protein B"))
        pair = tuple(sorted((a.casefold(), b.casefold())))
        pp_seen[pair] += 1
        if a.casefold() not in protein_names or b.casefold() not in protein_names:
            pp_unmatched.append(row)
            add("HIGH", "UNMATCHED_PPI_EDGE_ENDPOINT", a, b, "",
                "PPI edge endpoint is absent from the declared protein node table.")
    for pair, count in pp_seen.items():
        if count > 1:
            add("REVIEW", "DUPLICATE_PPI_EDGE", pair[0], str(count), "",
                f"Duplicate undirected PPI edge: {pair[0]} — {pair[1]}.")

    severity_counts = Counter(x["severity"] for x in findings)
    report = {
        "audit_name": "MOLITOR ECS Chemical Identity and Graph Integrity Validator",
        "status": "BLOCKED" if severity_counts["BLOCKER"] or severity_counts["HIGH"] else
                  ("REVIEW" if severity_counts["REVIEW"] else "PASS"),
        "input_counts": {
            "chemical_nodes": len(chemicals), "protein_nodes": len(proteins),
            "protein_chemical_edges": len(pc_edges), "protein_protein_edges": len(pp_edges),
            "reference_manifest_rows": len(manifest),
        },
        "severity_counts": dict(severity_counts),
        "audited_chemical_rows": len(audited),
        "unmatched_pc_edges": len(pc_unmatched),
        "unmatched_ppi_edges": len(pp_unmatched),
        "guardrail": "A PASS only means supplied approved reference fields match. It does not validate biological relevance, interaction evidence, assay quality, stereochemistry beyond the supplied InChIKey, or causality.",
        "findings": findings,
    }
    (args.outdir / "chemical_identity_audit.json").write_text(
        json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    write_csv(args.outdir / "chemical_identity_comparison.csv", audited, [
        "Chemical", "Source PubChem CID", "Reference PubChem CID", "CID match",
        "Source formula", "Reference formula", "Formula match",
        "Structure InChIKey match", "Reference InChIKey", "Curation Status"])
    write_csv(args.outdir / "audit_findings.csv", findings, [
        "severity", "code", "chemical", "source_value", "reference_value", "detail"])
    print(json.dumps({k: report[k] for k in (
        "status", "input_counts", "severity_counts", "audited_chemical_rows",
        "unmatched_pc_edges", "unmatched_ppi_edges")}, indent=2))
    print(f"Reports written to: {args.outdir.resolve()}")
    return 2 if report["status"] == "BLOCKED" else (1 if report["status"] == "REVIEW" else 0)

if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError, csv.Error) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(2)
