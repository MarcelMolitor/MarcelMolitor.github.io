# GPR55 canonical reference verification — 2026-12-04

Executed workflow: https://github.com/MarcelMolitor/marcelmolitor.github.io/actions/runs/47406250864
Job: 145297484002. Commit: bfb39cf6fe4e8dc098e711ce327896d7346244cf.
Results checked directly in the successful job log.

UniProt accession Q9Y2T6, reviewed human GPR55 entry, sequence version 2 (SV=2), 319 amino acids.
Canonical sequence SHA-256 (sequence only, without FASTA header or line breaks):
6b08229612dbd4b34504446bd64df4c729693a87ea9e981bfa0a00f03d2a6ab8

| Position | Expected | Observed |
|---:|---|---|
|119|R|R|
|239|F|F|
|274|M|M|
|288|Y|Y|

All nine development structures passed the coordinate regression, with maximum numerical deviation 1.7763568394002505e-15 Å. This is floating-point rounding, not physical accuracy. The frozen thresholds remain unchanged.

Limitations: canonical residue identities are confirmed, but a full residue-by-residue construct alignment audit and independent biological validation are still pending. No new experimental structures were analyzed.

Deutsch: Alle vier erwarteten Aminosäureidentitäten wurden anhand der abgerufenen kanonischen UniProt-Sequenz bestätigt. Alle neun bekannten Modelle bestanden erneut den Rechentest. Keine unabhängige biologische Validierung.

Reference: https://www.uniprot.org/uniprotkb/Q9Y2T6/entry
