# MOL-AGE-001 — cohort feasibility decisions

2026-12-11. No age-expression outcomes inspected in these audits.

## Allen Aging Mouse Brain Atlas
Audit run 48748155593: WMB origin 63 adult, 0 aged; non-WMB origin 1 adult, 44 aged. Only one fully matched stratum with 1 adult and 1 aged donor. Not suitable as primary age classifier under current design because origin is almost perfectly confounded with age.

## Ximerakis GSE129788
Audit run 48748696061: 16 individually labelled animal matrices, 8 young and 8 old, 14699 gene rows each. Eight panel genes occur uniquely in all matrices; Cnr2 absent in all 16. Archive SHA256 038d70753beb199d6bc03a309f105cefcf8b85d5f4a9a0730300d4945b341608. Missing row is not zero expression. Under original protocol this is a feasibility failure, not a negative biological result. Do not silently substitute genes or fit the primary model. Investigate unfiltered counts or independent cohort (e.g. Tabula Muris Senis) before fitting. Any eight-gene analysis must be separately labelled exploratory and prospectively specified before outcome inspection.

Primary hypothesis remains unchanged. No discovery or validation claim.
