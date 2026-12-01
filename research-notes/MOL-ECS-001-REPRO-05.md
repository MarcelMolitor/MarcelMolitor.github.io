# MOL-ECS-001-REPRO-05 — Compartment model reproduction
2026-12-01 · AI-assisted computational verification; not experimental or peer reviewed.

[Executable Python module](cb2_repro05.py), standard library only. Run `python research-notes/cb2_repro05.py`. Local Python 3.13.5 execution: seven tests passed in 0.164 s; 384 RK4 comparison cases, maximum absolute discrepancy 1.36604905165e-9, matching MODEL-17 to reported precision. MODEL-16 table reproduced within 1e-6; tests cover initial conditions, equal effective gains, product invariance, one surface-only reference value, invalid engagement, and RK4 verification. These are synthetic mathematical verification tests, not validation of receptor biology. MODEL-18 through MODEL-22 not reproduced by this module. Hosted CI run unverified. Next prioritize quantitative experimental primary data and executable reproduction of statistical benchmarks.

Deutsch: Sieben lokal bestandene Tests, 384 numerische Gegenprüfungen. Keine biologische Validierung.
