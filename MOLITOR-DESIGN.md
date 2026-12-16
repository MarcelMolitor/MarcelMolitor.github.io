# MOLITOR Research — verbindliches Website-Corporate-Design

Stand: 16.12.2026. Gilt für die gesamte Website einschließlich deutsch- und englischsprachiger Seiten, Archive und eingebundener Projekt-Websites. **Einzige projektspezifische Ausnahme: ECS Wissensatlas (`/ecs-wissensatlas/`, Repository `ecs-wissensatlas`); nicht ändern.** Tonus Check ist ausdrücklich eingeschlossen.

## Gemeinsame Grundlage
- Zentrale Dateien: `/assets/molitor-corporate-design-v2.css` (nach lokalen Layout-Styles einbinden) und `/assets/molitor-global-header-v3.js` (defer; gemeinsamer Header, Footer und redaktionelles Layout). Keine konkurrierenden Corporate-Design-Dateien neu anlegen.
- Helle Forschungsoberfläche: Navy #142c46, Primärblau #0755a4, Forschungsakzent #176e68, Hintergrund #f5f8fc, Weiß #ffffff, Rahmen #ccd9e8, Text sekundär #455b73.
- Offizielles Logo und blaues Favicon: `/molitor-logo.svg`. Weißer Markenheader mit blauer oberer Linie; gemeinsame Navigation, Seitenbreite bis 1280 px, 16 px Kartenradius, 9–10 px Buttonradius, Systemschrift. Navigation responsiv, Archiv einzeilig, sichtbarer Tastaturfokus und 44 px Touchziele.
- Funktionale Anwendungen und EPUB-Lesemodi behalten bewusst gewählte Lese-/Darstellungsthemen; Markenrahmen, Standardansicht und Navigation anpassen. Wissenschaftliche Farbsemantik, Canvas, Diagramme, Tabellen, Bedienelemente, Forschungsdaten und URLs nicht durch pauschale CSS-Regeln beschädigen.
- Bestehendes ORBIT-Design bleibt als historisches Produkt-/Native-App-Design dokumentiert, nicht als alternative Website-Identität. Native Binärdateien sind durch Website-CSS nicht aktualisiert.
- DE/EN synchron halten; keine Übersetzung vortäuschen, keine Navigation auf fehlende Seiten. Keine neuen Kosten oder Änderungen an Veröffentlichungsvorgaben.

## Qualitätssicherung
Die bestehende Website-Qualitätsprüfung (`scripts/audit_research_website.py`) prüft die Einbindung beider zentraler Dateien auf allen sichtbaren HTML-Seiten und meldet fehlende Verknüpfungen als Fehler. Reine Weiterleitungen und Verifikationsdateien haben keine Oberfläche. Statische Prüfung von Logo, Navigation und Links; echte Browserprüfung bei 360, 768 und 1440 px, Tastatur, Kontrast, horizontale Überläufe und Anwendungsfunktionen. Deployment und Browserprüfung getrennt dokumentieren. Ungeprüfte Ansichten nicht als bestanden markieren. Keine Indexierungs- oder Forschungsfreigaberegeln ändern.
