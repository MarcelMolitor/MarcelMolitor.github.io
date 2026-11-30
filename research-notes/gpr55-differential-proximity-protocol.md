# GPR55 research protocol: differential proximity index

30 November 2026 | Marcel Molitor | AI-assisted exploratory protocol; not peer-reviewed.

## Hypothesis
Relative ligand proximity to Glu98 and Arg253 may discriminate ligand classes. This is a geometric hypothesis, not a claim of novelty or functional selectivity.

## Prespecified metric
D = min heavy-atom distance(Arg253, ligand) - min heavy-atom distance(Glu98, ligand), in angstroms. Positive D indicates greater proximity to Glu98; negative D indicates greater proximity to Arg253. No fitted classification threshold beyond zero for descriptive interpretation. Report both component distances alongside D.

## Validation plan
1. Audit raw mmCIF coordinates, ligand chemical identities, receptor chains and canonical mapping to UniProt Q9Y2T6. Record missing atoms, alternate conformations and occupancy. Exclude ambiguous entries with documented reasons.
2. Separate ligand classes using experimentally reported pharmacology, not structural proximity. Group repeated structures of the same ligand rather than treating them as independent observations.
3. Evaluate sign consistency within ligand groups and compare against a baseline using the full contact profile. Report all eligible structures, including counterexamples. The original four exploratory entries are discovery data, not held-out validation.
4. Test sensitivity to atom selection and receptor conformations. Report descriptive uncertainty; avoid inferential significance claims with small samples.

## Falsification
The hypothesis is weakened if independent ligand groups show inconsistent signs, if classes overlap substantially, or if the metric changes primarily with preparation rather than ligand identity. No performance or causal claim before validation.

## Status
Protocol only. No new coordinate measurements or independent validation. Earlier distance matrices require reproducibility audit. The proposed index is not established as novel; literature search required before any priority claim.

Deutsch: Exploratives Prüfprotokoll für einen geometrischen Differenzindex zwischen Arg253 und Glu98. Keine Aussage über Bindungsenergie, Aktivierung oder klinische Wirkung. Unabhängige Prüfung und Rohdatenanalyse ausstehend.
