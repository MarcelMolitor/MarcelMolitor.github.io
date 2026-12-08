# MOL-ECS-008 — 2-AG timing and reward prediction

2026-12-08. Targeted primary-source screening; not a systematic review or independent replication.

- [Primary source](https://pubmed.ncbi.nlm.nih.gov/22284189/): VTA CB1-dependent cue-evoked accumbal dopamine and reward seeking; augmentation of 2-AG facilitated these responses.
- [Primary source](https://pmc.ncbi.nlm.nih.gov/articles/PMC5728656/): Local accumbal cortical-terminal CB1 signaling inhibits cholinergic-interneuron-driven dopamine release.
- [Primary source](https://pubmed.ncbi.nlm.nih.gov/34230105/): Repeated low-dose MAGL inhibition facilitated reward seeking and dopamine encoding of reward cost.
- [Primary source](https://www.nature.com/articles/s41467-023-43131-3): Adult mouse VTA dopamine-neuron DGLalpha deletion impaired cue-driven effortful responding and transfer of dopamine signaling to reward predictors; low-effort and non-cued tasks were not affected.

## Quantitative source check
The 2023 Nature Communications paper reports a fixed-ratio-1 genotype effect F(1,13)=0.01, p=0.90, and cue-conditioned approach latency Welch t(9.23)=2.92, p=0.017 (WT n=5, conditional knockout n=10). These are different outcomes, not a direct statistical interaction; a nonsignificant FR1 test is not equivalence. The approximate partial eta-squared for the FR1 genotype main effect from the rounded F statistic is 0.000769. No original sample-level data were acquired. No pooling.

## Proposed discriminating analysis
Separate cue onset, action, reward delivery and learning session. Use animal-level grouped validation and trial-level hierarchical models; compare cue/reward-locked dopamine features with and without timing information, controlling movement, reward cost and trial history. Directly test genotype-by-event or genotype-by-learning interaction rather than comparing p-values. DAGLalpha deletion is not a selective manipulation of waveform duration. Require matched 2-AG measurements or temporally targeted perturbations before attributing effects to 2-AG timing specifically. Local accumbal CB1 inhibition of dopamine provides an important compartment-specific counterexample. No human clinical inference.

Status: unvalidated original timing hypothesis; narrower circuit mechanisms supported by animal studies. No raw-data reanalysis performed. Next inspect source-data availability for the 2023 study.
