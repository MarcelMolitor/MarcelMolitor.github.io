# GPR55 raw-coordinate audit

30 November 2026 · Marcel Molitor · AI-assisted computational analysis, not peer-reviewed.

Six user-supplied mmCIF files were parsed using Biopython MMCIF2Dict. Receptor positions mapped using _struct_ref_seq segments for UniProt Q9Y2T6. Model 1, positive occupancy, non-hydrogen/deuterium atoms; no alternate conformations in selected atoms. Exactly one ligand label chain per entry. Minimum Euclidean atom-pair distances per mapped residue, using NumPy.

| PDB | receptor author chain | ligand CCD | residues | ligand heavy atoms | Glu98 (Å) | Arg253 (Å) | D (Å) |
|---|---|---|---:|---:|---:|---:|---:|
|9TC7|A|A1JU1|267|32|2.968354|8.753591|5.785237|
|9TC8|A|A1JU4|267|33|3.208540|7.417207|4.208667|
|9TC9|R|A1JU1|284|32|2.864083|7.981554|5.117471|
|9GE2|R|A1IKH|291|33|3.311556|7.560182|4.248625|
|9GE3|R|A1IKT|289|38|6.728919|2.775306|-3.953613|
|8ZX4|R|A1D9E|288|38|6.844877|2.561633|-4.283244|

1686 residue-level minima recalculated; all six indices match previously archived results to three decimal places. This is computational reproduction, not independent biological replication. Full row-by-row archive comparison not yet completed. ML184 is an agonist yet its index is positive, as for BI-6229 and BI-8310; the index cannot be interpreted as a binary agonist/antagonist classifier. LPI entries are negative in this sample. No generalization to other ligands, binding energy or causal activation. Ligand names taken from supplied mmCIF titles. Raw files not bundled in repository.

Deutsch: Sechs Distanzindizes aus hochgeladenen Rohkoordinaten reproduziert; keine unabhängige biologische Validierung. ML184 zeigt trotz Agonistenstatus einen positiven Index. Kein allgemeiner Aktivitätsklassifikator.
