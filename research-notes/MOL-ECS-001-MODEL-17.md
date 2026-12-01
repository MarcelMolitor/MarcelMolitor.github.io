# MOL-ECS-001-MODEL-17 — Identifiability and numerical verification
2026-12-01 · AI-assisted mathematical analysis; not experimental or peer reviewed.

Extends [MODEL-16](MOL-ECS-001-MODEL-16.md). Constant surface and intracellular engagement u_s,u_e; conserved receptor pool. Let p=b*u_s and q=b*alpha*u_e. Then Y'+k_y Y=p R+q(1-R). If k_y is known and R and Y are observed continuously without error, and R is nonconstant, p and q are structurally identifiable: two distinct R values yield a nonsingular two-by-two linear system with determinant R1-R2. If R is constant, only p R+q(1-R) is identifiable. When u_s is known nonzero, b=p/u_s; if b is also nonzero and u_e is known nonzero, alpha=q/(b*u_e). Unknown u_e confounds alpha with u_e; for positive c, replacing alpha by c*alpha and u_e by u_e/c preserves predictions whenever transformed parameters are admissible. Unknown surface engagement likewise confounds b and k_int with u_s unless separately constrained. These are conditional structural results, not practical estimates from noisy data. Unknown k_y not resolved here.

## Numerical cross-check
Define lambda=r+i*u_s, R_inf=r/lambda, H=(1-exp(-k_y*t))/k_y, M=(exp(-lambda*t)-exp(-k_y*t))/(k_y-lambda), equal-rate limit t exp(-k_y*t). Then Y=b[alpha*u_e*H+(u_s-alpha*u_e)(R_inf*H+(1-R_inf)*M)]. Stable quotient evaluated with expm1. Compare with classical RK4 integrating the original R,Y equations, maximum step 0.02 h, R0=1,Y0=0. Grid: r=.15,b=-1,i=.2/.8,u_s=.5/1,u_e=0/.5/1,alpha=0/.5/1/2,k_y=.25 or lambda,t=.5/2/6/24 h. Executed both algorithms in JavaScript: 384 grid cases; maximum absolute discrepancy across R and Y 1.3660490517e-9. This checks implementation agreement, not biological validity; no independent investigator or archived executable yet.

## Next steps
Measure compartment engagement independently; avoid interpreting the fitted product as intrinsic intracellular efficacy. Quantify practical identifiability with noise, unknown decay and realistic calibration. No empirical fitting, no biological validation. MODEL-16's threshold only applies to fixed shared engagement and gain assumptions.

Deutsch: Bei variierender Rezeptorverfügbarkeit sind unter idealen Bedingungen zwei effektive Signalkoeffizienten bestimmbar. Intrazelluläre Wirksamkeit und Engagement bleiben ohne Zusatzinformation untrennbar. Numerische Gegenprüfung durchgeführt.
