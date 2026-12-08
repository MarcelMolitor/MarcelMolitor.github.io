# MOL-ECS-001 — Consolidated interim assessment / Zusammenfassende Zwischenbewertung

Date: 2026-12-08. Status: partially supported / teilweise gestützt. This is a synthesis of previously reported work, not a new experimental or computational replication.

## Evidence boundaries

The working hypothesis has two distinct components: CB2 intervention effects vary by cellular state, and CB2 intervention effects vary by exposure duration. These should be evaluated separately. Prior exploratory secondary analysis of [GSE173337](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE173337) reported genotype-by-stimulus differences in primary murine microglia at one transcriptional sampling time. The two processed matrices originate from the same biological experiment; concordance between them is a processing sensitivity check, not independent replication. Prior candidate selection includes GPR18, NPC2 and TNF. Lysosomal, redox and lipid pathway findings are exploratory. Verify sample assignments, allele structure, model assumptions and original files before treating the reported numeric results as independently audited.

A single sampling time cannot isolate exposure-duration effects. Receptor expression, pharmacological specificity and downstream signaling kinetics are distinct outcomes. Literature comparisons across doses, tissues or stimuli do not establish a causal treatment-by-time interaction. The previous AM1241 audit is a sensitivity analysis of reported p-values, not an interaction test.

## Validation gates

1. Reproduce the original processed-matrix analysis with verified sample metadata and documented software versions.
2. Test prespecified candidate genes in an independent compatible experiment; distinguish exact replication from transportability to other tissues and stimuli.
3. Evaluate matched treatment and control groups across time, with cell state, dose and receptor specificity controlled. Estimate the treatment-by-time interaction, not the difference between significance labels.
4. Seek processed expression data and sample metadata for the candidate independent study described in https://doi.org/10.1186/s43556-026-00583-5 ; reported archive accession CRA048855 requires verification and retrieval before analysis. No independent candidate validation is claimed.
5. Release a single coherent reproducibility package after verification; clearly label unavailable data and negative findings.

## Deutsche Zusammenfassung

Die bisherige Evidenz unterstützt eine Abhängigkeit der CB2-assoziierten Effekte vom immunologischen Kontext. Der isolierte Einfluss der Interventionsdauer bleibt offen. GPR18, NPC2 und TNF sind priorisierte Kandidaten, keine nachgewiesenen kausalen Vermittler. Die explorativen Signalwegbefunde und die Übereinstimmung zweier Verarbeitungsvarianten ersetzen keine unabhängige biologische Replikation. Die aktuelle Runde bündelt den berichteten Stand; sie enthält keine neue statistische Berechnung. Ein Abschluss der mit verfügbaren Daten durchführbaren Untersuchungen ist von einer vollständigen experimentellen Bestätigung zu unterscheiden.
