# MOL-ECS-001 — Konsolidierter Forschungsabschluss / Consolidated research closeout

MOLITOR Research · Marcel Molitor · 16.12.2026 · KI-unterstützte Sekundärforschung / AI-assisted secondary research · Nicht begutachtet / Not peer reviewed · Veröffentlichungsfreigabe erteilt / Approved for website release.

## Deutsch

### Zusammenfassung und Abschlussentscheidung
Die rechnerische Forschungsphase wurde am 11.12.2026 dokumentiert und abgeschlossen. Die ergänzende gezielte Literatur- und Designprüfung stützt zellzustandsabhängige CB2-Wirkungen sowie zeitabhängige Rezeptorregulation. Sie belegt keine allgemeingültige funktionelle Wirkung, keine neue eigene biologische Entdeckung und keine gemeinsame kausale Interaktion. Status: **Sekundärforschung abgeschlossen; Hypothese teilweise gestützt; experimentelle Validierung offen.** Kein systematisches Review; kein Anspruch auf vollständige Literaturabdeckung.

### Hypothese und entscheidende Unterscheidung
H1: Behandlung × Zellzustand; H2: Behandlung × unabhängig variierte Expositionsdauer; H3: Behandlung × Zellzustand × Expositionsdauer (nichtadditive Modifikation). H1 und H2 können auch bei fehlender H3 gelten. Die ursprüngliche Hypothese wird nicht nachträglich als ausschließlich H3 umdefiniert. H1 ist in bestimmten Modellen plausibel gestützt, H2 mechanistisch gestützt, ein direktes funktionelles H2-Ergebnis in geeigneten Mikroglia-Modellen und H3 bleiben unzureichend validiert. Unterschiedliche Signifikanzentscheidungen zwischen Gruppen sind keine direkten Interaktionstests.

### Bestehende eigene rechnerische Befunde (aus dokumentiertem Abschluss vom 11.12.; nicht erneut gerechnet)
| Datensatz | Dokumentiertes Ergebnis | Grenze |
|---|---|---|
| GSE173337 | Relativer Immunproteasom-Kontrast Poly I:C −0,341; q=0,0425 (balancierte Variante); sechs Sensitivitätsvarianten | Genotyp/Stamm konfundiert; ein RNA-Zeitpunkt; keine Enzymaktivitätsmessung |
| eLife 96523 | 19 relevante Proben, 21 Kandidatengene, keine FDR-positiv; relativer Proteasom-Score −0,099, q=0,992 | Kein äquivalentes Replikationsdesign |
| GSE252964 | Relativer Score −0,127 | Pools; keine unabhängige biologische Inferenz |
| GSE250616 | Vier humane Quellen, JWH133 vs Vehikel, relativer Score +0,260, q=0,290 | Nicht signifikant; anderes Modell |

Die vorherigen vier Berechnungswiederholungen ergaben laut versionierter Dokumentation byte-identische Ergebnisdateien. Keine neue Wiederholung in diesem Arbeitsschritt, kein Pooling der heterogenen Kontraste. Cnr2-Gen-Level-Signale in Knockout-Daten sind ohne Exon-/Allelprüfung kein Beweis für funktionelles Rezeptorprotein oder Fehlbeschriftung.

