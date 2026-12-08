# MOLITOR – Entwicklungsrichtlinien

## Prioritäten
- Bestehende wissenschaftliche Bücher und kostenlose Software verbessern; bestehende Funktionen und URLs erhalten.
- Wissenschaftliche Aussagen anhand tatsächlich geprüfter Originalquellen belegen. DOI/PMID verifizieren, Human-, Tier- und Zellstudien unterscheiden, Hypothesen und Entwürfe kennzeichnen. Keine Heilversprechen.
- Einheitliches helles Corporate Design, responsive Bedienung, Barrierefreiheit und performante Seiten. Organisches SEO ohne irreführende Angaben.
- Bestehende Ausnahmen für extern betreute Projekte (insbesondere Wissensatlas und Tonus Check) beachten.

## Kosten und Monetarisierung
- Keine neuen kostenpflichtigen Dienste, Werbung, Abonnements oder Ausgaben ohne ausdrückliche Freigabe.
- Kostenlose Software und bestehende kostenlose Bücher zugänglich halten. Keine neuen Kauf-, Abo-, Anzeigen- oder Zahlungsfunktionen ohne vorherige rechtliche und steuerliche Klärung und Zustimmung des Betreibers.
- Freiberufliche Autorentätigkeit als mögliche Einnahmequelle prüfen; keine automatische Annahme der Gewerbefreiheit. Freiwillige Unterstützung nicht als steuerfrei oder steuerlich absetzbare Spende darstellen.
- Rechtliche Fragen als offene Prüfaufgaben dokumentieren, keine verbindliche Rechtsberatung behaupten.

## Veröffentlichung und Qualität
- Social-Media-Beiträge zunächst als Entwurf zur Freigabe vorlegen. Keine fingierten Rezensionen, Besucherzahlen oder Forschungsergebnisse.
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
- Neue Forschungsarbeiten einem oder mehreren der sechs Felder in `research-fields/registry.json` zuordnen und die zweisprachigen Feldseiten aktualisieren. IDs und Quellpfade erhalten; historische Hypothesenregister nicht umnummerieren. Übergreifende Methoden und Publikationen gesondert kennzeichnen. Extern verwaltete Atlanten nicht verändern.
