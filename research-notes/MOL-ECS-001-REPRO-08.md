# MOL-ECS-001-REPRO-08 — Partial Python replication and CI integration
2026-12-01 · AI-assisted computational verification.

A manually transcribed equivalent Python implementation of REPRO-07, using the five nonbaseline CSV rows as literals, ran under Python 3.13.5. N training/CV RMSE: 11.102159407279 / 11.727241532267854; I: 3.450548199975475 / 7.649029069536036. Both match VALID-05 to five decimals. Execution timed out before D completed; no full regression pass or byte-identical checkout execution claimed. Dedicated 45-minute GitHub Actions job now runs the published REPRO-07 script and archives JSON output; CSV changes trigger workflow. Hosted execution remains unverified. Independent figure digitization and biological validation remain outstanding.
