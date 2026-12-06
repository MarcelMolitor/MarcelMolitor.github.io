# MOL-GPR18-003 — inflammatory priming and GPR18-associated resolution states

**MOLITOR Research · 6 December 2026**  
**Status:** literature synthesis and hypothesis update; not a new experimental result.

## Why this update matters

A 2026 PNAS study directly examined transcriptional regulation and function of GPR18 in macrophages:

Mena HA, Patsalos A, Altomare J, et al. *Transcriptional regulation and function of GPR18 in macrophage subtype specification.* Proceedings of the National Academy of Sciences. 2026;123(41):e2612173123. DOI: [10.1073/pnas.2612173123](https://doi.org/10.1073/pnas.2612173123). PMID: 42848422.

The study reports that:
- Gpr18 expression in murine bone-marrow-derived macrophages is induced by IFNγ and ligands for multiple TLRs.
- LPS increased NF-κB p65 binding at the Gpr18 locus; IFNγ increased IRF1 binding. The authors report causal contributions of NF-κB p65 and IRF1 to stimulus-dependent Gpr18 induction.
- Myeloid Gpr18 deficiency altered inflammatory-cell accumulation and resolution-phase macrophage transcriptomes in inflammatory models.
- RvD2 stimulation changed selected macrophage genes, including Nr1h3, Igf1 and Gpnmb, in the reported BMDM experiments.

This provides mechanistic context for the idea that inflammatory exposure can prime myeloid cells to express GPR18, while GPR18 contributes to subsequent phenotype transitions. The work concerns macrophages, not a direct validation in microglia.

## Relation to our existing analysis

Our GSE173337 discovery analysis found a strong positive GPR18–Nlrc5 association after within-cell centering (r=0.807 in the corrected representation; r=0.852 in the log-normalized representation). NLRC5 met the reported BH threshold in both representations. Our external analyses remain qualified: GSE90046's prespecified six-cell model did not pass its two-target BH threshold, and the human GSE249315 association is sensitive to additional QC/global-expression adjustment.

The PNAS paper makes a stimulus- and cell-state-dependent interpretation biologically plausible, but it does not validate our NLRC5 association, establish a microglial mechanism, or show that NLRC5 is downstream of GPR18. The experiments and datasets are not direct replications of GSE173337.

## Updated hypothesis: MOL-GPR18-003

**Inflammatory priming by TLR and interferon signals may increase GPR18 expression in myeloid cells, while GPR18 contributes to subsequent state transitions during inflammation resolution. In microglia, the observed GPR18–NLRC5 co-expression may mark part of this stimulus-conditioned immune state rather than a direct receptor-to-NLRC5 regulatory pathway.**

### Predictions that can be tested

1. Gpr18 expression should vary with stimulus and time, not simply with a single binary inflammatory label.
2. The association between Gpr18 and Nlrc5 should be tested separately within stimulus/genotype strata and after controlling for independent interferon-state proxies.
3. If a resolution-associated transition is present, late time points may show a different relationship between Gpr18 and inflammatory/repair-associated modules than early TLR/IFN exposure.
4. Gpr18 loss or inhibition should be evaluated separately from ligand stimulation; expression correlations cannot establish receptor function.
5. The same predictions should be tested in microglia-specific experiments before transferring macrophage conclusions to microglia.

## Analysis plan

- Locate the public transcriptomic and supplementary data associated with the PNAS study; verify accession IDs and sample metadata before analysis.
- Extract time, stimulus, genotype, and cell-source labels from the original metadata.
- Reanalyse GSE173337 with explicit stimulus-by-genotype strata and a prespecified IFN module that excludes Gpr18 and Nlrc5.
- In independent microglia datasets, test a limited preregistered panel: Gpr18, Nlrc5, interferon-response genes, TLR/NF-κB markers, and resolution-associated genes.
- Keep macrophage evidence, microglia evidence, and receptor perturbation evidence in separate evidence categories.
- Avoid pathway-level claims until gene-set tests are prespecified and multiplicity-adjusted.

## Interpretation and limitations

This paper strengthens the rationale for investigating GPR18 as a stimulus-regulated myeloid receptor involved in inflammation resolution. It does not show that GPR18 is uniformly anti-inflammatory, that all ligand effects are receptor-specific, or that macrophage results necessarily generalize to microglia. Cell state, stimulus, timing, tissue environment, sex, ligand context, and receptor coupling may all affect the observed phenotype.

No new raw-data reanalysis, functional experiment, or independent replication was performed in this literature update. The hypothesis is a testable synthesis, not a discovery claim.

## References

1. Mena HA et al. PNAS. 2026;123(41):e2612173123. DOI: 10.1073/pnas.2612173123. PMID: 42848422.
2. GPR18–CB2 heteroreceptor interaction in resting and activated microglia. PMID: 29870711. This earlier study reports receptor interaction and functional cross-talk in microglial preparations; it should be interpreted separately from the macrophage genetic study.
