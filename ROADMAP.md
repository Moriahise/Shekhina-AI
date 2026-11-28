# Entwicklungsphasen und verbindliche Abnahme

Die Bezeichnungen und Wochenfenster folgen [Masterplan §15](MASTERPLAN.md). Jede Abnahme benötigt den getesteten Commit, Datenstand, Testprotokoll, Ergebnis und die offenen Abweichungen. Die Kalenderfenster sind Planwerte.

| Phase | Wochen | Liefergegenstand und verbindliche Prüfung |
|---|---|---|
| 1 Machbarkeit | 1 | Gleicher Gerätebuild und gleiche Sitzung. „Beginne Daf Yomi“ auf Deutsch sprechen, als Nutzer authentifizierten HTTPS-Aufruf nachweisen, richtige Antwort, Quelle und kurzen Displaytext zeigen sowie hebräische Probe abspielen. RTL, Niqqud, gemischte Referenz und Umbruch gesondert prüfen. Firmware, Region und Hi-Rokid-Version dokumentieren. Bei Ausfall Fallback testen und Gate offen lassen. |
| 2 Backend | 1–3 | Aus der PWA authentifiziert fragen. Persistenz, Sitzungsablauf, Widerruf und Datenisolierung mit zwei Nutzern prüfen. Fehlerfälle und Zeitüberschreitung reproduzierbar. Keine Geheimnisse in Client oder Logs. |
| 3 Textbibliothek | 2–4 | TXT-Parser, Referenzmodell und Hybridindex gegen kuratierte Originalabschnitte prüfen. Für jeden Hash und Daf/Amud 100 % Übereinstimmung. Leere Amudim und mehrdeutige Zuordnungen explizit kennzeichnen. Index aus Quellen neu aufbauen. |
| 4 Quelladapter | 3–5 | Sefaria, Beit-Din-Gadol, Ben Yehoyada, Daf Yomi, Shiurim und Zohar je an echten Referenzen prüfen. Jede Antwort mit Quelle, Ausgabe und Revision, null Treffer außerhalb des gewählten Profils. Fehler, fehlende Rechte und leere EN-Felder testen. |
| 5 Rokid-Agent | 4–6 | Vollständiger Lerndialog auf der Brille. Weiter, Zurück, Wiederholen, Stop und Sitzungswiederaufnahme nach Netzverlust ausführen. Bei Ausfall ist die geprüfte PWA erreichbar. |
| 6 Sprachengine | 5–8 | Versionierte Lesefassung und geprüfte Ausspracheproben für HE/ARC von einer fachkundigen Person beurteilen lassen. Sprachwechsel, Stop und Wiederholung bestehen. Prüfsummen der Originale bleiben identisch. |
| 7 Tägliches Lernen | 6–9 | Daf, Parascha und Zohar für kuratierte Normal-, Fest-, Israel-/Diaspora- und Datumswechselfälle richtig auflösen. Lernstand nach Neustart an derselben Stelle. Keine Wochenlesung erfinden. |
| 8 Erweiterungen | 9–12 | Chavruta und Wörterbuch mit nachvollziehbaren Belegen, privates Lesezeichen mit isoliertem Zugriff. OCR erst nach Nutzeraktion. Unsichere Zeichen markieren und vor Zitat bestätigen lassen. |
| 9 Control Center | 10–14 | Berechtigter Nutzer kann Quellenprofil und Sprache ohne Codeänderung setzen. Unberechtigte Zugriffe abweisen. Fortschritt, Kosten und Ausfälle auf tatsächliche Messwerte zurückführen. |
| 10 Autonomer Betrieb | 12–16 | Unvollständigen Import und schlechteren Suchkandidaten absichtlich einspeisen. Beide sperren, vorherige Version weiterhin nutzbar halten, Rücknahme und Wiederherstellung in sauberer Umgebung prüfen. Betriebsrechte und Kostenlimits bleiben wirksam. |

## Messung

- Startkorpus für die Suchabnahme sind 100–200 kuratierte, mehrsprachige Fragen mit erwarteten Quellen. Treffer unter den ersten fünf für mindestens 95 % der beantwortbaren Fälle. Negative Fälle separat auf Enthaltung, Umfangstreue und Zitattreue prüfen.
- Jeder angegebene Quellenbeleg muss auflösbar sein. Seine inhaltliche Stützung separat fachlich bewerten. Im definierten Korpus müssen Original-Prüfsummen und Daf-/Amud-Zuordnung zu 100 % stimmen.
- Für die Geräteabnahme je 30 einfache und komplexe Anfragen unter dokumentierten Netzbedingungen. Vorschlag für die Operationalisierung der Masterplanziele: p95 vom Ende des gesprochenen Befehls bis zum ersten hörbaren Ton unter 3 Sekunden; p95 bis zur vollständigen komplexen Antwort unter 15 Sekunden. Kalte Starts separat ausweisen.
- Verfügbarkeitsziel 99,5 % über 30 Tage ab freigegebenem Betrieb, gemessen über den späteren authentifizierten Leseweg. Unautorisierte Textänderungen und Quellenprofilverletzungen haben Grenzwert null. Keine dieser Produktionsmetriken wird aus den Pilottests hochgerechnet.

V1.0 Core, V2.0 Glasses, V3.0 Chavruta und V4.0 Autonomous folgen den Meilensteinen des Masterplans. Phase 1 wird erst nach dem tatsächlichen Gerätebefund abgenommen.
