# MOL-ECS-001-MODEL-10 — Synthetic refitting benchmark
2026-12-01 · AI-assisted simulation; not peer reviewed.

Compare MODEL-08 trafficking T (fit k_int, fixed b=-1) and gain G (fixed k_int=0.2, fit magnitude of b). Shared k_rec=0.15, k_y=0.25, u=1 assumed known. Synthetic truths T=(0.8,-1), G=(0.2,-0.36739775049399526). Independent Gaussian noise SD R=0.05, Y=0.2. 200 simulated datasets per truth per design and endpoint combination. T fitted by exhaustive grid 0.05–1.55/h step 0.005; G by bounded least squares gain magnitude 0.05–3. Compare weighted residual sums of squares; ties within 1e-9 recorded separately. Both models have one fitted parameter. No null or combined model included yet. Pseudorandom LCG seed 123456789, multiplier 1664525, increment 1013904223, modulus 2^32, uniform (state+0.5)/2^32; Box–Muller cosine transform, two fresh uniforms per noise draw. Draw R then Y for each time even when R not analyzed. Iterate rows in table order, T then G truth, then 200 replicates.

| Times h | Endpoints | T correctly selected /200 | G correctly selected /200 | T ties | G ties |
|---|---|---:|---:|---:|---:|
| 1, 2, 4, 6 | Y only | 150 | 159 | 0 | 0 |
| 1, 2, 4, 6 | R+Y | 200 | 200 | 0 | 0 |
| 1, 2, 6, 24 | Y only | 173 | 158 | 0 | 0 |
| 1, 2, 6, 24 | R+Y | 200 | 200 | 0 | 0 |
| 24 | Y only | 0 | 200 | 2 | 0 |
| 24 | R+Y | 200 | 197 | 0 | 0 |

Results are conditional on fixed shared rates, chosen synthetic truths, noise, parameter bounds and fitting resolution. Single-endpoint grid discretization may arbitrarily favor continuous gain fitting; do not interpret this as evidence of biological discrimination. No empirical power, no held-out validation, no donor variability. Next compare continuous fitting for both mechanisms, jointly unknown shared rates, null and combined models, and out-of-sample prediction. Calculations performed in JavaScript; standalone reproduction code pending.

Deutsch: Synthetischer Vergleich mit jeweils einem angepassten Parameter. Keine experimentelle Validierung. Die Ergebnisse gelten nur für die gewählten Modellannahmen.
