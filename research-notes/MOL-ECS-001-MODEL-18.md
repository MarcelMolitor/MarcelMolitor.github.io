# MOL-ECS-001-MODEL-18 — Practical identifiability of effective signaling coefficients
2026-12-01 · AI-assisted synthetic analysis; not experimental or peer reviewed.

Extend [MODEL-17](MOL-ECS-001-MODEL-17.md). Assume trafficking known exactly: r=.15/h, i=.8/h, u_s=1, R(0)=1, Y(0)=0. True effective coefficients p=-1,q=-.6, decay k=.25/h. Y=p J+q(H-J), with H and J as in MODEL-17 (J is convolution of R with exponential decay). Compare three four-time designs and two independent Gaussian Y noise SDs. For each design/noise pair simulate 200 datasets. Fit p,q by unconstrained two-column ordinary least squares at known k=.25 or profile over 181 equally spaced k values from .07 to .61/h inclusive, step .003. Select minimum RSS, first minimum on tie. True k lies on grid. No sign constraints on fitted coefficients. LCG seed 20261218, multiplier 1664525, increment 1013904223, modulus 2^32, uniform (state+.5)/2^32; Box-Muller cosine; iterate design order then SD then replicate then time. Separate noise draws across designs. RMSE pooled over p and q and replicates; grid-edge count for unknown k.

| Times h | Y SD | RMSE known k | RMSE unknown k | Boundary fits /200 |
|---|---:|---:|---:|---:|
| 0.5, 2, 6, 24 | 0.05 | 0.04745 | 0.10682 | 0 |
| 0.5, 2, 6, 24 | 0.2 | 0.18858 | 0.45498 | 35 |
| 1, 2, 4, 6 | 0.05 | 0.05704 | 0.26531 | 23 |
| 1, 2, 4, 6 | 0.2 | 0.20409 | 0.48759 | 139 |
| 12, 24, 48, 72 | 0.05 | 0.64868 | 32.46992 | 152 |
| 12, 24, 48, 72 | 0.2 | 2.32220 | 71.06219 | 163 |

1200 synthetic datasets; 2400 model fits (including profile searches). Large errors may result from nearly collinear basis functions, especially late-only designs, and unknown decay. Results conditional on exact trafficking, chosen truth, noise and bounds; not empirical uncertainty or assay performance. No noisy R, calibration uncertainty, donor variation or biological validation included. Computed in JavaScript; standalone reproduction pending. Next compare paired noise draws and independent decay calibration, and add parameter uncertainty in R.

Deutsch: Praktische Bestimmbarkeit zweier effektiver Signalanteile bei unbekannter Abklingrate. Rein synthetischer Vergleich, keine experimentelle Parameterschätzung.
