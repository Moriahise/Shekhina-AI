# Architekturvertrag und Entscheidungen · Fassung 1

## Auftrag und Herkunft

Verbindliche Grundlage ist der unverändert übernommene [Masterplan 1.0](MASTERPLAN.md) vom 28. November 2026. Dieses Dokument konkretisiert den derzeitigen Vertrag. Die zehn Phasen und Zeitfenster sind in [ROADMAP.md](ROADMAP.md) übernommen. Die zugehörigen Architekturentscheidungen stehen in [DECISIONS.md](DECISIONS.md).


## Komponenten und Verantwortlichkeit

| Komponente | Vertrag | Stand |
|---|---|---|
| Display-Agent | Kurze Karten und Fundstelle, seitenweises Lesen, später Audio- und Sprachsteuerung. Behält nur Sitzungszustand. | Fünf lokale Testkarten und optionaler Sprach-, HTTPS- und Audiotest |
| Gateway | Versionierte Schnittstelle, validierte Parameter, Auswahl des Quellenmodus, Auskunft über Datenstand. Keine Zugangsdaten auf der Brille. | FastAPI lokal mit `/v1/health`, `/v1/sources`, `/v1/dafyomi/today` |
| Import | Liest festgelegte Git-Objekte mit Commit und Blob-Prüfsumme. Prüft Schema und Herkunft vor Austausch des abgeleiteten Datenstands. | Daf-Kalender, Editionskatalog und Beit-Din-Gadol-Manifest |
| Textspeicher | Originalbytes, Quelle, Ausgabe, Rechte und Zeitstand getrennt von Suchschlüssel und abgeleiteten Texten. | Für Volltexte geplant |
| Recherche | Referenzauflösung, lexikalische Suche, anschließend semantische Kandidaten und Rangfolge innerhalb der gewählten Quellen. | Geplant, Vergleich gegen festes Fragenkorpus |
| Lernfunktionen | Täglicher Daf, wöchentliche Parascha und Zohar, Ben Yehoyada je Amud, belegte Responsa und Chavruta-Fragen. | Daf-Metadaten verfügbar |
| Sprachschicht | Eingabe- und Ausgabesprache getrennt. Stop, Wiederholen, nächste Quelle und Anzeigen als Fallback. | Gerätespezifische Eignung offen |
| Evaluation | Kandidat gegen zuletzt geprüften Stand, feste Fälle, nachvollziehbarer Diff und Freigabe durch Menschen. | Für Kalender, Quellen und Displaylogik aktiv |

Der geplante Lesefluss beginnt mit einer Frage wie „Was sagt Ben Yehoyada zu diesem Daf?“. Der Agent übermittelt später nur die freigegebene Eingabe und den aktuellen Lernkontext. Das Gateway klärt Traktat, Daf und gegebenenfalls Amud, begrenzt die Suche auf die gewählten Bestände und bewahrt die jeweilige Ausgabe im Treffer. Liegt für den Amud kein Kommentar vor, meldet es die Lücke. Die Antwort enthält Quelle, Original und abgeleitete Erläuterung als getrennte Felder. Die Lernseite öffnet die vollständige Darstellung, die Brille zeigt eine kurze Karte.

## Datenverträge

**Heute implementiert.** Der Snapshot enthält je Kalendertag die upstream gelieferte Editions-ID, EN/HE-Bezeichnungen, die Referenzliste und den geprüften Publikationszustand. Die Prüfung verbindet Kalender und Editionskatalog über ID und Datum und verlangt Lernseite und Quellenblatt im selben Git-Baum. HTTP ergänzt ausschließlich Links unter der festen Leseradresse. Ein unbekanntes Datum liefert 404, eine ungültige Eingabe 422. Der Gesundheitsendpunkt zeigt die Zeitabdeckung. Der Quellenendpunkt weist Repository, Commit, Pfad und SHA-256 aus. Die OpenAPI-Datei ist aus dem laufenden Code ableitbar.

