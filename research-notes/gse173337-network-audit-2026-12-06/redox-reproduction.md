# Redox reproduction instructions
Source: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE173337

Obtain the two original supplementary matrices and place them beside the scripts. Local input SHA256:
- GSE173337_batch_corrected.txt.gz: 7e448160c23bcb7888d8fee53e82aa879cafc0caab99b246582e33c906dd3a76
- GSE173337_norm_count.txt.gz: d179ce5e1b4924acca9a795c3c24ed14b6b863939d0ffdb16f6f6bf84e80e77e

Python 3.13.5, numpy 2.3.5, pandas 2.2.3, scipy 1.17.0; statsmodels required (version not yet recorded). Run python molitor_genomewide.py, then python molitor_mito_redox_screen.py. The second script was rerun against the existing genome-wide table and original matrices: 32 effect checks passed, zero of 16 genes met both q thresholds. The first script was archived, not rerun in this round. No independent replication; the archived workflow is exploratory. Full metadata and end-to-end verification remain pending.
