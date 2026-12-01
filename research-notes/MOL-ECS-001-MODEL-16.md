# MOL-ECS-001-MODEL-16 — Two-compartment signaling extension
2026-12-01 · AI-assisted mathematical hypothesis; not fitted or peer reviewed.

Motivated by [VALID-01](MOL-ECS-001-VALID-01.md). Retain MODEL-01 trafficking with constant u_s=1 and assume a conserved normalized receptor pool, intracellular fraction 1-R, constant endosomal engagement u_e=1. A=R+alpha(1-R), Y'= -k_y Y+b A. This is a reduced two-compartment output model, not an explicit endosomal trafficking network. alpha is a hypothetical endpoint-specific relative signaling efficacy, not measured. With u_s=u_e=1, A=alpha+(1-alpha)R. Original model recovered at alpha=0. For constant alpha, Y_alpha(t)= (1-alpha)Y_0(t)+alpha*b*(1-exp(-k_y*t))/k_y, where Y_0 is MODEL-01 solution. At alpha=1, Y is independent of trafficking. For general constant u_s,u_e, the trafficking-dependent coefficient is u_s-alpha*u_e; this threshold requires fixed engagements and shared b, decay and initial conditions.

## Synthetic comparison
r=0.15/h, k_y=0.25/h, b=-1, state A internalization 0.2/h, B 0.8/h, R(0)=1,Y(0)=0. Values below are signed differences Y_B-Y_A in arbitrary units (positive means less negative B). Computed from closed form in JavaScript.

| Time h | alpha=0 | alpha=0.5 | alpha=1 | alpha=1.5 | alpha=2 |
|---:|---:|---:|---:|---:|---:|
| 0 | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 0.000000 |
| 0.5 | 0.059646 | 0.029823 | 0.000000 | -0.029823 | -0.059646 |
| 2 | 0.504542 | 0.252271 | 0.000000 | -0.252271 | -0.504542 |
| 6 | 1.151999 | 0.575999 | 0.000000 | -0.575999 | -1.151999 |
| 24 | 1.089920 | 0.544960 | 0.000000 | -0.544960 | -1.089920 |
| 72 | 1.082707 | 0.541353 | 0.000000 | -0.541353 | -1.082707 |

For t>0, R_B<R_A and the sign of Y_B-Y_A reverses as alpha crosses 1 (for b<0). At exactly 1, equal contributions render this endpoint insensitive to internalization, despite differing surface receptor curves. For general engagement, equal effective coefficients rather than equal alpha define the threshold. Neither a reversal nor alpha=1 has been experimentally established. No inference about inflammatory benefit, TNF, ERK magnitude or clinical effect is justified.

## Discriminating tests and limitations
Measure surface and compartment-specific receptor activity with calibrated pathway readouts and verified engagement. Test whether a surface-only model predicts held-out responses versus the extended model; use genetic receptor controls and account for perturbation-specific off-target effects. Surface abundance alone cannot establish intracellular active receptor abundance. Internalized receptor pool can contain inactive, recycling or degradative compartments; synthesis, basal trafficking, separate signaling kinetics and time-varying engagement are omitted. If both compartments have unknown engagement or gain, only combinations may be identifiable. No empirical fitting, biological validation or independent numerical verification. Next derive identifiability conditions and compare independent numerical integration.

Deutsch: Das erweiterte Modell erlaubt eine hypothetische Umkehr des Einflusses der Internalisierung auf die Signalantwort. Der Schwellenwert ist eine mathematische Konsequenz idealisierter Annahmen, kein biologischer Messbefund.
