# MOL-ECS-001-REPRO-01 — Core solver numerical verification
2026-12-01 · AI-assisted computational verification; not peer reviewed.

Source: [MODEL-01](MOL-ECS-001-MODEL-01.md). Executable: [cb2_repro01.py](cb2_repro01.py).
Run: `python cb2_repro01.py` (Python 3, standard library only).

Seven unittest tests were executed in a local Python environment and all passed. Tests cover initial conditions, zero stimulation, equilibrium, rounded MODEL-01 table, near-equal rates, invalid negative time, and independent RK4 integration of the original equations (fixed maximum step 0.01 h). The comparison evaluates 324 parameter/time combinations, maximum absolute difference across R and Y = 1.24881549546e-10, threshold 1e-7. The analytic solution uses expm1 to avoid cancellation near equal rates. The numeric integration is an alternative algorithm, not an external independent investigator's replication. Parameter ranges and threshold are illustrative. No biological data or experimental validation.

The core equation and MODEL-01 table are verified within tested cases; MODEL-02 through MODEL-15 analyses are not independently reproduced here. Next implement a deterministic standalone MODEL-15 benchmark with regression checks against published counts and report mismatches. GitHub CI not executed in this step.

Deutsch: Sieben ausgeführte Softwaretests bestanden; 324 numerische Gegenprüfungen. Kein Nachweis biologischer Gültigkeit und keine vollständige Reproduktion sämtlicher Modellstudien.
