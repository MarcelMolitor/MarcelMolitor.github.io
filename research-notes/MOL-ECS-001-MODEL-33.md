# MOL-ECS-001-MODEL-33 — Off-grid recovery and correlated measurement errors
2026-12-01 · AI-assisted synthetic benchmark, not peer reviewed.

Extends [MODEL-32](MOL-ECS-001-MODEL-32.md). Keep the same 27 fitting templates per family, but generate continuous uniform parameters a in [.369,.425], d in [5,15], third parameter in [35,45] for B or [.75,1.5] for A. Equations and fixed 30/60-minute anchors as MODEL-32 (30-minute amplitude varies). Generate 1000 vectors per family for each design, marginal SD and correlation. Noise per vector: SD*(sqrt(rho)*Z0+sqrt(1-rho)*Zi), independent standard normals, compound-symmetric covariance; rho=0,.5,.8. Compare ordinary SSE (OLS) and known-correlation generalized least squares (GLS), minimizing r'r-rho*(sum r)^2/(1-rho+n*rho) over each template family; omitted common positive factor does not affect ranking. Ties within 1e-10 count half. Both methods use identical vectors. LCG seed 20261202, multiplier 1664525, increment 1013904223, modulus 2^32, uniform (state+.5)/2^32, Box-Muller cosine; draw three parameters then common normal then one normal per time, even at rho=0. Loop order design, SD, rho, family B then A, replicate. No reset. 90,000 vectors total, 9,720,000 template scores. 

