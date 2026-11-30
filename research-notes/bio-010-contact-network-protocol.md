# MOL-ECS-BIO-010 — Comparative activation-switch contact networks

Status: proposed analysis; no new measurements or novelty claim.
Date: 2026-11-30
Research initiative: MOLITOR Research
ORCID: https://orcid.org/0009-0001-4573-3131

## Research question
Do experimentally observed local contact patterns around generic GPCR positions 3.36 and 6.48 differ between receptor activation states, and are these differences consistent across independent structures?

## Study design
- Include CB1, CB2, GPR55 and GPR119 where suitable state-matched structures exist.
- Verify receptor chain, generic position mapping, experimental method, resolution, ligand, mutations, missing residues and coupling partner.
- Use only observed receptor heavy atoms; exclude fusion partners, solvent and hydrogen atoms. Report ligand contacts separately.
- Define contacts using minimum inter-residue heavy-atom distance at 4.0, 4.5 and 5.0 angstrom. Exclude self contacts and report adjacent sequence contacts separately.
- Compare contact sets only over shared observable generic positions. Missing atoms or positions are missing data, not evidence of contact loss.
- Report contact counts, shared and state-specific contacts, and Jaccard similarity with denominator. An empty union yields undefined similarity.
- Examine alternative conformations and cutoff sensitivity; document structure-specific limitations.
- Treat multiple structures of the same construct or publication as potentially dependent observations.
- Do not infer coupling selectivity or causality from descriptive contacts.

## Quality gates
1. Retrieve and checksum coordinates.
2. Independently review receptor mappings and activation-state labels.
3. Test implementation using synthetic structures.
4. Calculate and archive full contact tables.
5. Check published literature for novelty, including negative findings and closely related mechanisms.
6. Obtain independent expert review before asserting a new scientific discovery.

## Outreach criteria
If a robust, potentially novel pattern survives the above checks, prepare a concise research note with exact PDB IDs, source revisions, code, limitations and a specific question for relevant corresponding authors. Do not send unsolicited mass emails or claim confirmed discoveries before independent review.

## Related project records
- bio-007-cb1-cb2-switch-literature.md
- bio-007-gpr55-gpr119-switch-comparison.md
- bio-008-structure-register.json
- bio-009-protocol.md

This protocol is exploratory and AI-assisted; it is not a registered confirmatory study.
