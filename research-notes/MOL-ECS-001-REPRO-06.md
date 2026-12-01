# MOL-ECS-001-REPRO-06 — Four-state trafficking verification
2026-12-01 · AI-assisted computational verification, not experimental or peer reviewed.

[Python module](cb2_repro06.py), standard library only. Run `python research-notes/cb2_repro06.py`. Local execution repeated: all seven tests passed. 180 constant-rate and 16 control/piecewise RK4 cases, maximum absolute difference 7.80022268998e-9; maximum numerical mass residual 4.66293670343e-15; minimum including zero 0. RK4 propagates all four variables separately with maximum step .01 h and splits at the 1 h transition. MODEL-23 table and MODEL-24 ambiguity reproduced. No experimental fit or biological validation. Hosted CI unverified.
