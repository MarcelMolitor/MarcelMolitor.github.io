# MOL-ECS-001 — Computational phase assessment / Abschluss der rechnerischen Forschungsphase

2026-12-11 · MOLITOR Research · Marcel Molitor · AI-assisted (ChatGPT) · Exploratory, not peer reviewed. This is a consolidated working assessment, not a formal registered release or new DOI.

**Hypothesis:** CB2 effects depend on cellular state and intervention duration. **Verdict: partly supported; not fully validated.** Close the current computational work package, not the biological question. Reopen when matched data become available.

## Evidence synthesis
- State: GSE173337 genotype × stimulus contrasts support context dependence, but strain confounded and one RNA time point. Psmb8 and the relative immunoproteasome score are stimulus-sensitive; Poly I:C relative effect survives six variants (balanced −0.341, q=.0425). No biochemical activity implication.
- Independent transportability: eLife 96523 19 relevant samples, 21 candidate genes, zero FDR-positive; proteasome relative score −0.099 q=.992. GSE252964 pools: relative score −0.127, no biological inference. GSE250616 human infected paired JWH133 vs vehicle, four sources: relative score +0.260 q=.290. These differing effects are not matched replications, no cross-study pooling.
- Duration: human PBMC cAMP models and ligand pERK kinetics support time-dependent signaling, not a joint biological state-by-duration test. ICH/zymosan follow inflammatory time rather than independently varied CB2 exposure. Retromer/arrestin and LPS/IFNg expression data motivate mechanism, not causal joint evidence.
- Specificity: Taylor et al. macrophage migration persists in KO; agonist activity alone is not proof of CB2-specific action. Sobue supplement Psmb8 interaction q=.0094 in a limited four-endpoint family, but conditioned medium in astrocytes, not direct receptor-specific effect.
- Genotype QC: GSE173337 and GSE252964 elevated Cnr2 feature abundance in KO labels, eLife 96523 reduced but nonzero; alleles differ. GSE252964 exon-level retrieval blocked (HTTP 404); no functional receptor or sample mislabeling inference.
- No verified independent full-factorial CB2 perturbation × cellular state × exposure duration dataset. No new discovery claim.

## Re-execution evidence
All four following scripts re-executed locally on the retained source files; output byte comparison passed. These SHA256 hashes refer to the original indented local JSON bytes, not necessarily minified GitHub copies.
| Source | SHA256 |
|---|---|
| GSE173337 proteasome | 9b4d516172c328cac1796dccca657df7f8dbf85eaec011dca950c1e16a3f6ef8 |
| GSE250616 proteasome | 7864deec33347f8954e32a8c950b6a64296523607861a897bd531eae165b1f21 |
| GSE252964 proteasome | 27fbdc1918aed909e305d588f1dfd9312ba42c41c457c5232abda884f904b300 |
| eLife 96523 proteasome | 7b2ba29c041b50f2f43ff314793c8db7a1eaa1e9ec741f5fa2fb4e126c3270e7 |

## Future validation design
Proposed design, not performed: 2 × 2 × 2 ligand/vehicle, resting/defined activated state, short/long exposure, sampling at matched time since stimulus, with independent donor blocks. Apply prespecified primary endpoint (e.g. TNF secretion) and receptor specificity controls (independent genotype/rescue or validated receptor-specific blockade), separately check toxicity and viability. Define triple contrast as difference of treatment×duration contrasts across states; use donor-specific eight-condition contrast and independent donor-level inference, not technical wells. Separate drug specificity and timing; negative controls and all contrasts reported. Determine biologically relevant effect threshold before data; independent replication and confidence intervals required.

Illustrative power analysis, 80% power, two-sided alpha .05, common variance independent design or blocked paired-donor contrast. Independent d = triple contrast / within-cell residual SD; blocked d = triple contrast / donor-level contrast SD (not directly comparable). At d=.5, independent 252 per cell, blocked 34 donors; d=1, 64 per cell or 10 donors. These are conditional planning examples, not empirical estimates or recommended final sample sizes. No correction for multiple primary endpoints/dropout; actual pilot variance required. [Code](mol-ecs-001-factorial-power.py), [output](mol-ecs-001-factorial-power-results.json).

DE: Die rechnerische Forschungsphase ist dokumentiert und abgeschlossen; die biologische Hypothese bleibt offen und teilweise gestützt. Die nächsten Hypothesen können bearbeitet werden, während MOL-ECS-001 bei passenden neuen Daten wieder aufgenommen wird. Keine experimentelle Bestätigung oder neue DOI. EN: Close the current computational phase only; retain outstanding validation gates, proceed to the next hypothesis in register order when appropriate.