### Unabhängige Literatur und Gegenbefunde
- GSE60903: drei Wildtyp-Proben pro Gruppe (unstimuliert, LPS/IFNγ 16 h, IL-4 48 h); Stimulus und Zeit konfundiert, keine CB2-Intervention im Expressionsdatensatz. Die zugehörige Publikation beschreibt auch Knockout-Experimente, aber diese sind nicht mit den neun Array-Proben gleichzusetzen.
- 2021, DOI 10.1186/s13195-021-00920-6: cAMP/ERK-Antworten auf JWH133 unterscheiden sich im berichteten Muster zwischen ruhenden und aktivierten Mikroglia; kein direkt berichteter Vergleich der Behandlungskontraste zwischen Zuständen. Antagonistenkontrolle ist nicht gleich genetische Spezifitätsprüfung.
- 2024, DOI 10.1186/s12974-024-03202-8: publizierte relative Cnr2-mRNA in CD11b-angereicherten Zellen nach LPS 15,6 % (3 h) und 271 % (24 h) gegenüber Kontrolle 100 %. Deskriptives Verhältnis 271/15,6 = 17,37; kein individueller Fold Change, kein Interaktionseffekt, keine Rezeptorinterventionsdauer. BV2-Zellkulturwerte aus DOI 10.1002/ptr.7458 nach 2/6/24 h ungefähr 11,1/12,5/13,2 %; unterschiedliche Modelle, kein direkter statistischer Vergleich.
- 2025, Oyagawa et al.: zeitabhängige CB2-Internalisierung und Oberflächenzufuhr im Expressionsmodell. PMID 41205725: unterschiedliche Agonisten-Signalkinetiken. Keine gemeinsame funktionelle Mikroglia-Interaktion.
- 2026, DOI 10.1002/glia.70200: etwa vierfaches PLA-Signal nach inflammatorischer Aktivierung; JWH133-assoziierte Änderungen der Rezeptorpartitionierung eingeschränkt. Exposition 1 h; keine zweite Dauer; drei unabhängige Experimente für PLA, keine Gleichsetzung von Zellen und biologischen Replikaten. Rohdaten auf Anfrage.
- 2020, Pan et al., DOI 10.3389/fcimb.2020.588195: in infizierten Ratten nach einmaliger JWH133-Gabe bei 18 h post infection (hpi) unterschiedliche Zytokinbefunde bei 24 und 42 hpi. Je Zeitpunkt 6 Tiere pro infizierter Behandlungsgruppe, 4 nichtinfizierte Kontrollen laut Abb. 5. Krankheitsverlauf und Zeit seit Gabe variieren gemeinsam; keine unabhängig zugewiesene Expositionsdauer, keine genetische Rezeptorspezifitätskontrolle. Kein nachgewiesener Nutzen bezüglich gemessener kortikaler Schädigung oder hippocampaler Apoptose. Rohdaten laut Autoren auf Anfrage.
- 2026, DOI 10.1186/s43556-026-00583-5: AAT-Immunreaktivität nach JWH133 im WT- und Cnr2-KO-Mikroglia-Modell; unterschiedliche berichtete Behandlungsmuster, keine automatisch nachgewiesene Interaktion. CRA048855: RNA-seq aus Nucleus accumbens nach 2 h, kein isoliertes Mikroglia-Transkriptom. Kein Abruf der biologischen Rohdaten in dieser Arbeit; bisheriges Auswertungsskript nur synthetisch getestet.
- Gegenbefunde: DOI 10.1038/s41598-023-37702-z und DOI 10.1038/srep10682 mahnen zur Unterscheidung von Genverlust, akuter Pharmakologie und rezeptorunabhängigen Effekten. Zurückgezogene Studie PMID 21951063 ausdrücklich ausgeschlossen.

### Neue rechnerische Designprüfung (16.12.)
Ein gesättigtes binäres Modell umfasst Interzept, A, S, T, A:S, A:T, S:T, A:S:T. A=Ligand, S=Zellzustand, T=unabhängig variierte Dauer. Rangprüfung der aus Publikationsmetadaten abgeleiteten Designzellen, keine biologischen Messwerte. Das ideale Vollfaktoriell erreicht Rang 8/8; GSE60903 (binärer Vergleich ohne Ligand) 2/8; Glia 2026 (Ligand × Zustand, feste 1 h) 4/8; Meningitis 2020 (nur infizierte Zytokingruppen, selbst wenn verstrichene Zeit als Ersatzvariable zugelassen wird) 4/8. Kein untersuchter Kandidat identifiziert A:S:T. Die Meningitis-Zeitvariable ist ausdrücklich keine valide unabhängig variierte Interventionsdauer. Die Rangprüfung ist eine Strukturprüfung, keine Effekt- oder Poweranalyse. Begleitskript und JSON-Ausgabe wurden lokal ausgeführt; Assertions bestanden.

