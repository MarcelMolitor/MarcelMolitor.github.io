# CRA048855 — preregistered transcriptomic analysis plan

**MOLITOR Research · 6 December 2026**  
**Status:** analysis specification only. No CRA048855 sample metadata or count matrix has yet been retrieved or analyzed.

## 1. Scope and inferential boundary

CRA048855 is an independent GSA study associated with Feng et al. (2026). The target is to test whether Cnr2 genotype is associated with a different acute transcriptional response to fibrillar α-synuclein in nucleus accumbens (NAc) bulk tissue. This is not a microglia-specific experiment and cannot establish cell-autonomous Cnr2 effects. It is not a direct replication of the TLR-stimulated microglia design in GSE173337.

The paper describes an acute NAc RNA-seq screen collected 2 h after fibrillar α-syn or PBS in Cnr2+/+ and constitutive Cnr2−/− littermates. It reports n=3 or 5 per group and 121 differentially expressed genes for the α-syn-treated KO-vs-WT contrast at |log2FC| ≥1 and FDR ≤0.05. Serpina1a/b/c/d are highlighted. These values are article-reported and must be checked against the public sample sheet before attempting reproduction.

## 2. Metadata gate — mandatory before modeling

Create a sample-level manifest with one row per biological animal/library and at least:
- biological_sample_id and animal_id (if available)
- sample_accession, experiment_accession, run_accession
- genotype (Cnr2+/+ or Cnr2−/−)
- treatment (PBS or fibrillar α-syn)
- tissue (verify NAc)
- sex, strain, litter, age, batch, library layout
- raw count file / matrix column identifier

Rules:
1. One biological animal is one experimental unit unless the paper explicitly establishes a different unit.
2. Multiple runs/lanes from one library are technical sequencing records; sum counts only when they are technical splits of the same library and this is verified from metadata.
3. Do not treat runs as biological replicates.
4. Verify whether all four genotype × treatment groups exist and whether genotype groups are littermate matched.
5. Resolve any discrepancy between article n and metadata before differential expression.
6. If animal IDs or group mapping cannot be verified, stop before inferential modeling.

## 3. Primary model

If raw integer gene counts and a complete balanced or otherwise estimable 2×2 design are available, use DESeq2 with:
`design = ~ batch + genotype + treatment + genotype:treatment`
Include batch only if it is documented, non-confounded, and estimable. If batch is absent, use `~ genotype + treatment + genotype:treatment`.

Set reference levels explicitly: WT (Cnr2+/+) and PBS. The primary interaction asks whether the α-syn response differs by genotype. Also report the prespecified within-treatment genotype contrast (KO vs WT among α-syn-treated samples) to compare with the article's reported 121-DEG contrast. Report all four group sizes and the design matrix rank before fitting.

Do not use a model with an interaction if the sample count/design is too sparse or rank-deficient. In that case, report descriptive results and state that the interaction is not estimable.

## 4. Prespecified gene families

### Primary mechanistic family
- Serpina1a, Serpina1b, Serpina1c, Serpina1d

### Inflammatory / inflammasome family
- Nlrp3, Pycard, Casp1, Il1b, Il18

### Lysosome / endolysosomal family
- Lamp1, Lamp2, Laptm5 (analyze as distinct genes where present)
- Ctsb, Ctsd, Ctsl
- Npc1, Npc2
- selected Atp6v subunits, selected lysosomal trafficking genes

### ECS family
- Cnr2, Cnr1, Faah, Naaa, Mgll, Dagla, Daglb
- Gpr55 and Gpr18 only as exploratory candidates, not assumed CB2 downstream markers

Verify current mouse gene symbols and Ensembl IDs against the annotation used for the count matrix. Do not silently map human symbols or outdated aliases.

## 5. Statistical reporting

- Use raw integer counts, not TPM/FPKM, as DESeq2 input.
- Apply independent filtering and Benjamini–Hochberg correction as implemented in DESeq2; report adjusted p-values, log2 fold changes, standard errors and confidence intervals.
- Report normalized counts and individual sample points for prespecified genes.
- Predefine the primary family and treat broad genome-wide results separately.
- Avoid post hoc gene-set selection based on observed significance.
- Check dispersion, PCA, library size, sample distances, Cook's distances and outliers.
- Do not remove samples solely because they weaken a desired direction; document objective QC criteria before exclusion.
- If only processed expression values are available, do not pretend they are raw counts or fit DESeq2 to them.

## 6. Cross-dataset interpretation

Compare CRA048855 with GSE173337 only at the level of direction and biological context for shared, verified genes. Do not pool the datasets or call the comparison a replication:
- CRA048855: acute α-syn challenge, NAc bulk tissue, littermate genotype comparison.
- GSE173337: cultured microglia with TLR-related stimuli and different WT/KO strain backgrounds.

A directionally concordant Serpina1 signal would motivate further testing, but would not establish microglial origin or a TLR-independent mechanism. A discordant result would also be informative because tissue, stimulus and time point differ.

## 7. Interpretation guardrails

- Increased Serpina1 transcripts in Cnr2−/− tissue do not prove direct transcriptional regulation by CB2R; altered inflammatory state or cell composition could explain the association.
- Bulk NAc RNA-seq cannot assign a transcript to microglia without cell-resolved evidence.
- Transcript abundance does not measure AAT protein activity, lysosomal pH, cathepsin activity or autophagic flux.
- AAT–CB2R binding/association assays do not by themselves establish receptor agonism or a physiological binding mode.
- Qualitative TEM images in Feng et al. are morphological observations, not lysosomal functional assays.

## 8. Go / no-go decision

**Go to DESeq2** only when raw integer counts, unambiguous sample mapping, four-group design, biological unit and adequate replication are verified.

**No-go** if sample/run duplication cannot be resolved, group labels are inferred rather than sourced, counts are not raw integers, or the design is confounded/rank-deficient.

## Sources

- Feng et al. (2026), DOI: https://doi.org/10.1186/s43556-026-00583-5
- GSA data accession CRA048855: https://ngdc.cncb.ac.cn/gsa/s/Ew20X8gd
- iSeq metadata documentation: https://github.com/BioOmics/iSeq
