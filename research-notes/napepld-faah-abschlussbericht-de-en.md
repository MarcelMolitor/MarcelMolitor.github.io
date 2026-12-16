# NAPEPLD–FAAH enzyme transcript co-detection / Gemeinsamer Nachweis von NAPEPLD–FAAH-Enzymtranskripten

MOLITOR Research · Marcel Molitor · 2026-12-16

Status: Veröffentlichungsfreigabe durch Marcel Molitor am 16.12.2026 für diesen Bericht auf der Website. Nicht begutachtet; Lizenz- und externe Rechteprüfung bleiben offen. Historische Auditabschnitte dokumentieren den Status zum Zeitpunkt der Prüfung; sie sind keine aktuelle Sperre für diese autorisierte Website-Veröffentlichung. Keine DOI, keine neue biologische Validierung.

Website release authorized by Marcel Molitor on 16 December 2026 for this report. Not peer-reviewed; license and external rights review remain outstanding. Historical audit sections record the status at the time of review, not a current embargo on this authorized website release. No DOI or new biological validation.

## Deutsch

### Fragestellung und Methoden
Zeigt das primäre Paar NAPEPLD–FAAH eine erhöhte gemeinsame Transkriptnachweisbarkeit relativ zur bedingten Unabhängigkeit und lässt sich der Befund in einem zweiten Datensatz deskriptiv bestätigen? GSE137444 ist eine mikrogliaangereicherte Matrix mit sieben Probenpräfixen und nicht verifizierter UMI-Provenienz. GSE204702 umfasst 18 ausgewählte, zuvor qualitätsgeprüfte, nicht gehashte Bibliotheken mit autorenseitig annotierten Mikroglia. Die Erwartung E ist die Summe von nA*nB/n innerhalb der Bibliotheks-/Präfix- und paarbereinigten Tiefenstrata. Die Zellselektion erfolgt anhand der ursprünglichen Gesamtcounts. Primär: Schwelle 1000, grobes Raster. Sensitivität: feines Raster, Schwelle 2000, Ausschluss von Strata unter 20 Zellen, Leave-one-library-out und Chemiegruppen. Das vor der Folgeauswertung dokumentierte Bestätigungskriterium verlangte positive Überschüsse in allen vier Gesamtauswertungen. DAGLB–MGLL ist sekundär. Es wurden keine Signifikanztests durchgeführt.

### Ergebnisse
| Paar | Schwelle | Raster | O/E GSE137444 | O/E GSE204702 | O/E-Zähler und Erwartung GSE204702 |
|---|---:|---|---:|---:|---:|
| NAPEPLD–FAAH | 1000 | grob | 1.4157 | 0.9289 | 14 / 15.0724 |
| NAPEPLD–FAAH | 1000 | fein | 1.3643 | 0.9451 | 14 / 14.8136 |
| NAPEPLD–FAAH | 2000 | grob | 1.3991 | 0.9766 | 13 / 13.3108 |
| NAPEPLD–FAAH | 2000 | fein | 1.3478 | 0.9956 | 13 / 13.0574 |
| DAGLB–MGLL | 1000 | grob | 1.0294 | 0.9870 | 468 / 474.1747 |
| DAGLB–MGLL | 1000 | fein | 1.0226 | 0.9798 | 468 / 477.6270 |
| DAGLB–MGLL | 2000 | grob | 1.0260 | 0.9830 | 428 / 435.4021 |
| DAGLB–MGLL | 2000 | fein | 1.0193 | 0.9761 | 428 / 438.4884 |

Primär: 218/153.9893 bei 25.689 Barcodes im Entdeckungsdatensatz, 14/15.0724 bei 24.673 Barcodes im Folgedatensatz. Die gemeinsame Detektionsrate beträgt 0,8486 % bzw. 0,0567 %. Im Folgedatensatz bleiben 16 von 18 Leave-one-library-out-Kontrasten negativ; die Spanne der Überschüsse reicht von −3,3495 bis +0,5429. v2: 2/4,3912; v3: 12/10,6812. Diese Richtungstrennung gilt auch in den drei weiteren Einstellungen; Chemie und Spender sind jedoch nicht unabhängig. Der Ausschluss kleiner Strata verändert das NAPEPLD–FAAH-Ergebnis im Folgedatensatz in keiner der vier Einstellungen.

