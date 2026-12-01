# MOL-ECS-001-MODEL-12 — Off-grid continuous fitting benchmark
2026-12-01 · AI-assisted synthetic analysis; not experimental or peer reviewed.

Extends [MODEL-11](MOL-ECS-001-MODEL-11.md). Retain N/T/G/TG, fixed internalization 0.2 or gain magnitude 1 where applicable. All fit recycling and decay. Use MODEL-01 analytic trajectories with negative gain, u=1. Fit by bounded multistart coordinate pattern search in log parameter space. Bounds [recycling, internalization, decay, gain magnitude] = [0.04,0.05,0.06,0.1] to [0.6,1.6,0.9,2]. Starts [0.15,0.2,0.25,1], [0.08,0.7,0.15,0.4], [0.3,1,0.5,1.4], replacing fixed coordinates. Starting log step 0.7; sequential free coordinate moves in ascending coordinate order, negative then positive, clipped to bounds; accept loss improvement >1e-10. Halve step when no move improves; stop at step <=1e-4 or 240 sweeps per start. Retain lowest-loss start. Not guaranteed globally optimal. Near-equal rate limit applied at absolute difference <1e-8.

60 synthetic datasets per truth N/T/G/TG. Internalization/gain magnitudes respectively (0.2,1), (0.73,1), (0.2,0.43), (0.73,0.63). Recycling cycles 0.091/0.183/0.267 by n modulo 3; decay 0.163/0.287/0.417 by floor(n/3) modulo 3. These shared rates are off MODEL-11's grid. Noise SD R=0.05, Y=0.2, independent Gaussian. Train 1,2,6,24 h, test 0.5,4,12,48 h. Select by training weighted RSS + k log(8), k=2,3,3,4; ties by N,T,G,TG order. LCG seed 20261202, multiplier 1664525, increment 1013904223, modulus 2^32, uniform (state+0.5)/2^32; Box-Muller cosine; iterate truth then replicate, train then test, R then Y.

## Selection counts
| Truth | N | T | G | TG |
|---|---:|---:|---:|---:|
| N | 40 | 6 | 12 | 2 |
| T | 0 | 50 | 0 | 10 |
| G | 6 | 1 | 43 | 10 |
| TG | 0 | 38 | 0 | 22 |

## Mean held-out weighted RSS (all fits per truth)
| Truth | N | T | G | TG |
|---|---:|---:|---:|---:|
| N | 11.245 | 12.015 | 11.814 | 12.493 |
| T | 66.063 | 11.690 | 63.099 | 12.605 |
| G | 13.510 | 14.043 | 11.600 | 12.439 |
| TG | 63.617 | 12.087 | 62.015 | 12.625 |

240 synthetic datasets, 960 fits; 1 retained starts stopped above step tolerance. This diagnostic is not proof of optimality. Different synthetic truths and seed from MODEL-11 prevent attributing changes in selection rate solely to optimizer. No real biological data, donor replication or empirical power. Test observations use the same underlying synthetic parameters. Standalone code and independent reproduction pending.

Deutsch: Kontinuierliche begrenzte Mehrstartoptimierung mit synthetischen Ausgangswerten außerhalb des früheren Rasters. Keine experimentelle Validierung.
