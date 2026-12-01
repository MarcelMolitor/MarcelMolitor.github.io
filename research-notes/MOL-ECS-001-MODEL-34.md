# MOL-ECS-001-MODEL-34 — Open-set model rejection under synthetic misspecification
2026-12-01 · AI-assisted synthetic benchmark, not peer reviewed.

Based on REPRO-10 / MODEL-33. Use same pulse, B and A curves and 27 fitting templates per family. Generate continuous a=.369+.056u, d=5+10u, s=35+10u, r=.75+.75u, w=.25+.5u. Two omitted families: H=w*B+(1-w)*A (hybrid), L=A-15*g(t;60,20) (late inhibitory pulse in percentage points). These preserve 30/60-minute anchors. H is near the candidate families, L deliberately more distinct. Neither represents established biology. Add iid normal noise SD 2,5,10 pp. Score minimum standardized SSE across both grids. Calibrate rejection threshold separately per design/noise using 2000 B and 2000 A off-grid simulations, empirical 95th percentile (rank 3800). Independent test draws: 2000 each B,A,H,L. Reject if score strictly exceeds threshold; otherwise select smaller SSE, ties A. LCG seed 20261203, same multiplier/increment/uniform and Box-Muller as MODEL-33; draw five uniforms per vector in order above, then normal per time; loop design, SD, calibration B/A, test B/A/H/L, replicate. No reset. 72,000 vectors total; 3,888,000 template evaluations.

| Times min | SD pp | Threshold | B rejection | A rejection | H rejection | L rejection | B accepted correct | A accepted correct |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 30, 40, 60, 90 | 2 | 6.48920 | 4.25% | 4.75% | 2.80% | 100.00% | 89.75% | 81.00% |
| 30, 40, 60, 90 | 5 | 6.68349 | 4.75% | 4.00% | 3.95% | 64.80% | 78.05% | 51.20% |
| 30, 40, 60, 90 | 10 | 7.23554 | 4.80% | 4.65% | 5.10% | 21.30% | 74.35% | 33.85% |
| 30, 40, 45, 75, 90, 120 | 2 | 10.55613 | 6.35% | 4.00% | 6.70% | 100.00% | 88.70% | 91.85% |
| 30, 40, 45, 75, 90, 120 | 5 | 9.35162 | 6.25% | 5.35% | 4.45% | 94.75% | 79.20% | 66.40% |
| 30, 40, 45, 75, 90, 120 | 10 | 9.95644 | 5.65% | 6.15% | 4.95% | 37.90% | 74.75% | 43.60% |

Computed in JavaScript. Without rejection every omitted-family sample receives a candidate label, necessarily wrong as a generating-family label. Rejection means lack of fit, not discovery of an alternative mechanism. Accepted correct percentages use all 2000 vectors per family as denominator. Calibration assumes known noise SD, equal family mixture and matching parameter distributions; no guarantee under distribution shift. Hybrid curves can be practically indistinguishable from candidates, so acceptance is not validation. No real data, biological inference or independent reproduction. Next evaluate unknown noise and external primary data.
