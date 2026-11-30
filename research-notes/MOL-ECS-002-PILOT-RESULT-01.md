# MOL-ECS-002 — exploratory pilot result 01
2026-11-30. AI-assisted secondary analysis, not peer-reviewed.
Source: GSE204702, GSM6186059 PM052. Verified workflow https://github.com/MarcelMolitor/MarcelMolitor.github.io/actions/runs/46397085008 at commit ce0e38f409e0af470a6870b3b6c5ce8e024730ae. Original input and positional annotation mapping as documented in prior protocol and QC. All 1904 annotation positions passed reproduced QC in prior run. Independent barcode identity not confirmed.
| Threshold | Neither | CNR2 only | GPR55 only | Both | Total |
|---|---:|---:|---:|---:|---:|
| >=1 UMI | 1898 | 1 | 5 | 0 | 1904 |
| >=2 UMI | 1904 | 0 | 0 | 0 | 1904 |
At >=1 UMI, CNR2-only detection 0.05252%, GPR55-only 0.26261%, neither 99.68487%. At >=2 UMI no detected targets. Counts from successful workflow logs, not independently replicated. No donor-level population inference. Under an illustrative independence model with fixed observed margins, expected joint detection is 1*5/1904=0.002626 cells; zero overlap is therefore unsurprising and not evidence against biological interaction. Sparse detection, ambient RNA, sequencing depth, mapping, donor and tissue variation remain limitations. RNA detection cannot establish receptor protein expression, physical complexes or functional interaction. Hypothesis remains inconclusive. Next: verify annotation identity independently, evaluate sequencing depth and microglial marker detection, replicate across independent donors with documented metadata. No clinical claims.
