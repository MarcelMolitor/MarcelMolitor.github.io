# MOL-ECS-001 — GSE250616 interferon-alpha signature: source-level sensitivity analysis

2026-12-11 | AI-assisted exploratory secondary analysis; not independently biologically replicated or peer-reviewed.

## Sources and scope
Human deposited featureCounts archive [GSE250616](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE250616), same four within-source HIV treatment pairs as [paired candidate analysis](mol-ecs-001-gse250616-human-counts-2026-12-11.md). No new biological samples. Independent predefined gene-set membership from [MSigDB HALLMARK_INTERFERON_ALPHA_RESPONSE](https://gsea-msigdb.org/gsea/msigdb/Human/geneset/HALLMARK_INTERFERON_ALPHA_RESPONSE.html), retrieved through the [NIEHS gene set file](https://cebs-ext.niehs.nih.gov/cahs/file/download/datatype/Hallmark_Gene_Sets/Hallmark_Interferon_Alpha_Response_Geneset.txt). HGNC approved symbols and previous symbols uniquely mapped to Ensembl using [HGNC complete set](https://storage.googleapis.com/public-download-files/hgnc/tsv/tsv/hgnc_complete_set.txt). Retrieved 2026-12-11; SHA-256 fingerprints in output. Third-party input files not redistributed.

## Method
97 unique input symbols; 96 mapped and present; 86 passed a symmetric count threshold (>=10 in at least two libraries per cell type). PRIC285 was not an approved/previous symbol; an additional alias sensitivity maps it uniquely to HELZ2 (87 eligible). This is not classical GSEA: mean within-source change in log2(median-ratio-normalized counts+0.5) across eligible genes, then mean iMg minus mean MDM, with source-level equal-variance t test (df=2). The genes are correlated, not biological replicates. Secondary median aggregation, CPM normalization, and exclusion of the two previously noticed genes ISG15 and USP18. Four one-source-per-type comparisons expose donor dependence; they are not independent tests.

| Specification | Contrast | 95% model-dependent CI | p |
|---|---:|---:|---:|
| Mean, median ratio | -0.142 | -0.817 to 0.534 | 0.462 |
| Median aggregation | -0.049 | -0.778 to 0.679 | 0.798 |
| Mean, CPM | -0.184 | -0.652 to 0.283 | 0.232 |
| Without ISG15/USP18 | -0.131 | -0.765 to 0.504 | 0.469 |
| Allow unique alias | -0.148 | -0.836 to 0.540 | 0.452 |

Primary scores: ND410 +0.168, ND607 -0.095, WT10 -0.191, WT14 -0.020. Primary one-source-per-type contrasts: -0.359, -0.188, -0.096, +0.076. 52/86 candidate-set gene interactions negative and 34 positive (descriptive only; no binomial test). Direction of aggregate contrast is consistent across listed specifications, but not all source-pair contrasts. Wide intervals include zero. The analysis does not support a statistically established cell-type interaction and does not measure CB2 signaling or an IFN protein response. No duration contrast is identifiable in GSE250616.

## Reproduction
[Code](mol-ecs-001-gse250616-ifna.py), [primary and alias results](mol-ecs-001-gse250616-ifna-results.json). Download the three source files above (original archive URL in previous report). Run `python research-notes/mol-ecs-001-gse250616-ifna.py GSE250616_RAW.tar Hallmark_Interferon_Alpha_Response_Geneset.txt hgnc_complete_set.txt`; repeat with `--allow-alias`. Compare SHA-256 and versions before numerical comparison. No new DOI or experimental validation.

## Deutsch
Die 86 auswertbaren Gene der extern definierten IFN-alpha-Signatur ergeben einen mittleren Zelltyp-mal-Behandlung-Kontrast von -0,142 log2-Einheiten (p=0,462, 95%-Intervall -0,817 bis +0,534). Die Richtung bleibt bei alternativer Normalisierung und ohne ISG15/USP18 negativ; einer von vier Einzelquellenvergleichen ist positiv. Keine signifikante Interaktion, keine unabhängige Replikation. Die Zeitdimension bleibt offen. Dieses Arbeitspaket ist abgeschlossen; MOL-ECS-001 bleibt teilweise gestützt und unbestätigt.
