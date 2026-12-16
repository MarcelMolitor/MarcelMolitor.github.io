# MOLITOR – Entwicklungsrichtlinien

## Verbindlicher MOLITOR Research Masterplan
- Einzige verbindliche Strategie und operative Arbeitsgrundlage: [Masterplan V9.2](research/strategic-masterplan-v9.2.md), einschließlich des integrierten V4.0-Arbeitshandbuchs. Historische Masterpläne sind keine parallelen aktuellen Arbeitsgrundlagen.
- Vor Forschungsarbeiten den aktuellen Masterplan, einschlägige Projektprotokolle und vorhandene Ergebnisse lesen. Aufgaben anhand aktueller Evidenz, dokumentierter Prioritäten und Freigabegrenzen auswählen; Doppelarbeit und konkurrierende Änderungen vermeiden.
- Leitprinzip: Discover. Validate. Publish. Reach. Wissenschaftliche Vernetzung bleibt strategischer Bestandteil. Forschung und überprüfbare Beiträge stehen vor Selbstdarstellung.
- Masterboard V6.2 ist eine Darstellung der vorhandenen Forschungsregister, keine zusätzliche Datenquelle. Ergebnisse, Quellen, Prüfdatum, Blocker und nächste Schritte anhand tatsächlicher Artefakte dokumentieren. Unbekannte Kennzahlen nicht erfinden.
- Bestehende strengere Publikations-, Datenschutz-, Lizenz-, Kosten- und Freigaberegeln sowie geschützte Projekte beachten. Diese Repository-Richtlinie ändert keine externen Agenten oder Zeitpläne.

## Prioritäten
- Bestehende wissenschaftliche Bücher und kostenlose Software verbessern; bestehende Funktionen und URLs erhalten.
- Wissenschaftliche Aussagen anhand tatsächlich geprüfter Originalquellen belegen. DOI/PMID verifizieren, Human-, Tier- und Zellstudien unterscheiden, Hypothesen und Entwürfe kennzeichnen. Keine Heilversprechen.
- Einheitliches helles Corporate Design, responsive Bedienung, Barrierefreiheit und performante Seiten. Organisches SEO ohne irreführende Angaben.
- Verbindliches helles Website-Corporate-Design gemäß [MOLITOR-DESIGN.md](MOLITOR-DESIGN.md) auf allen Seiten und Projekt-Websites durchsetzen. Einzige projektspezifische Ausnahme: ECS Wissensatlas; nicht verändern. Tonus Check ausdrücklich einbeziehen. Funktionsspezifische Leser-/Diagrammfarben bewahren.

## Kosten und Monetarisierung
- Keine neuen kostenpflichtigen Dienste, Werbung, Abonnements oder Ausgaben ohne ausdrückliche Freigabe.
- Kostenlose Software und bestehende kostenlose Bücher zugänglich halten. Keine neuen Kauf-, Abo-, Anzeigen- oder Zahlungsfunktionen ohne vorherige rechtliche und steuerliche Klärung und Zustimmung des Betreibers.
- Freiberufliche Autorentätigkeit als mögliche Einnahmequelle prüfen; keine automatische Annahme der Gewerbefreiheit. Freiwillige Unterstützung nicht als steuerfrei oder steuerlich absetzbare Spende darstellen.
- Rechtliche Fragen als offene Prüfaufgaben dokumentieren, keine verbindliche Rechtsberatung behaupten.

## Veröffentlichung und Qualität
- Dauerfreigabe des Betreibers vom 16.12.2026: Quellengeprüftes allgemeines ECS-Grundlagenwissen darf auf den bestehenden Social-Media-Kanälen ohne erneute Einzelfreigabe organisch geplant und veröffentlicht werden. Jede Aussage muss auf tatsächlich geprüften Originalquellen beruhen; Quellenlink, korrekter Evidenzkontext, Corporate Design, Rechte, Barrierefreiheit, Duplikatprüfung und bestehende kostenlose Kontingente/Postinggrenzen beachten. Keine klinischen Empfehlungen oder Heilversprechen.
- Neue eigene Forschungsergebnisse, unveröffentlichte Daten, Hypothesen als Ergebnisankündigungen und sonstige nicht von der Dauerfreigabe erfasste Inhalte weiterhin zunächst als Entwurf vorlegen; konkrete Version und Zielplattform ausdrücklich freigeben lassen. Bei Unsicherheit gilt die strengere Regel gemäß PUBLICATION-PROTOCOL.md. Keine fingierten Rezensionen, Besucherzahlen oder Forschungsergebnisse. Keine Änderungen an Agentenzahl oder Zeitplänen.
- Vor Änderungen aktuelle Dateien und jüngste Commits prüfen; keine parallelen Änderungen überschreiben. Nach Änderungen Syntax, Links und wenn möglich mobile Darstellung testen. Nicht geprüfte Funktionen ausdrücklich kennzeichnen.
- Änderungen mit nachvollziehbaren Commit-Nachrichten dokumentieren.

