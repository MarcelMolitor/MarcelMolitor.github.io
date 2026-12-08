# GPR18 genome-wide FDR reproduction audit

2026-12-08 · Numerical reproduction from archived correlations. Not a raw-expression reanalysis.

Recovered files: MOLITOR_GPR18_global.csv (2,105,918 bytes) and molitor_gpr18_global.py (1,539 bytes), generated 2026-12-06 in the research file library. The recovered original script applies BH to the flattened matrix of p-values. Recalculated two-sided t-test p-values from stored Pearson r, df=18, then compared joint and separate BH with archived q-values. Tolerance: absolute 1e-10, relative zero.

| Procedure | Matching q-values | Maximum absolute error | q<0.05 corrected/lognorm | Both |
|---|---:|---:|---|---|
| Joint | 31872/31872 | 1.6653345369377348e-15 | 9/2 | Nlrc5, Aars |
| Separate | 4/31872 | 0.10823562809437035 | 17/2 | Nlrc5, Aars |

The joint procedure reproduces all archived values. The previous description of separate BH in the network-prioritization note was incorrect and has been corrected. The archived approximate residual t-test assumptions and selected anchor remain limitations. The two representations are not independent replicates. No source expression matrices were refitted and no new biological validation is claimed. The exact CSV remains in the research library; this commit does not redistribute it. A standalone reproduction script is supplied, corresponding to the calculation executed in this session; the standalone CLI itself was not separately executed.

Next: reproduce correlations directly from source matrices and sample manifest, then examine external biological-unit replication. No Zenodo deposit.
