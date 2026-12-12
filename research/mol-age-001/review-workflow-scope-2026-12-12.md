# MOL-AGE-001 workflow-scope review — 2026-12-12

## Scope
Internal AI quality-control note. This is not external peer review, biological validation, a protocol amendment, or a research result.

## Repository state checked
Repository: `MarcelMolitor/MarcelMolitor.github.io`, default branch `main`.
Strategic masterplan blob SHA: `b9e670de5324dda22478d193d62ba7ab8161cb88`.
Publication protocol blob SHA: `ddf4d01e057b658026c02702022460c154e8dc63`.
Latest inspected commit: `da9418c4b3eb365a5706324f1216bc779dbabf58`.

## Existing GSE208386 materials inspected
- Feasibility note blob SHA: `42a4ada7aaee0db02402159e46624f912d2406ff`.
- Prior internal AI review blob SHA: `f1eee6f413952fd31e894b9001a3b32a81a18d54`.
- Both explicitly state that sample-to-animal mapping, biological independence, per-age-by-sex counts and batch structure are unresolved. No expression matrix, sample-level mapping, checksum or effect estimate is supplied.

## New workflow evidence inspected
Two workflows attached to the latest inspected commit completed successfully:
- Research publication integrity, run `48904529539`: registry validation and generated-publication byte check both succeeded.
- ECS research data quality, run `48904529497`: data-integrity validation, MOL-ECS-004 candidate-register validation, microglia research-index validation, and synthetic MOL-ECS-004 model/longitudinal-eligibility tests succeeded. The metadata job was skipped.

## Quality interpretation
These passing workflows are useful repository/registry evidence but do **not** test GSE208386 sample-to-animal mapping, the MOL-AGE-001 nine-gene panel, age-by-sex balance, bulk count provenance, batch confounding, or an age model. In particular, the synthetic MOL-ECS-004 tests cannot be transferred as validation for MOL-AGE-001.

The GEO accession has 64 GSM records according to the existing source-level note. A GSM is a GEO sample record, not proof of one unique animal; independent biological replicate count therefore remains unknown until source-level mapping is verified. No expression values, effect sizes, confidence intervals, p-values, FDR values or null effects are established here.

## Decision
**GO:** retain GSE208386 only as a candidate for bounded metadata/provenance feasibility work.
**NO-GO:** no MOL-AGE-001 age model or inferential expression analysis on the evidence inspected.
**Stop condition:** if sample-to-animal mapping or biological replicate independence cannot be established, do not proceed to inferential modeling.

## Tests and limitations
No analysis code or statistical test was run in this review. The two GitHub workflow runs above were inspected, not rerun. Direct NCBI sample-family retrieval was not completed in this run; no new sample-level facts or checksums are claimed. No public website, publication registry, Zenodo, ORCID or social channel was changed. No external contact or paid service was used.
