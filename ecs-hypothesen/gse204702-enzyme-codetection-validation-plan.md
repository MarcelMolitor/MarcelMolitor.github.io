# Cross-dataset enzyme co-detection follow-up

Exploratory follow-up protocol recorded before extracting joint enzyme detection in GSE204702. Discovery data: GSE137444, depth-stratified results blob 1f733f03e90e33212014ee92fe550398c74b6bb3. Primary pair NAPEPLD–FAAH; secondary pair DAGLB–MGLL. Selected 18 previously QC-verified non-hashed GSE204702 libraries; author-annotated microglia only. This is cross-dataset corroboration, not established independent replication (cohort overlap unresolved).

Primary endpoint: observed co-detection minus expected joint count under conditional independence within each library and coarse pair-excluded count-depth bin, among barcodes with total RNA UMI >=1000. Coarse edges 0,1000,2000,4000,8000,16000; last bin open. Secondary: fine edges 0,1000,1500,2000,3000,4000,6000,8000,12000,16000; threshold >=2000; chemistry-stratified summaries; leave-one-library-out; minimum 20 cells per stratum sensitivity. Eligibility uses original total to preserve denominators; binning excludes both target counts. Report observed/expected, absolute excess, informative strata and positive/negative library directions, with undefined ratios when expected zero. No significance claim. Positive excess in both full-sample grids at both thresholds is descriptive corroboration; otherwise mixed or absent. No biological activity or flux inference. No changes to endpoints after observing results without explicit labeling.

## Discovery results
- DAGLB–MGLL, 1000, coarse: observed 5760, expected 5595.634, ratio 1.0294; positive leave-prefix-out 7/7.
- DAGLB–MGLL, 1000, fine: observed 5760, expected 5632.570, ratio 1.0226; positive leave-prefix-out 7/7.
- NAPEPLD–FAAH, 1000, coarse: observed 218, expected 153.989, ratio 1.4157; positive leave-prefix-out 7/7.
- NAPEPLD–FAAH, 1000, fine: observed 218, expected 159.785, ratio 1.3643; positive leave-prefix-out 7/7.
- DAGLB–MGLL, 2000, coarse: observed 5641, expected 5498.182, ratio 1.0260; positive leave-prefix-out 7/7.
- DAGLB–MGLL, 2000, fine: observed 5641, expected 5534.073, ratio 1.0193; positive leave-prefix-out 7/7.
- NAPEPLD–FAAH, 2000, coarse: observed 213, expected 152.238, ratio 1.3991; positive leave-prefix-out 7/7.
- NAPEPLD–FAAH, 2000, fine: observed 213, expected 158.033, ratio 1.3478; positive leave-prefix-out 7/7.
