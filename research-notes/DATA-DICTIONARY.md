# MOLITOR Research — Data dictionary / Datenwörterbuch

Dataset schema 1.0 · 2026-11-30

The dataset is preliminary and AI-assisted. A citation identifies this resource, not scientific validation or peer review. No DOI has been assigned by this project. / Die Daten sind vorläufig und KI-unterstützt. Eine Zitation ist kein Gütesiegel. Für dieses Projekt wurde kein DOI vergeben.

| Field | Meaning / Bedeutung |
|---|---|
| schema_version | Format version, not evidence maturity / Formatversion |
| date | Dataset snapshot date / Stand |
| hypotheses[].id | Stable internal hypothesis identifier / interne Hypothesen-ID |
| en, de | English and German hypothesis text / Hypothesentext |
| endpoints | Candidate outcomes, not measured results / vorgeschlagene Messgrößen |
| status | Unvalidated hypothesis / unvalidiert |
| audit_ids | Linked literature notes, not proof / verknüpfte Literaturnotizen |
| literature[].pmid | Recorded PubMed identifier; independent verification pending / erfasste PMID |
| url | PubMed record link / Quellenlink |
| verification_status | Independent review status / unabhängiger Prüfstatus |
| audit_notes[].audit_id | Source note number / Nummer des Herkunftsberichts |
| recorded_fields | Original extracted text cells; column meanings depend on the source audit / ursprüngliche Tabellenfelder, je Bericht unterschiedlich |

## Reuse / Nachnutzung

JSON is the primary structured snapshot. CSV exports use UTF-8, quoted fields and semicolon-separated audit IDs. Cite a specific Git commit for reproducibility. Cite original papers for scientific claims. No license grant is implied by public access; check repository terms and third-party rights before redistribution.

## Limitations / Grenzen

Literature notes are not a systematic review. They may contain inaccurate references or interpretations. Full-text extraction, bias assessment, independent review and hypothesis testing remain pending. The 13 recorded PMIDs are unique identifiers, not 13 confirmed findings.

## Reproducibility / Reproduzierbarkeit

Run `python research-notes/validate_dataset.py` from the repository root; add `--online` for PubMed metadata lookup. Metadata lookup is not claim verification.