### Wiedereröffnungskriterium und prospektives Design
Unabhängige biologische Einheiten, balancierte Ligand/Vehikel × ruhend/definiert aktiviert × kurz/lang, möglichst gleiche Zeit seit Stimulus bei zeitversetztem Beginn der Ligandenintervention. Rezeptorspezifität durch Genotyp/Rescue bzw. validierte orthogonale Kontrollen prüfen; Ligandenstabilität, Vitalität und Batch dokumentieren. Primären Endpunkt (z.B. TNF-Sekretion) und minimal relevanten Effekt vorab definieren. Bei D(s,t)=Y(Agonist,s,t)−Y(Vehikel,s,t) ist I=[D(aktiviert,lang)−D(aktiviert,kurz)]−[D(ruhend,lang)−D(ruhend,kurz)]. Ein spenderbezogener Kontrast verhindert Pseudoreplikation. Rezeptorspezifität des Kontrasts selbst über zusätzliche Genotypinteraktion kontrollieren. H1/H2 separat testen und Mehrfachtests planen. Die frühere Powerplanung (z.B. 34 unabhängige Spender für standardisierten spenderbezogenen Kontrast d=0,5 bei 80 % Power und zweiseitigem α=0,05) ist illustrativ, keine empirische Stichprobenempfehlung. Keine Daten nachfordern oder neue Kosten ohne Zustimmung. Wiedereröffnung nur bei passenden Daten oder konkreter experimenteller Kooperation.

### Schluss
Dieser konsolidierte Bericht wurde am 16.12.2026 ausdrücklich zur Veröffentlichung auf der Website freigegeben. Keine neue DOI, keine externe Begutachtung. Die vorhandenen Berichte und Rohdaten bleiben erhalten. Die drei Nachträge vom 16.12. bleiben als Audit-Historie erhalten; dieses Dokument konsolidiert den Forschungsstand.

## English

### Verdict
**Secondary research work package complete; hypothesis partly supported; experimental validation outstanding.** This targeted evidence review is not systematic or exhaustive. No novel original biological discovery is claimed. The 11 December computational assessment remains intact; its four reruns are reported from existing documentation, not independently rerun here.

### Hypothesis and evidence
H1 tests treatment by cellular state, H2 treatment by independently assigned exposure duration, and H3 the nonadditive three-way interaction. H1 and H2 may hold even when H3 is absent. Evidence supports context-dependent CB2 responses in specific models and time-dependent receptor regulation, but does not establish a general functional H2 effect in microglia or H3.

| Dataset | Prior reported result | Limitation |
|---|---|---|
| GSE173337 | Balanced relative immunoproteasome Poly I:C contrast −0.341, q=0.0425 | Strain/genotype confounding; single RNA time point |
| eLife 96523 | 19 relevant samples; zero of 21 genes FDR-positive; relative score −0.099, q=0.992 | Non-equivalent replication design |
| GSE252964 | Relative score −0.127 | Pooled samples, no independent biological inference |
| GSE250616 | Four human sources; relative score +0.260, q=0.290 | Non-significant, distinct model |

No pooling of incompatible contrasts. Transcript abundance is not receptor function or biochemical proteasome activity. Exon/allele checks remain important for knockout-associated Cnr2 signals.

### External evidence and design audit
GSE60903 contains nine wild-type arrays, three per untreated, LPS/IFNγ (16 h) and IL-4 (48 h) group; stimulus and time are confounded. The associated knockout experiments are not these nine expression samples. The 2021 NMDAR–CB2 study reports state-associated cAMP/ERK response patterns but does not establish a direct treatment-by-state contrast. The 2024 LPS study reports microglia-enriched Cnr2 expression of 15.6% and 271% of control at 3 and 24 hours; this is inflammation time, not intervention duration. Approximate BV2 means in a separate study were 11.1%, 12.5%, 13.2% at 2, 6, 24 hours; no statistical comparison across models. Receptor trafficking and ligand-specific kinetics (2025) motivate H2, but are not a joint functional microglial test. The 2026 Glia paper reports approximately fourfold higher proximity-ligation signal upon activation and constrained agonist-driven repartitioning after one-hour exposure; only one duration. Pan et al. (2020) report different inflammatory markers after a single dose in meningitis at 24/42 hours post infection; exposure time and disease progression are not separated, and no reduction in assessed cortical damage or hippocampal apoptosis was found. Feng et al. (2026) report genotype-associated patterns in AAT response; CRA048855 is a single two-hour bulk nucleus accumbens RNA dataset, not isolated microglia. No verified raw-data reanalysis; prior score script tested on synthetic data only. Receptor-independent effects and genetic/pharmacological discrepancies were retained as counterevidence; retracted PMID 21951063 excluded.

