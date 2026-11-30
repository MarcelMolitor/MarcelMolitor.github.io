# MOL-ECS-002 — equal observation budget 01
2026-11-30. AI-assisted synthetic modeling, not peer-reviewed or biologically calibrated.
Verified CI: https://github.com/MarcelMolitor/MarcelMolitor.github.io/actions/runs/46403367896 at commit 3cbddfcba5c53ee4b3d0638ab0cc131a61ee9505. Code: microglia_equal_budget.py. 48 observations per design, balanced across 1, 4 or 8 conditions; 500 repetitions per design and noise level; 4500 fits. Shared standard normal draws, seed 20261130. True weights [0.2,1,0.5], fixed known kinetics.
| Design | Condition number | RMSE SD .005 | RMSE SD .02 | RMSE SD .05 |
|---|---:|---:|---:|---:|
| Combined only | 1318.67049 | 2.002566 | 8.010265 | 20.025662 |
| Factorial | 8.58715 | .033372 | .133489 | .333722 |
| Multiple doses | 9.59350 | .038466 | .153864 | .384659 |
At noise SD .02, empirical interaction median and 5th–95th percentiles: combined .865543 [-12.464076,14.004611]; factorial .502433 [.272728,.719684]; multiple doses .487820 [.261561,.754189]. Factorial RMSE about 13.24% lower than multiple doses in this specific setup. All designs full column rank, combined-only severely ill-conditioned. The factorial design performed best among the three tested designs, not globally optimal. Equal observations do not imply equal experimental cost; independent Gaussian noise and known kinetics are assumptions. Shared noise draws and linear model explain proportional RMSE across noise scales. No independent biological replicates or empirical validation. Next: synthetic kinetic misspecification, joint nonlinear recovery and held-out condition prediction. No claim about actual CB2–GPR55 interaction.
