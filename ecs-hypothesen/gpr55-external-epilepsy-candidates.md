# External surgical microglia candidates

Thrupp et al. (2020), https://doi.org/10.1016/j.celrep.2020.108189 : four epilepsy surgery patients, lateral temporal neocortex, 10x v2, whole cells GSE137444 and nuclei GSE153807. Distinct assay arms, not independent cohorts. Prioritize whole cells for external detection endpoint; verify donor and annotation mapping and integer UMI counts. A single chemistry cannot replicate v2/v3 contrast.

GSE201048, https://pmc.ncbi.nlm.nih.gov/articles/PMC9276529/ : 11 surgical tissue samples from six patients, 10x single cell immune profiling; raw counts and analyzed R objects advertised at https://epicimmuneatlas.org/NatNeu2022 . Verify sample/donor mapping, original microglia labels, chemistry and count scale. Multiple samples per donor must not be treated as independent.

GEO landing page requests for both accessions returned browser challenges during this audit; no file inventory or matrix access verified. Neither cohort is confirmed independent of GSE204702 until recruitment sources and overlap are checked. No target expression inspected. Next step: metadata-only GEO FTP inventory via a bounded public download workflow; no restricted access bypass.
