# Lysosomal and ECS transcript interactions across TLR stimuli in GSE173337

**MOLITOR Research · 6 December 2026**  
**Status:** exploratory secondary analysis summary; not peer reviewed; not an independent replication.

## Research question

Do genotype-associated expression-response differences in selected endolysosomal and ECS-related transcripts vary between TLR4 (LPS/IFN-γ), TLR3 (PolyI:C) and TLR9 (CpG) stimulation in primary microglia?

## Dataset and design

GSE173337 contains bulk RNA-seq from primary neonatal mouse microglia, with WT and CB2−/− groups under unstimulated conditions and three TLR-ligand conditions: LPS/IFN-γ, PolyI:C and CpG. The published design reports WT unstimulated n=6 and n=3 in each of the other genotype/stimulus groups, for 27 samples overall. The original paper describes TLR4, TLR3 and TLR9 stimulation and reports attenuated broad inflammatory responses in CB2−/− microglia across all three ligands.

The table summarized here is the existing MOLITOR exploratory uncertainty output: 10 preselected genes × 3 stimulus interaction contrasts (30 tests), with coefficient, standard error, approximate degrees of freedom, 95% confidence interval, nominal p and BH-adjusted q across those 30 tests. These are not genome-wide adjusted results. The derived interaction table is not a substitute for re-running the raw integer counts with DESeq2/edgeR and checking the original sample manifest, batch and strain structure.

## Selected results

| Gene | LPS interaction (q) | PolyI:C interaction (q) | CpG interaction (q) |
|---|---:|---:|---:|
| Npc2 | −0.431 (0.000282) | −0.530 (0.000133) | +0.610 (0.000076) |
| Lamp2 | −0.332 (0.000282) | −0.706 (0.000679) | +0.179 (0.00880) |
| Ctsd | +0.573 (0.00324) | +0.669 (0.00404) | +0.770 (0.000968) |
| Lamp1 | −0.082 (0.305) | +0.008 (0.951) | +0.376 (0.00239) |
| Ctsb | −0.148 (0.0481) | −0.071 (0.337) | +0.437 (0.000524) |
| Gpr55 | −1.227 (0.0481) | −1.445 (0.0178) | −0.010 (0.974) |
| Lipa | −0.025 (0.909) | +1.320 (0.000524) | +0.523 (0.00147) |
| Abhd4 | +0.563 (0.00464) | +0.923 (0.000968) | +0.566 (0.00611) |

Values are coefficients from the existing derived output, with BH q in parentheses. Signs are reported as stored; interpretation of direction must follow the exact contrast coding in the archived analysis script. The table must not be interpreted as a direct effect of CB2 on lysosomal function.

## Interpretation

1. **The response is not uniform across TLRs.** Npc2 and Lamp2 show negative coefficients for LPS/IFN-γ and PolyI:C but positive coefficients for CpG. This is compatible with stimulus-specific genotype-associated transcriptional patterns, not a single generic “lysosomal programme”.
2. **Ctsd differs from Npc2/Lamp2.** Its coefficient is positive in all three contrasts in this output. This heterogeneity argues against collapsing all lysosomal genes into one score without a prespecified, biologically justified module.
3. **Gpr55 is stimulus-dependent in this panel.** Its LPS and PolyI:C coefficients are negative and pass the 30-test BH threshold, while the CpG coefficient is essentially zero (q=0.974). This is an exploratory association, not evidence that GPR55 directly regulates lysosomal genes.
4. **Lamp1 is not a universal marker of the pattern.** Its signal is only present in the CpG contrast in this panel.
5. **Atp6v0e2 is not included in this 30-test table.** The previous ATP6V0E2 rank observation must remain separate; this table does not validate it.

## Important limitations

- The three stimuli are distinct pathways: TLR4 uses MyD88 and TRIF-related signaling, TLR3 signals through TRIF, and TLR9 signals through MyD88. Their effects should not be pooled as interchangeable replicates.
- Sample sizes are small, particularly the n=3 genotype/stimulus cells; uncertainty and model sensitivity matter.
- Genotype and strain background may be partly confounded; this limits causal attribution to Cnr2 deletion.
- Interaction coefficients are from a selected, derived panel and approximate tests. BH q values apply only to the 30 listed tests, not the whole transcriptome or all exploratory work.
- The two expression matrices used in prior analyses are alternative representations of the same experiment, not independent replications.
- Transcript abundance does not measure lysosomal pH, acidification, cathepsin maturation, autophagic flux, or lysosomal activity.
- No direct protein or functional validation is available.

