# MOL-ECS-001-REPRO-04 — Extended invariant tests
2026-12-01 · AI-assisted computational quality assurance.

The core solver and additional invariant tests were executed locally under Python 3.13.5 using `python -m unittest -v cb2_repro01 cb2_repro04`. All 13 tests passed in 0.657 seconds in that environment. 324 RK4 comparisons yielded maximum absolute error 1.24881549546e-10. New coverage: gain linearity, receptor bounds and monotonicity, internalization ordering, initial derivatives, nonfinite time inputs and RK4 refinement. The local files were the available core module and the copied GitHub invariant test source. CI is configured, but a successful hosted run has not been verified. This is software verification, not biological validation.

## Release preparation
Candidate scope: MODEL-01 through MODEL-15 reports, REPRO-01 through REPRO-04 reports, Python solver, MODEL-15 benchmark, invariant tests, JSON output and CI workflow. Clearly distinguish verified solver and MODEL-15 regression from remaining unreplicated analyses. Before archival release: confirm author and license, assemble immutable versioned package, generate checksums, verify all included files, add citation metadata, record software environment, and verify archive contents. No DOI assigned and no Zenodo deposit made.

Deutsch: Alle 13 lokalen Tests bestanden. Veröffentlichungspaket in Vorbereitung; keine biologische Validierung und keine bestätigte DOI.
