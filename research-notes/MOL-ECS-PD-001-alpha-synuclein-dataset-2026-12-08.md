# MOL-ECS-PD-001 — CB2, alpha-synuclein and NLRP3

2026-12-08. Targeted primary-source screening and dataset identification. No original data analysis.

- [PMID 42763829](https://pubmed.ncbi.nlm.nih.gov/42763829/): AAT attenuates alpha-syn-associated inflammatory signaling; effects diminished in Cnr2-deficient microglia.
- [PMID 36162511](https://pubmed.ncbi.nlm.nih.gov/36162511/): CB2 loss associated with increased alpha-syn-induced microglial synaptic engulfment in nucleus accumbens.
- [PMID 30381407](https://pubmed.ncbi.nlm.nih.gov/30381407/): Fibrillar alpha-syn activates NLRP3 in mouse microglia; NLRP3 inhibition reduces pathology in mice.
- [PMID 33833060](https://pubmed.ncbi.nlm.nih.gov/33833060/): Alpha-syn activates NLRP3 in human iPSC-derived microglia through TLR2 engagement and mitochondrial damage.
- [PMID 29786072](https://pubmed.ncbi.nlm.nih.gov/29786072/): MPTP-associated NLRP3 activation and dopaminergic degeneration; distinct toxicant model.

## New data candidate
[CRA048855](https://ngdc.cncb.ac.cn/gsa/s/Ew20X8gd) is reported in the [publisher's data availability statement](https://doi.org/10.1186/s43556-026-00583-5) as containing raw and processed RNA-seq. The acute screen uses nucleus accumbens tissue collected two hours after fibrillar alpha-syn or PBS exposure in constitutive Cnr2 knockout and WT mice. Archive files, sample metadata, biological replicate counts and count matrix availability have not been independently checked. The chronic AAV experiment and primary microglia experiments must not be conflated with the acute tissue transcriptome.

## Proposed analysis
Verify sample mapping, genotype, strain, sex, treatment, batch, biological replicates and raw-count format before fitting genotype * stimulus using an appropriate count model. Prespecify Serpina1 paralogs, Nlrp3, Pycard, Casp1, Il1b, Il18, Gsk3b, Capn1, Tlr2, Tlr5 and complement markers. Check paralog mapping and multiple testing. Compare with archived GSE173337 only as a cross-model directional comparison, not direct replication. Whole tissue RNA cannot identify cell-specific expression without additional evidence. RNA abundance does not measure inflammasome assembly, caspase cleavage or receptor engagement. AAT-associated signaling does not establish direct receptor agonism. Constitutive knockout does not isolate adult microglial CB2. Nucleus accumbens synaptic and nonmotor outcomes are not evidence of nigral neuron rescue or clinical efficacy. No new biological validation.
