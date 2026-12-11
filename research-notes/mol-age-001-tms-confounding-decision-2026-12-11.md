# MOL-AGE-001 — TMS technical confounding gate

2026-12-11. No age-specific gene expression or model outcomes inspected.

Count audit run 48753381346: all 13,130 microglia rows match unique metadata identifiers; finite nonnegative integer values, zero empty rows, 13,126 metadata total-count matches. Four discrepancies remain to be explained. All 14 donors retain at least 50 nonempty profiles.

Plate inventory run 48753454534: all six 3m donors have FACS.selection recorded as nan, while all four 18m donors have Microglia. Example cell identifiers differ systematically between age groups. All four 24m donors also have Microglia selection but are male-only and show other identifier conventions. These are provenance warnings, not proof of distinct experimental processing. Region coverage also varies by donor.

Decision: do not fit primary 3m vs 18m age classifier until original plate/library/processing provenance is mapped and the age-versus-technical-batch distinction is defensible. Do not silently switch to 18m vs 24m, pooled regions, or a reduced gene panel. If technical confounding cannot be resolved, classify TMS as unsuitable for primary validation and seek an independent balanced cohort. The original nine-gene hypothesis and success criteria remain unchanged. No discovery, publication, or website update is warranted.
