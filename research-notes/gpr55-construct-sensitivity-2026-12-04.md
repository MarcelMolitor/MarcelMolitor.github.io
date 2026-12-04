# GPR55 construct sensitivity analysis — 2026-12-04

Post-hoc descriptive analysis of the nine development models, using [executed construct audit](gpr55-construct-sequence-audit-2026-12-04.json). Original reference groups and thresholds unchanged. Gap = minimum inactive-reference distance minus maximum comparison distance.

## all
Inactive reference: 9TC7, 9TC8, 9IYA; comparison: 9TC9, 9GE2, 9GE3, 8ZX4, 8ZX5, 9IY8.

- M274_F239: gap 1.119362 Å (min 10.209830, max 9.090468)
- R119_Y288: gap 1.240972 Å (min 14.622335, max 13.381364)
- mean: gap 1.211067 Å (min 12.446983, max 11.235916)

## exclude C287 substitutions
Inactive reference: 9TC7, 9TC8; comparison: 9TC9, 9GE2, 9GE3, 9IY8.

- M274_F239: gap 1.129895 Å (min 10.209830, max 9.079935)
- R119_Y288: gap 1.723022 Å (min 14.739429, max 13.016407)
- mean: gap 1.432345 Å (min 12.480515, max 11.048171)

## exclude all sequence differences
Inactive reference: none; comparison: 9GE2, 9GE3.

- M274_F239: not estimable
- R119_Y288: not estimable
- mean: not estimable

Removing all C287 substitutions preserves separation in the retained six models. This shows those substitutions are not necessary for separation within this dataset; it does not rule out causal effects of substitutions, coupling, construct design or shared provenance. The two retained inactive-reference entries share S108K, so this is not an independent replication. Excluding all mapped sequence differences removes the entire inactive reference group; a canonical-only comparison is not estimable. No new structures or experimental data, no threshold fitting, no claim of novelty or biological validation.