**Vertrag für die nächste Importstufe.** Jeder Volltexttreffer braucht Quell-ID, Editions-ID/Version, stabilen Segmentbezeichner, kanonische Referenz, Sprache (`he`, `arc`, `en`, gegebenenfalls `de`), Prüfsumme, Locator bis zum Segment und Rechteentscheidung. Unbestimmte Sprache oder Rechte werden als offen erfasst. Rohtext bleibt unverändert. HTML/Markdown als Daten behandeln, für Ausgabe als Text extrahieren, niemals aktiven Quelleninhalt ausführen. Niqqud, Ta'amim und Satzzeichen nur in einer abgeleiteten Suchspalte normalisieren. Eine hebräische Schriftprobe belegt für sich weder Hebräisch noch Aramäisch. Gemischte Talmudsegmente dürfen mehrsprachig markiert werden.

**Quellenwahl.** Eigene TXT-Dateien, veröffentlichte GitHub-Bestände, Sefaria und später ausdrücklich zugelassene Webquellen sind getrennte Suchbereiche. Die Auswahl begrenzt jeden Suchschritt einschließlich Übersetzung, Vektorsuche und Fallback. Eine deutsche Frage wird später in Varianten für HE/EN/ARC aufgelöst. Nutzer können enger auf Werk, Ausgabe, Traktat und Amud filtern. Ein leerer Bereich liefert eine begründete Leermeldung. EPUB, PDF und XML sind spätere Importadapter. Jastrow, Moriah und Azara benötigen eine eigene Quellen- und Rechteprüfung.

**Geplante Gateway-Oberfläche.** Über den implementierten Pilotbefehl von `/v1/ask` hinaus nennt der Masterplan `/v1/dictionary`, `/v1/search`, `/v1/speech`, `/v1/vision`, `/v1/chavruta`, `/v1/bookmarks`, `/v1/parasha/current`, `/v1/zohar/current`, `/v1/text/{ref}`, `/v1/ben-yehoyada/{ref}` und `/v1/calendar`. Diese Namen gelten als Designentwurf des eigenen Systems. Jeder neue Endpunkt benötigt Tests, Fehlersemantik und eine aktualisierte OpenAPI. Vision und Lesezeichen benötigen vor Realisierung einen konkreten Bedarf und eine Berechtigungsentscheidung.


## Geräteunabhängige Testoberfläche und Vertrauensgrenze

Die PWA lädt statische Dateien aus demselben lokalen Prozess. Ein Service Worker hält ausschließlich die Oberfläche zum Offline-Start vor. Frage, Token, Antworten und Audiodaten werden durch ihn nicht gespeichert. Der Gateway-Pilot akzeptiert genau „Beginne Daf Yomi“ und ein Quellenprofil mit genau `daf-yomi`. Fehlende, ungültige und abgelaufene Tokens führen zu 401. Eine fehlende Freigabe ergibt keine Antwort mit einem Lernlink. Der Testcode läuft nach 15 Minuten ab und erlischt bei Prozessende. Anfragen lösen weder Modellaufrufe noch Schreiboperationen aus.

Das Geräteprojekt hat in der Standardkonfiguration kein HTTPS-Ziel. Erst der Betreiber setzt die feste eigene HTTPS-Origin für einen Gerätetest. Der Code wird pro Sitzung vor Ort eingegeben. Es gibt kein Konto, keine Datenbank, keinen privaten Korpus und keinen Produktionszugang in diesem Piloten. Die öffentliche Audio-Prüfdatei ist getrennt vom Inhalt der Antwort und hat einen eigenen Rechtenachweis. Kamera und OCR sind spätere, separat zu prüfende Fähigkeiten.

## Implementierter Textvertrag · Fassung 0.2.0

`GET /v1/ben-yehoyada/{ref}` löst eine explizite Arakhin-Referenz in der verifizierten hebräischen Senlake-Ausgabe auf. Die Antwort enthält Status, Edition, Sprache, Lizenzquelle, Revision, Datei-Hash und Fundstelle der Überschrift. Jeder Absatz trägt eine stabile editionsbezogene Kennung, Zeile, Bytebereich (Start inklusiv, Ende exklusiv), Hash und Quelllink. `original_text` enthält exakt die Quelle einschließlich Markup. `display_text` ist daraus für eine passive Textanzeige abgeleitet. Die Brillenschnittstelle bleibt im bisherigen Gerätepaket auf den Tages-Daf-Testbefehl beschränkt.