| Times min | SD pp | rho | OLS accuracy | GLS accuracy | OLS correct B/A (each 1000) | GLS correct B/A |
|---|---:|---:|---:|---:|---|---|
| 30, 40, 45, 60 | 2 | 0 | 64.15% | 64.15% | 701/582 | 701/582 |
| 30, 40, 45, 60 | 2 | 0.5 | 67.95% | 68.15% | 721/638 | 728/635 |
| 30, 40, 45, 60 | 2 | 0.8 | 69.90% | 71.40% | 731/667 | 758/670 |
| 30, 40, 45, 60 | 5 | 0 | 58.25% | 58.25% | 692/473 | 692/473 |
| 30, 40, 45, 60 | 5 | 0.5 | 58.20% | 58.75% | 645/519 | 660/515 |
| 30, 40, 45, 60 | 5 | 0.8 | 62.60% | 63.95% | 658/594 | 669/610 |
| 30, 40, 45, 60 | 10 | 0 | 57.00% | 57.00% | 726/414 | 726/414 |
| 30, 40, 45, 60 | 10 | 0.5 | 55.80% | 55.25% | 685/431 | 715/390 |
| 30, 40, 45, 60 | 10 | 0.8 | 57.15% | 58.60% | 641/502 | 704/468 |
| 30, 45, 60, 75 | 2 | 0 | 86.80% | 86.80% | 892/844 | 892/844 |
| 30, 45, 60, 75 | 2 | 0.5 | 87.10% | 88.60% | 900/842 | 898/874 |
| 30, 45, 60, 75 | 2 | 0.8 | 87.60% | 94.40% | 905/847 | 950/938 |
| 30, 45, 60, 75 | 5 | 0 | 70.25% | 70.25% | 749/656 | 749/656 |
| 30, 45, 60, 75 | 5 | 0.5 | 70.40% | 73.50% | 738/670 | 756/714 |
| 30, 45, 60, 75 | 5 | 0.8 | 73.55% | 80.90% | 791/680 | 855/763 |
| 30, 45, 60, 75 | 10 | 0 | 60.20% | 60.20% | 671/533 | 671/533 |
| 30, 45, 60, 75 | 10 | 0.5 | 62.65% | 62.40% | 733/520 | 678/570 |
| 30, 45, 60, 75 | 10 | 0.8 | 63.00% | 70.50% | 762/498 | 733/677 |
| 30, 40, 60, 90 | 2 | 0 | 90.20% | 90.20% | 932/872 | 932/872 |
| 30, 40, 60, 90 | 2 | 0.5 | 91.65% | 93.95% | 958/875 | 955/924 |
| 30, 40, 60, 90 | 2 | 0.8 | 92.65% | 98.15% | 964/889 | 981/982 |
| 30, 40, 60, 90 | 5 | 0 | 67.85% | 67.85% | 831/526 | 831/526 |
| 30, 40, 60, 90 | 5 | 0.5 | 69.85% | 73.95% | 869/528 | 866/613 |
| 30, 40, 60, 90 | 5 | 0.8 | 72.80% | 82.15% | 902/554 | 898/745 |
| 30, 40, 60, 90 | 10 | 0 | 57.15% | 57.15% | 776/367 | 776/367 |
| 30, 40, 60, 90 | 10 | 0.5 | 58.70% | 61.55% | 848/326 | 800/431 |
| 30, 40, 60, 90 | 10 | 0.8 | 60.40% | 68.80% | 880/328 | 813/563 |
| 20, 30, 60, 75 | 2 | 0 | 81.55% | 81.55% | 920/711 | 920/711 |
| 20, 30, 60, 75 | 2 | 0.5 | 83.50% | 84.70% | 942/728 | 944/750 |
| 20, 30, 60, 75 | 2 | 0.8 | 82.00% | 90.10% | 935/705 | 980/822 |
| 20, 30, 60, 75 | 5 | 0 | 67.25% | 67.25% | 744/601 | 744/601 |
| 20, 30, 60, 75 | 5 | 0.5 | 66.50% | 68.95% | 735/595 | 765/614 |
| 20, 30, 60, 75 | 5 | 0.8 | 67.95% | 77.10% | 759/600 | 873/669 |
| 20, 30, 60, 75 | 10 | 0 | 57.90% | 57.90% | 605/553 | 605/553 |
| 20, 30, 60, 75 | 10 | 0.5 | 60.60% | 63.35% | 653/559 | 688/579 |
| 20, 30, 60, 75 | 10 | 0.8 | 58.35% | 66.25% | 635/532 | 742/583 |
| 30, 40, 45, 75, 90, 120 | 2 | 0 | 95.50% | 95.50% | 947/963 | 947/963 |
| 30, 40, 45, 75, 90, 120 | 2 | 0.5 | 93.00% | 93.75% | 931/929 | 939/936 |
| 30, 40, 45, 75, 90, 120 | 2 | 0.8 | 90.80% | 95.00% | 923/893 | 958/942 |
| 30, 40, 45, 75, 90, 120 | 5 | 0 | 75.00% | 75.00% | 809/691 | 809/691 |
| 30, 40, 45, 75, 90, 120 | 5 | 0.5 | 74.35% | 76.85% | 842/645 | 827/710 |
| 30, 40, 45, 75, 90, 120 | 5 | 0.8 | 74.70% | 84.25% | 842/652 | 883/802 |
| 30, 40, 45, 75, 90, 120 | 10 | 0 | 63.35% | 63.35% | 776/491 | 776/491 |
| 30, 40, 45, 75, 90, 120 | 10 | 0.5 | 61.65% | 66.10% | 838/395 | 790/532 |
| 30, 40, 45, 75, 90, 120 | 10 | 0.8 | 63.35% | 73.80% | 874/393 | 821/655 |

Computed in JavaScript. Off-grid parameters still belong to the same functional families; this is not out-of-family validation. Correlation is assumed known to GLS, not estimated. Positive common-mode correlation can improve contrast precision at fixed marginal variance; do not interpret this as a general benefit of biological correlation. No actual donor data, empirical noise estimates, assay calibration or experimental power. Different scenario draws prevent paired comparisons across designs/correlation levels. Six-point design has higher cost. Next reproduce the benchmark in standalone software and test model misspecification.