## Technische SEO und Auffindbarkeit
- Neue öffentliche, zur Indexierung vorgesehene Inhaltsseiten mit eindeutigem Titel, individueller Beschreibung, passender HTML-Sprache und selbstreferenzierendem Canonical versehen. Keine künstlichen oder nahezu identischen Seiten nur für Suchbegriffe erzeugen.
- Nur verlinkte, veröffentlichte und zur Indexierung vorgesehene Seiten in sitemap.xml aufnehmen. Bestehende noindex-Kennzeichnungen, Kontoseiten, Verifikationsdateien und vorläufige Forschungsentwürfe nicht ohne ausdrückliche Freigabe umwidmen.
- Deutsche und englische Sprachfassungen gegenseitig verlinken; hreflang-Angaben in HTML und Sitemap müssen übereinstimmen. Keine Sprachversion behaupten, die nur als unübersetzter Inhalt vorliegt.
- Strukturierte Daten und Vorschaumetadaten aus dem tatsächlichen Seiteninhalt ableiten. Keine erfundenen Bewertungen, ISBNs, Begutachtungen, Besucherzahlen oder Veröffentlichungsangaben.
- IndexNow nur für tatsächlich geänderte öffentliche Seiten beziehungsweise ausdrücklich zugeordnete Inhaltsdateien verwenden. Übermittlung, Indexierung, Suchplatzierung und Besucherzahlen getrennt ausweisen.
- Nach relevanten Änderungen die GitHub-Workflows sitemap-seo-audit.yml und indexnow.yml prüfen. Lokale Tests, Live-Befunde und separat gehostete Projekte transparent unterscheiden; Fehler nicht ausblenden, um eine bessere Quote vorzutäuschen.

## Wissenschaftliche Veröffentlichung
- Für alle ECS-Forschungsergebnisse gilt [PUBLICATION-PROTOCOL.md](research-notes/PUBLICATION-PROTOCOL.md). Veröffentlichungsreife Ergebnisse auf der Website verlinken; DOI- und ORCID-Status nur nach externer Verifikation bestätigen.

## Forschungsfelder
- Neue Forschungsarbeiten einem oder mehreren der sechs Felder in `research-fields/registry.json` zuordnen und die zweisprachigen Feldseiten aktualisieren. IDs und Quellpfade erhalten; historische Hypothesenregister nicht umnummerieren. Übergreifende Methoden und Publikationen gesondert kennzeichnen. ECS Wissensatlas nicht verändern; andere Projekt-Websites nur hinsichtlich freigegebener Design-/Funktionspflege bearbeiten, wissenschaftliche Daten und Freigabegrenzen erhalten.


### Standing website release authorization — 2026-12-16 (MOLITOR-WEB-2026-12-16)

Marcel Molitor expressly grants standing conditional authorization for future ECS research projects, research data, validation protocols and final reports on his own website after successful scientific quality and rights review. This website-and-catalogue-only policy supersedes older per-version manual website approval requirements in this document and agent instructions for eligible future versions; preserve all historical records. It does not lift specific project holds, prospective scientific gates, privacy, licensing or rights requirements, or authorize retroactive bulk release of previously blocked material. External journal submissions, Zenodo deposits, new ORCID entries, new research-result social announcements and outreach remain subject to their existing separate approval requirements. The separate standing permission for source-checked general ECS educational social posts remains active. No new costs, agents, workflows or schedules.

Before any public GitHub write, review the exact private version and complete release manifest. Require documented, completed, evidence-linked checks for: source provenance and biological units; reproducibility and actual tests; counterevidence, uncertainty and claim calibration; applicable scientific gates and limitations; copyright, licensing and redistribution rights; privacy and AI-assistance disclosure; and DE/EN parity, accessibility and internal links. The data analysis and research-development roles provide their respective checks; the strategic daily agent or authorized manual session verifies them and owns the noncompeting website write. AI review is not external peer review. A computationally closed exploratory phase may be released explicitly as exploratory with unresolved biological validation, only if all prerequisites for its stated scope pass; never imply independent replication or causality. Missing, failed or conflicting evidence, rights, review, specific holds, revocation or human-only scientific gates mean STOP and private storage. No automatic release solely because a task or CI completed.

For each new eligible version, record an actual private review checkpoint and a version-specific release receipt with status approved, approved_by Marcel Molitor, approved_on 2026-12-16, scope website_and_catalogue, approval_mode standing_policy, policy_id MOLITOR-WEB-2026-12-16, exact website_version, factual approval_reference describing the standing permission (not a fabricated individual approval), reviewed_on, reviewer_roles, review_reference (non-sensitive checkpoint identifier), quality_checks containing passed status and evidence reference for each required check, and exact Git blob pins for every report/protocol and additional release file. Preserve manual receipts and legacy exceptions. Pin and review the complete release manifest before exposure; never publish private data in a receipt. The technical validator checks record structure and file integrity, not the truth of scientific review or rights. No public write until the applicable checks and local release validation pass. Run the existing generator/validator and verify the actual Pages deployment, DE/EN links and catalogue/citations; document blockers separately. If the technical gate does not support a valid standing receipt or tests fail, retain the package privately; never bypass the gate.

Social operations: maintain the existing six channels, English-first educational content, verified primary sources, corporate design and rights, free-tier queue/cadence limits, cross-channel deduplication, and actual post ID/status readback. Do not equate scheduled with published. Prioritize a verified eligible educational post or channel measurement when a previous queue/access failure is resolved. No result announcement without its existing separate permission; website release alone is not that permission. No paid promotion or new schedules. Report actual delivery and blockers; no invented reach.