## Next reproducible steps

1. Recover the exact script and metadata that generated the 30-test output; verify coefficient coding, group labels and batch covariates.
2. Refit the full 27-sample raw-count dataset using a negative-binomial model with genotype, stimulus and genotype×stimulus terms; retain the six WT unstimulated controls and document any batch structure.
3. Prespecify a small lysosomal gene set (including Npc2, Lamp1/2, Ctsb/d, Lipa and curated V-ATPase subunits) before testing; use a gene-set test that accounts for gene correlation.
4. Re-run sensitivity analyses with and without strain/batch covariates only where the design is identifiable; report rank deficiency rather than overfit.
5. Seek an independent experiment with animal-level replication and matched genotype-by-TLR conditions. Until then, label these findings as discovery-only.

## Primary sources and data

- GEO GSE173337: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE173337
- Reusch et al. (2021), *Cannabinoid receptor 2 is necessary to induce toll-like receptor-mediated microglial activation*, Glia 70:71–88. DOI: https://doi.org/10.1002/glia.24089
- Original MOLITOR derived outputs: `MOLITOR_GSE173337_interactions.csv`, `MOLITOR_GSE173337_exploratory_uncertainty.csv`, and `MOLITOR_GSE173337_expression.csv`.

## Kurzfassung auf Deutsch

Die vorhandene explorative 30-Test-Auswertung zeigt stimulusabhängige Interaktionsmuster: Npc2 und Lamp2 weisen negative Koeffizienten bei LPS/IFN-γ und PolyI:C, aber positive bei CpG auf. Ctsd zeigt positive Koeffizienten bei allen drei Stimuli. Gpr55 ist in dieser Auswertung bei LPS/IFN-γ und PolyI:C, nicht aber bei CpG auffällig. Das spricht gegen ein einheitliches lysosomales Antwortmuster. Die q-Werte gelten nur für die 30 vorselektierten Tests. Kleine Gruppen, mögliche Stamm-/Batch-Konfundierung und die fehlende funktionelle Validierung verhindern kausale Aussagen. Als nächster Schritt ist eine saubere Rohcount-Neuanalyse des vollständigen 27-Proben-Designs erforderlich.

## Critical design audit: genotype–strain confounding

The complete local sample manifest contains 27 samples in eight genotype-by-stimulus cells. WT samples are annotated as C57BL/6J, whereas CB2−/− samples are annotated as B6.Cg-Cnr2tm1Zim. This means genotype and strain/background are perfectly aligned in the manifest; they are not separately estimable from these samples. WT unstimulated controls have n=6, while the other seven cells have n=3 each. GEO lists the same 27 accessions and confirms the overall design (GSE173337).

**Consequence:** no model can cleanly separate a Cnr2-deletion effect from genetic-background effects using this dataset alone. Adding both genotype and strain as fixed effects would be rank-deficient because they encode the same grouping. The interaction table above should therefore be described as a genotype/strain-associated stimulus pattern, not a CB2-specific causal effect. A DESeq2/edgeR re-fit can improve count-modeling and contrast uncertainty, but cannot resolve this structural confounding. The original paper's biological conclusions remain important context, but they do not remove the limitation of this secondary reanalysis.

### Required validation design
Use littermate controls on a matched genetic background (ideally WT and Cnr2−/− littermates), with each genotype represented under vehicle, LPS/IFN-γ, PolyI:C and CpG, and at least three independent animals per cell (preferably more after power analysis). Randomize culture/preparation and sequencing batches across all genotype×stimulus cells. For a rescue/causality test, include CB2 re-expression or a suitable pharmacological/genetic rescue arm. Keep animal as the biological unit; technical libraries are not independent replicates.

### Correction to interpretation
The current dataset supports a hypothesis-generating association between the combined genotype/background groups and stimulus-specific transcript patterns. It does **not** by itself establish that CB2 loss causes the lysosomal changes. This limitation applies to all genes and pathways in the GSE173337 comparison, not only the lysosomal panel.