The new reproducible metadata-only rank audit evaluates an eight-parameter saturated binary design. Full factorial: rank 8; GSE60903 binary comparison without ligand: 2; 2026 Glia fixed exposure: 4; infected meningitis cytokine groups with elapsed-time proxy: 4. None of the candidate designs identifies the triple contrast. The meningitis proxy is not independently assigned exposure duration. These are structural checks, not fitted biological estimates. The script executed locally and all assertions passed.

### Reopening and validation
Use independently replicated ligand/vehicle × defined cellular state × short/long exposure, controlling time since inflammatory induction and verifying receptor specificity (genotype/rescue or orthogonal controls). Prespecify endpoint, biologically meaningful effect, multiplicity and power. Estimate donor-level D(s,t), and I=[D(active,long)−D(active,short)]−[D(rest,long)−D(rest,short)], with independent biological replication; assess the receptor-specific interaction itself. H1/H2 remain separately testable. Prior illustrative power calculation (34 donors for donor-contrast d=0.5, 80% power, two-sided alpha .05) is not an empirically justified sample-size recommendation. Reopen upon suitable data or a concrete experimental collaboration.

### Release note
This consolidated report was explicitly approved for website release on 16 December 2026. Previous reports and data remain preserved; no new DOI or external peer review is claimed.

## Quellen / Sources
- [Existing report / Bestehender Bericht](https://marcelmolitor.github.io/research-notes/mol-ecs-001-abschlussbericht.html)
- [Versioned assessment / Abschlussbewertung, 11.12.2026](https://github.com/MarcelMolitor/MarcelMolitor.github.io/blob/0557e24c1a43bbb84af7274df72c482144546775/research-notes/mol-ecs-001-computational-phase-assessment-2026-12-11.md)
- [GSE173337](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE173337)
- [GSE252964](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE252964)
- [GSE250616](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE250616)
- [GSE60903](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE60903)
- [DOI 10.7554/eLife.96523](https://doi.org/10.7554/eLife.96523)
- [DOI 10.1186/s13195-021-00920-6](https://doi.org/10.1186/s13195-021-00920-6)
- [DOI 10.1186/s12974-024-03202-8](https://doi.org/10.1186/s12974-024-03202-8)
- [DOI 10.1002/ptr.7458](https://doi.org/10.1002/ptr.7458)
- [DOI 10.1002/glia.70200](https://doi.org/10.1002/glia.70200)
- [DOI 10.3389/fcimb.2020.588195](https://doi.org/10.3389/fcimb.2020.588195)
- [DOI 10.1186/s43556-026-00583-5](https://doi.org/10.1186/s43556-026-00583-5)
- [DOI 10.1038/s41598-023-37702-z](https://doi.org/10.1038/s41598-023-37702-z)
- [DOI 10.1038/srep10682](https://doi.org/10.1038/srep10682)
- [CRA048855](https://ngdc.cncb.ac.cn/gsa/browse/CRA048855)
- [PMID 41205725](https://pubmed.ncbi.nlm.nih.gov/41205725/)
- [PMID 21951063 (retracted / zurückgezogen; excluded / ausgeschlossen)](https://pubmed.ncbi.nlm.nih.gov/21951063/)
- Previous local addenda dated 16 December 2026 and accompanying CRA048855 score script (synthetic tests only).

## Reproduzierbarkeit / Reproducibility
- [Design audit code](MOL-ECS-001-design-audit.py)
- [Design audit results](MOL-ECS-001-design-audit.json)
