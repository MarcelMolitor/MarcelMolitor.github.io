# MOL-ECS-001-REPRO-02 — MODEL-15 cross-language regression
2026-12-01 · AI-assisted computational reproduction; not peer reviewed.

[MODEL-15](MOL-ECS-001-MODEL-15.md) was reimplemented in Python using the stable analytic solver from [REPRO-01](MOL-ECS-001-REPRO-01.md). Run `python cb2_repro02.py` with both [cb2_repro02.py](cb2_repro02.py) and [cb2_repro01.py](cb2_repro01.py) in the same directory. Standard library only. The script prints JSON and exits nonzero on any regression mismatch.

Local execution completed successfully: 2560 fits, all 64 matrix entries exactly match MODEL-15, and all four above-tolerance counts are zero. The seven REPRO-01 tests also passed again, with 324 RK4 comparisons and maximum absolute error 1.24881549546e-10. This is cross-language numerical reproduction of selection counts using the same RNG and optimization design, not an independent experiment or proof of global optimum. Individual fitted parameters and losses were not compared against archived original outputs. MODEL-02 through MODEL-14 are not covered by this regression. CI and external reproduction remain pending.

Deutsch: Python-Reproduktion der 64 veröffentlichten MODEL-15-Tabellenwerte vollständig erfolgreich. Keine biologische Validierung.
