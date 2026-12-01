# MOL-ECS-001-MODEL-45 — Continuous bounded refitting of four attenuation families
2026-12-01 · AI-assisted synthetic pilot, not peer reviewed.

Based on [MODEL-44](MOL-ECS-001-MODEL-44.md). Same eight times (10,20,30,35,40,45,50,60), continuous uniform anchor bounds and four generating families. Write C=100+h*b(t;s,i,m,r), where b is the MODEL-42 response minus baseline at unit inhibitory depth. For fixed four timing parameters, minimize SSE exactly in h by clipping sum(b*(y-100))/sum(b^2) to [.369,.425]. Denominator is nonzero for the chosen times and bounds. Compare 243 discrete templates per family against profiled continuous coordinate search. Profile all 81 timing grid combinations, start from best two, initial steps one quarter parameter range, sweep coordinates negative then positive, accept improvement >1e-10, halve steps if no improvement, stop relative steps <1e-5 or 100 sweeps. Include best profiled grid value in final score. This guarantees no worse SSE than discrete grid apart from roundoff, not global optimality. Classify minimum family SSE, ties within 1e-9 share credit. Seed 20261210, same LCG and Box-Muller as MODEL-44. Loop SD 0,2,5; truth family; 100 replicates; draw five uniforms then eight normals even at SD0. Paired methods on same 1200 vectors; 4800 family fits per method. 

| SD pp | Grid correct /400 | Continuous correct /400 | Improved classification count | Worsened classification count | Mean true-family SSE grid | Continuous |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 340 | 400 | 60 | 0 | 6.0177052 | 0.0060130245 |
| 2 | 281 | 289 | 27 | 19 | 24.221129 | 17.385438 |
| 5 | 231 | 248 | 23 | 6 | 128.89453 | 120.40667 |

Confusion matrices (truth rows, predicted columns, P1.5/P2/P3/R):
- SD 0: grid [[83,7,0,10],[15,78,3,4],[0,5,95,0],[15,1,0,84]]; continuous [[100,0,0,0],[0,100,0,0],[0,0,100,0],[0,0,0,100]]
- SD 2: grid [[67,22,2,9],[25,54,19,2],[1,19,80,0],[14,6,0,80]]; continuous [[69,20,1,10],[23,53,19,5],[0,16,84,0],[12,5,0,83]]
- SD 5: grid [[51,19,7,23],[31,36,24,9],[2,20,77,1],[30,2,1,67]]; continuous [[57,19,5,19],[26,39,26,9],[3,19,78,0],[23,2,1,74]]

Computed in JavaScript. Smaller pilot than MODEL-44, different seed; compare methods within this pilot only. Lower residual SSE does not guarantee better family classification; flexible nuisance fitting may also help incorrect families. No global optimum guarantee, no measured errors or biological validation, no independent reproduction. Next independently verify optimizer and seek numerical primary data.