### Ergänzende post-hoc Spezifitätsprüfung vom 16.12.2026
Die gespeicherten Ergebnis-JSONs wurden erneut ausgewertet. Für jede Kombination aus Schwelle und Raster wurden alle 66 Genpaare mit positiver Erwartung absteigend nach O/E sortiert. Zusätzlich wurde die Rangfolge auf Paare mit mindestens zehn erwarteten gemeinsamen Nachweisen beschränkt (55 Paare je Einstellung). NAPEPLD–FAAH liegt in allen vier Einstellungen auf Rang 4/66 bzw. 2/55. FAAH–ABHD6 erzielt im eingeschränkten Vergleich jeweils Rang 1 (O/E 2,1405; 2,0419; 2,1512; 2,0514). Diese nachträgliche Panelanalyse ist deskriptiv, keine expressionsangepasste Kontrolle, kein genomweiter Test und kein Beweis einer spezifischen NAPEPLD–FAAH-Regulation. Die Ränge und abhängigen Sensitivitätsauswertungen sind keine unabhängigen Wiederholungen.

### Biologische Einordnung und Gegenbefunde
Die Transkriptnachweisbarkeit ist nicht gleich Proteinmenge, Enzymaktivität oder Anandamid-Konzentration. NAPE-PLD-unabhängige Biosynthesewege wurden experimentell gezeigt (https://pmc.ncbi.nlm.nih.gov/articles/PMC1538545/). In einem EAE-Modell variieren ECS-Transkripte nach Zelltyp und Krankheitsstadium (https://pmc.ncbi.nlm.nih.gov/articles/PMC7563448/). In Endometriumkarzinomproben divergierten Transkript- und Proteinbeziehungen (https://pmc.ncbi.nlm.nih.gov/articles/PMC6930916/). Diese Arbeiten liefern biologischen Kontext, keine unabhängige Bestätigung der untersuchten humanen Mikroglia-Kodetektion.

### Abschlussentscheidung
Conclude für die vorab definierte deskriptive Zweidatensatz-Frage: Das Bestätigungskriterium wurde weder für das primäre noch für das sekundäre Paar erfüllt. Eine negative biologische Beziehung, Äquivalenz, kausale Regulation, ein neuer Mechanismus oder ein allgemeiner Anandamid-Biomarker ist damit nicht belegt. Die Rohdatenverarbeitung wurde am 16.12. nicht erneut ausgeführt; die ergänzende Prüfung basiert auf vorhandenen JSON-Ergebnissen. Die unabhängige biologische Replikation und vollständige Reproduzierbarkeitsprüfung bleiben offen. Kohortenüberschneidung, Count-Provenienz, Zelltypzusammensetzung, Chemie, Tiefe und geringe Ereigniszahl begrenzen die Aussagekraft. Die GEO-Metadaten waren in der anschließenden Quellenprüfung über indexierte Originaleinträge zugänglich; die vollständigen Primärtexte waren teilweise nicht direkt abrufbar. Wiederaufnahme nur bei unabhängigen, ausreichend informativen Datensätzen mit gesicherter Donor-/Count-Provenienz und vorab festgelegtem donorbezogenem Analyseplan; funktionelle Validierung erfordert Proteindaten, Enzymaktivität und/oder Lipidmessungen. Kein DOI, keine neue Veröffentlichung ohne Freigabe.

## English

### Question and methods
Does the primary NAPEPLD–FAAH pair show excess joint transcript detection relative to conditional independence, and is that signal descriptively corroborated in another dataset? GSE137444 is a microglia-enriched matrix with seven sample prefixes and unverified UMI provenance. GSE204702 comprises 18 selected, previously QC-verified non-hashed libraries restricted to author-annotated microglia. Expected joint detection E is summed as nA*nB/n across library/prefix and pair-excluded count-depth strata. Eligibility uses original total counts. The primary setting is threshold 1000, coarse grid; sensitivity settings use a fine grid, threshold 2000, exclusion of strata below 20 cells, leave-one-library-out analyses and chemistry groups. The protocol recorded before follow-up extraction requires positive excess in all four full-sample settings for descriptive corroboration. DAGLB–MGLL is secondary. No significance tests were performed.

### Results
The bilingual results table above preserves all eight comparisons. The primary discovery result was 218 observed versus 153.9893 expected among 25,689 barcodes; follow-up was 14 versus 15.0724 among 24,673 barcodes. Joint detection rates were 0.8486% and 0.0567%, respectively. Sixteen of 18 primary follow-up leave-one-library-out contrasts were negative (excess range −3.3495 to +0.5429). Chemistry v2 yielded 2/4.3912, v3 12/10.6812; the directional split persisted across the other settings, but chemistry and donor effects are confounded. Excluding small strata did not change NAPEPLD–FAAH follow-up estimates in any setting.

### Additional post-hoc specificity check, 2026-12-16
Stored result JSONs were reanalysed. For each depth/grid setting, all 66 gene pairs with positive expected joint detection were ranked by descending O/E. A sensitivity ranking retained pairs with expected count >=10 (55 pairs in each setting). NAPEPLD–FAAH ranked 4/66 and 2/55 in all four settings. FAAH–ABHD6 ranked first in each restricted comparison (O/E 2.1405, 2.0419, 2.1512 and 2.0514). This post-hoc panel comparison is descriptive, not an expression-matched control, genome-wide test or proof of specific NAPEPLD–FAAH regulation. Dependent settings do not constitute independent replications.

### Biological interpretation and counterevidence
Transcript detection is not protein abundance, enzyme activity or anandamide concentration. Experimental evidence supports NAPE-PLD-independent biosynthetic pathways (https://pmc.ncbi.nlm.nih.gov/articles/PMC1538545/). ECS transcription varies across cell types and disease stages in an EAE model (https://pmc.ncbi.nlm.nih.gov/articles/PMC7563448/). Transcript and protein relationships diverged in endometrial carcinoma tissue (https://pmc.ncbi.nlm.nih.gov/articles/PMC6930916/). These studies provide context rather than independent replication of the human microglia co-detection result.

### Closeout decision
Conclude the defined descriptive two-dataset question: neither the primary nor secondary pair met the corroboration criterion. This does not establish a negative biological association, equivalence, causality, a new mechanism or a general anandamide biomarker. Raw-data processing was not rerun on December 16; the additional check used existing result JSONs. Independent biological replication and full reproducibility verification remain open. Cohort overlap, count provenance, cell composition, chemistry, depth and sparse joint detection limit interpretation. Indexed original GEO metadata were available in the subsequent source audit; full primary texts were partly inaccessible directly. Reopen only when independent, sufficiently informative data with verified donor and count provenance support a prospectively specified donor-level analysis. Functional validation requires protein, enzyme activity and/or lipid measurements. No DOI or new publication without approval.

## Provenance / Quellen und Reproduzierbarkeit

- Original report: https://github.com/MarcelMolitor/MarcelMolitor.github.io/blob/main/ecs-hypothesen/ecs-enzyme-codetection-cross-dataset-report.md
- Discovery results: https://github.com/MarcelMolitor/MarcelMolitor.github.io/blob/main/ecs-hypothesen/gse137444-depth-codetection-results.json (blob 1f733f03e90e33212014ee92fe550398c74b6bb3; run 47455204421)
- Follow-up results: https://github.com/MarcelMolitor/MarcelMolitor.github.io/blob/main/ecs-hypothesen/gse204702-enzyme-codetection-results.json (blob 2237ee19a8f4263358e830bbdbccdd1c8f328c95; run 47455751425)
- Frozen protocol: https://github.com/MarcelMolitor/MarcelMolitor.github.io/blob/main/ecs-hypothesen/gse204702-enzyme-codetection-validation-plan.md (blob 7ed7e0c678b03b27a42d2eb4d8bcc9c9710e564e)
- Original datasets: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE137444 and https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE204702

Reproduction of the additional ranking (Python 3 standard library; use the above pinned discovery JSON saved locally). This is a result-level audit, not a raw-data pipeline:

```python
import json
from pathlib import Path
D = json.loads(Path('gse137444-depth-codetection-results.json').read_text(encoding='utf-8'))
for depth in (1000, 2000):
    for grid in ('coarse', 'fine'):
        rows = [r for r in D['results'] if r['depth'] == depth and r['grid'] == grid and r['adjusted']['expected'] > 0]
        for cutoff in (0, 10):
            eligible = sorted((r for r in rows if r['adjusted']['expected'] >= cutoff), key=lambda r: r['adjusted']['ratio'], reverse=True)
            rank, target = next((i, r) for i, r in enumerate(eligible, 1) if {r['gene_a'], r['gene_b']} == {'NAPEPLD', 'FAAH'})
            print(depth, grid, cutoff, rank, len(eligible), target['adjusted']['ratio'], eligible[0]['gene_a'], eligible[0]['gene_b'])
```


## Abschlussaudit V2 / Final audit V2 — 2026-12-16

### Deutsch
Die historischen GitHub-Actions-Läufe vom 05.12.2026 wurden anhand ihrer Job-Metadaten, Protokolle und Artefakt-Metadaten überprüft. Die aus den Protokollen geparsten JSON-Arrays wurden rekursiv auf Gleichheit mit den gegenwärtigen Ergebnisdateien geprüft: 264/264 Entdeckungszeilen und 8/8 Folgezeilen stimmen einschließlich sämtlicher verschachtelter Felder exakt überein. Die sechs Unit-Tests des Folgeworkflows sind laut Log bestanden; beide Jobs endeten erfolgreich. Dies ist ein Integritätsaudit vorhandener Ausgaben, kein neuer Rohdatenlauf und keine unabhängige Replikation.

Die Entdeckungsdatei GSE137444_human_patient.tsv.gz wurde im historischen Workflow gegen SHA-256 `1267549983737e83a7ad37c1ae5632b12380f88dd66e73984095e7a5b02548cd` geprüft. Der Folgeworkflow prüfte die H5-Dateien und Barcode-Reihenfolgen gegen die gespeicherten Verifikationsdaten sowie die festgelegten Annotationsdaten. Historische Umgebung: CPython 3.12.16; NumPy 2.2.6; im Folgeworkflow zusätzlich h5py 3.13.0 und SciPy 1.15.3. Beide Artefakte sind laut API am 16.12.2026 verfügbar; ihre ZIP-Prüfsummen wurden aus den Metadaten gelesen, nicht lokal neu berechnet.

Quellenabgleich: Mancuso et al. (2019), DOI 10.1038/s41593-019-0525-x, ist die Quelle von GSE137444; verwendet wurde die humane Patientenmatrix, nicht die experimentelle Xenotransplantationsmatrix. Tuddenham et al. (2024), DOI 10.1038/s41593-024-01764-7, ist die Quelle von GSE204702. Die Studie umfasst insgesamt 215.680 lebende humane Mikroglia von 74 Spendern; die hier verwendete Auswahl von 18 Bibliotheken ist nicht mit der gesamten Publikationskohorte gleichzusetzen. Die Studien unterscheiden sich in Erhebung und Gewebezusammensetzung. Spenderidentitäten und Überschneidungen wurden nicht individuell verifiziert. Die sieben Präfixe und 18 Bibliotheken sind nicht ohne weiteren Nachweis als unabhängige biologische Einheiten zu behandeln.

**Endentscheidung:** Conclude für die definierte deskriptive Untersuchung; negative Bestätigung erhalten. Technische Integrität der archivierten Ergebnisarrays belegt. Neuer Rohdatenlauf, externe Begutachtung, unabhängige biologische Replikation, formale Unsicherheitsquantifizierung und funktionelle Validierung bleiben offen. Die Veröffentlichung bedarf der Freigabe und Rechteprüfung; keine Änderung am öffentlichen Repository. Keine neuen kostenpflichtigen Läufe ausgelöst.

### English
Historical GitHub Actions runs dated 2026-12-05 were audited using job metadata, logs and artifact metadata. The JSON arrays parsed from the logs were recursively compared with the current stored result files: 264/264 discovery rows and 8/8 follow-up rows matched exactly, including all nested fields. Six unit tests passed in the follow-up log; both jobs succeeded. This is an integrity audit of existing outputs, not a fresh raw-data execution or independent replication.

The discovery input GSE137444_human_patient.tsv.gz was checked by the historical workflow against SHA-256 `1267549983737e83a7ad37c1ae5632b12380f88dd66e73984095e7a5b02548cd`. The follow-up workflow checked H5 files and barcode ordering against stored verification records and checked pinned annotation inputs. Historical environment: CPython 3.12.16, NumPy 2.2.6; follow-up additionally h5py 3.13.0 and SciPy 1.15.3. Both artifacts remained available according to API metadata on 2026-12-16; ZIP digests were read from metadata rather than recalculated locally.

Source audit: Mancuso et al. (2019), DOI 10.1038/s41593-019-0525-x, supplied GSE137444; the human patient matrix, not the experimental xenotransplantation matrix, was used. Tuddenham et al. (2024), DOI 10.1038/s41593-024-01764-7, supplied GSE204702. The full study comprised 215,680 living human microglia from 74 donors; the 18 selected libraries in this analysis are not the full publication cohort. Collection and tissue composition differ. Individual donor identities and overlap were not verified. Seven sample prefixes and 18 libraries must not be equated with independent biological units without further evidence.

**Final decision:** Conclude the defined descriptive investigation; retain non-corroboration. Archived result-array integrity verified. Fresh raw-data execution, external review, independent biological replication, formal uncertainty quantification and functional validation remain outstanding. Release and rights review remain required; no public repository change. No new potentially billable runs triggered.

### Audit references / Auditquellen
| Run | Commit | Artifact ID | ZIP SHA-256 |
|---|---|---|---|
| [47455204421](https://github.com/MarcelMolitor/MarcelMolitor.github.io/actions/runs/47455204421) | 5620edd24e3cc3cb8f9025c8864304b3373abdcf | 15904517472 | ba7b4083810196b12478ad0d3e2dfb7aa809777856e8b0c3a4ccfa11b74ee493 |
| [47455751425](https://github.com/MarcelMolitor/MarcelMolitor.github.io/actions/runs/47455751425) | 4da2349e72b9d565c6bb3863e08a60782657ae6e | 15904721688 | 5c384ec77e3156a11b7af52146f4b64039555d9714460571fea7c357eead43de |

- https://doi.org/10.1038/s41593-019-0525-x
- https://doi.org/10.1038/s41593-024-01764-7
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE137444
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE204702


## Abschlussaudit V3 / Final audit V3 — 2026-12-16

### Deutsch — Stichprobenabgleich und Wiederaufnahmebedingungen

**Entdeckungsdatensatz:** Der GEO-Originaleintrag GSE137444 beschreibt 22.846 primäre humane Mikroglia aus kortikalen chirurgischen Resektionen und sieben humane Proben (GSM4107622–GSM4107628). Die archivierte Matrixanalyse enthält bei Schwelle 1000 hingegen 25.689 Barcodes, also 2.843 mehr als die publizierte Zellzahl (12,44 % relativ zur publizierten Zahl). Es ist nicht geklärt, ob die Abweichung auf unterschiedliche Zelltyp-, Qualitäts- oder Verarbeitungsschritte zurückgeht. Die vorliegende Matrixpopulation darf daher nicht als identisch mit der publizierten qualitätsgeprüften Mikroglia-Population bezeichnet werden. Die deskriptive Schlussfolgerung gilt nur für die tatsächlich ausgewerteten Matrixbarcodes.

**Folgedatensatz:** Abgleich der Workflow-Quelle mit den Auswahlmanifesten bestätigt 10 ursprünglich ausgewählte, 6 zusätzliche und 2 Pilotbibliotheken (PM051 und PM057). Von den 10 ursprünglich ausgewählten Bibliotheken waren 9 v2 und 1 v3; die Erweiterung umfasst 1 v2 und 5 v3; die beiden Piloten waren v3. Insgesamt: 10 v2 und 8 v3. Der kombinierte Folgedatensatz ist somit keine vollständig neue, rein prospektiv ausgewählte Stichprobe, obwohl das Kodetektionsprotokoll vor der gemeinsamen Enzymextraktion festgelegt wurde. Auswahlphase und Chemie sind ungleich verteilt; die Richtung der Chemiegruppen lässt sich nicht unabhängig von Spendern, Auswahlphase und weiteren technischen Faktoren interpretieren. Die Bibliotheken wurden nach Metadaten-/Reader-Gates ausgewählt; eine separate Verifikation individueller Spenderidentitäten oder studienübergreifender Überschneidungen wurde nicht durchgeführt.

**Kandidat für eine spätere unabhängige Prüfung:** GSE135437 (Sankowski et al., DOI 10.1038/s41593-019-0532-y) enthält humane chirurgische Proben mit Kontrollen und Glioblastomen, mCEL-Seq2 und ein öffentlich gelistetes 24,6-MB-TSV-Archiv. Dies ist ein Kandidat, kein bereits analysierter oder als unabhängig bestätigter Replikationsdatensatz. Vor einer Auswertung sind humane Genannotation, nicht normalisierte Count-Einheiten, Autor-QC/Zelltyp-Labels, Spenderzuordnung über mehrere Proben/Platten, Kohortenüberschneidung, Kontrollgewebe und ausreichende gemeinsame Detektion zu prüfen. Für den alternativen Datensatz kein unkritisches Übertragen der 10x-Count-Schwellen; das neue Protokoll muss vor Zielgenauswertung feststehen. Eine donorbasierte Unsicherheitsanalyse und ggf. vorab festgelegte technische Sensitivitätsanalysen sind erforderlich. Bei fehlender Information keine Signifikanz- oder Äquivalenzbehauptung.

**Abschlussentscheidung:** CONCLUDE für die historische deskriptive Fragestellung; keine neue Rohdatenauswertung, keine biologische Bestätigung. Der neue Stichprobenabgleich macht die Grenzen des Abschlusses präziser. Ein nächstes Projekt ist nur bei bestandenen Daten- und Provenienzgates sinnvoll. Kein erneuter kostenpflichtiger Workflow; keine öffentliche Änderung ohne Freigabe. Rechteprüfung, Freigabe und unabhängige Begutachtung bleiben offen.

### English — sample audit and reopening conditions

**Discovery dataset:** The original GSE137444 GEO entry describes 22,846 primary human microglia from cortical surgical resections and seven human samples (GSM4107622–GSM4107628). The archived matrix analysis instead includes 25,689 barcodes at the primary count threshold, 2,843 more than the published cell count (12.44% relative to the published count). Whether cell-type, quality-control or processing differences explain the discrepancy remains unresolved. The analysed matrix population must not be equated with the published QC-filtered microglial population. The descriptive conclusion applies to the actual matrix barcodes analysed.

**Follow-up dataset:** Comparison of the workflow source and selection manifests confirms 10 originally selected libraries, 6 extension libraries and 2 pilot libraries (PM051 and PM057). The original selection included 9 v2 and 1 v3; the extension included 1 v2 and 5 v3; both pilots were v3. Total: 10 v2 and 8 v3. The combined follow-up set is not a wholly new prospectively selected sample, although the co-detection protocol was fixed before joint enzyme extraction. Selection stage and chemistry are unevenly distributed; chemistry-group direction cannot be interpreted independently of donors, selection stage and other technical factors. Metadata and reader gates were used, but individual donor identities and cross-study overlap were not independently verified.

**Candidate for future independent assessment:** GSE135437 (Sankowski et al., DOI 10.1038/s41593-019-0532-y) contains human surgical control and glioblastoma samples, mCEL-Seq2 and a publicly listed 24.6 MB TSV archive. This is a candidate, not an analysed or demonstrably independent replication dataset. Before analysis, verify human gene annotation, unnormalised count units, author QC and cell-type labels, donor mapping across samples/plates, cohort overlap, control tissue, and informative joint detection. Do not automatically transfer 10x count thresholds to this platform; specify the new protocol before inspecting the target-gene outcomes. Donor-level uncertainty and prespecified technical sensitivities are required; do not infer significance or equivalence from inadequate information.

**Decision:** CONCLUDE the historical descriptive question; no new raw-data execution or biological corroboration. The sample audit sharpens the limitations. A new investigation is justified only after data and provenance gates pass. No new potentially billable workflow, no public change before approval. Rights review, release approval and independent review remain outstanding.

### Additional sources / Ergänzende Quellen
- https://ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE137444 — study design, seven samples, published microglia count.
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE204702 — follow-up study design.
- https://github.com/MarcelMolitor/MarcelMolitor.github.io/blob/main/ecs-hypothesen/gse204702-prospective-selection.json — blob 3726eb59628711f7ea70df0c0198ae7501f44502.
- https://github.com/MarcelMolitor/MarcelMolitor.github.io/blob/main/ecs-hypothesen/gse204702-chemistry-followup-selection.json — blob 4791e82899d3163159277ac4ecd8ec74956abcbb.
- https://github.com/MarcelMolitor/MarcelMolitor.github.io/blob/main/ecs-hypothesen/gse204702-technical-metadata-results.json — blob 3684217e54238d842cc18dbb7b576513b060de22.
- https://github.com/MarcelMolitor/MarcelMolitor.github.io/blob/main/ecs-hypothesen/gse204702-reader-verification.json — blob 3864ffe40b3571d3e1cd8f03f77b6af48b019b83.
- https://github.com/MarcelMolitor/MarcelMolitor.github.io/actions/runs/47455751425 — executed workflow code, job 145468648720.
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE135437 — candidate dataset metadata.
- https://doi.org/10.1038/s41593-019-0532-y — candidate primary publication.

## Technical closeout / Technischer Abschluss — 2026-12-16

**DE:** Für GSE135437 wurde ein ausführbarer, standardbibliotheksbasierter Python-Auswertungskern für eine kuratierte Zell-Tabelle erstellt. Acht synthetische Unit-Tests bestanden; die standardmäßig nicht erfüllten Datenfreigabegates blockieren die Ausführung. Das Paket ist kein fertiger Rohdatenimport und prüft nicht selbst die Richtigkeit der vom Anwender bestätigten Provenienz. Die GEO-Probenbeschreibung GSM4008993 nennt trotz humaner Studienpopulation eine Maus-Referenz (ENCODE VM9); GSM4008998 beschreibt aus UMIs modellierte Transkriptzahlen. Eine möglicherweise fehlerhafte Metadatenbeschreibung muss anhand der tatsächlichen Genfeatures und Verarbeitung geklärt werden. Autorencode und Protokoll erfordern eine verifizierte Zell-, Spender-, Platten- und QC-Zuordnung; konkrete plattformspezifische Schwellen bleiben bis dahin offen. Keine dritte biologische Auswertung und keine spenderbasierte Inferenz durchgeführt. Das ursprüngliche deskriptive Projekt bleibt CONCLUDE; das Folgeprojekt bleibt PAUSE, bis die Daten- und Provenienzgates bestanden sind. Keine öffentlichen Änderungen, keine zusätzlichen Kosten. Veröffentlichung und Rechteprüfung bleiben ausstehend.

**EN:** An executable standard-library Python endpoint engine for a curated cell-level table was prepared for GSE135437. Eight synthetic unit tests passed; the default unmet data gates prevent execution. This is not a complete raw-data importer and cannot independently verify the provenance assertions entered by the operator. GEO sample GSM4008993 refers to mouse ENCODE VM9 despite the human study population; GSM4008998 describes model-derived transcript counts from UMIs. Potentially erroneous metadata require reconciliation with actual gene features and processing. Verified cell, donor, plate and author-QC mapping remains required; specific platform-appropriate thresholds remain unset until those gates pass. No third biological analysis or donor-level inference was conducted. The original descriptive project remains CONCLUDE; the follow-up remains PAUSE until data and provenance gates pass. No public changes or additional costs. Release and rights review remain outstanding.

Sources: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM4008993 ; https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM4008998 ; https://github.com/rsankowski/sankowski-et-al-microglia . Companion: NAPEPLD-FAAH-Analysepaket.zip.

## Final release check / Abschließende Freigabeprüfung — 2026-12-16

**DE:** Der Auswertungskern für die separate GSE135437-Folgefrage wurde erneut geprüft und gegen leere/komplett ausgeschlossene Stichproben, fehlerhafte TSV-Zeilen und doppelte Spaltenüberschriften abgesichert. 13 synthetische Tests bestanden einschließlich CLI-Integrität, Eingabe-Hash, Freigabegates und Überschreibschutz. Keine neuen biologischen Daten ausgewertet. Das ursprüngliche deskriptive Projekt bleibt CONCLUDE; Folgeprojekt PAUSE bis zur verifizierten Datenbeschaffung und Annotation. Der vorliegende Bericht ist ein nicht begutachteter, privater Freigabeentwurf; keine neue DOI, keine öffentlichen Änderungen, keine zusätzlichen Kosten.

**EN:** The endpoint engine for the separate GSE135437 follow-up was rechecked and hardened against empty/fully excluded samples, malformed TSV rows and duplicate headers. Thirteen synthetic tests passed, including CLI integrity, input hash, provenance gates and overwrite protection. No new biological data were analysed. The original descriptive project remains CONCLUDE; the follow-up remains PAUSE until verified data access and annotation. This report is an unreviewed private release draft; no new DOI, public changes or additional costs.