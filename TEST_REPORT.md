# Testbericht · Phase 1 · 28. November 2026

| Ebene | Ausgeführte Prüfung | Ergebnis |
|---|---|---|
| Python | Frische virtuelle Umgebung. HTTP-Verhalten, befristete Authentifizierung, striktes Quellenprofil, Originalreferenzen, Publikationsbedingung, manipulierte IDs und Kalendervergleich. | 14 Tests bestanden |
| JavaScript | Kartenwechsel, Sonderzeichen, nicht belegte Taste, inaktive Standardkonfiguration, verworfene verspätete Antwort und gemockter Ablauf von deutschem Transkript bis Audio-URL. | 5 Tests bestanden |
| Herstellertool | `aix check`, `aix pack`, `aix list` mit CLI 0.13.0. | 0 Diagnosen. Paket erstellt, 11 enthaltene Einträge einschließlich Manifest und VERSION. Kein besonderes Page-JSON-Schema deklariert. |
| Offizieller Ink-Websimulator | Mit dem generierten AIX und Ink 0.20.1 in Chromium gestartet. „Preview ready“, Karten mit Enter durchlaufen. | Die gemischte Zeile zeigte anfangs die Amudkennung „2a“ getrennt. Hebräischen Titel und lateinische Referenz in zwei Textfelder gesetzt. Danach „2a“ zusammen sichtbar. [Simulatorbild](docs/evidence/mixed-reference.png) |
| PWA im Browser | Deutscher Befehl am festgelegten Referenztag über den lokalen HTTP-Prozess, mit gültigem und ungültigem Testcode. | „Der Tages-Daf ist Arakhin 11.“, hebräische Referenz und korrekter Leserlink. Ungültiger Code abgewiesen. |
| Metadaten und Vertrag | Snapshot gegen gepinnte Git-Blobs neu aufgebaut und byteweise verglichen. OpenAPI gegen aktuelle Anwendung geprüft. | Identisch. 90 Kalendertage mit nachgewiesenen Dateien für Lernseite und Quellenblatt im Repository. |
| Audioprobe | Wikimedia-Originalhash geprüft, Ogg Vorbis dekodierbar, Dauer 1,300 s. Datei im AIX und über den lokalen Audiopfad verfügbar. | SHA-256 `2419fd135867bb5a7d2aff61f724ed8b6910bddafc00475699aa70064c293038`. |
| Öffentliche Webseiten | GET auf Beit-Din-Gadol, Lernseite Arakhin 11 und Quellenblatt. | Jeweils HTTP 200 am Prüfdatum. |
| Physische Brille | Konto, Firmware, Start, Bedienung, deutsche Spracherkennung, HTTPS, hörbare Ausgabe, RTL und Umbruch. | Ausstehend. Webvorschau, synthetische Transkripte und ein HTTP-Test auf Loopback sind getrennte Nachweise. |

Der aktuelle GitHub-Prüfstatus gehört zum jeweiligen Commit und steht unter [Actions](https://github.com/Moriahise/Shekhina-AI/actions). Die Prüfungen benötigen keine Zugangsdaten zu den Quellprojekten.

## 29.11.2026 · Arakhin-Leser

- 20 Python- und 5 JavaScript-Tests lokal bestanden. Die neuen Fälle prüfen die exakten Bytebereiche und Hashes aller 54 Abschnitte, vollständige Originalzeilen, CRLF, Dateiende, fehlerhafte Überschriften, leere Amudim und die Aliasauflösung in lateinischer und hebräischer Schrift.
- 15 tatsächlich belegte Amudim einzeln über die Sefaria-v3-Schnittstelle mit expliziter hebräischer Editionsauswahl abgeglichen. Alle 54 Zeichenfolgen einschließlich HTML-Markierung und Niqqud stimmen exakt überein. Für jede dieser Antworten lautete die Lizenzangabe der Edition „Public Domain“. Der Wiederholungstest steht im Runbook.
- PWA im Browser über den lokalen Server mit 6a, 2b, 33a und einer Referenz ohne Amud geprüft. Treffer, leere Seite, fehlender Bereich und unvollständige Eingabe erzeugen jeweils den vorgesehenen Zustand. Beim Wechsel auf einen Fehler verschwinden alte Quelle und alter Text.
- Der authentifizierte Daf-Pilot wurde außerdem über eine lokale TLS-Verbindung mit geprüfter Testzertifikatskette ausgeführt. Ohne Code HTTP 401, mit Code korrekte Referenz und über HTTPS geladene Audiodatei mit identischem SHA-256. Die Prüfung betrifft den lokalen Transport.

## 29.11.2026 · Audioprobe über Temple Controls (Testfassung)

Im AIUI Studio Global 1.3.0 bestätigte der Nutzer den Kartenwechsel per Click und das Öffnen des Gerätetests per Swipe backward. Im Gerätetest blieb nach einem weiteren Wisch und einem Click das Testcode-Feld markiert. Die Ursache ist offen. Die Testfassung bietet die lokale Aufnahme direkt nach der HE/EN-Karte an. Der zusätzliche Test simuliert den Click, die Statusmeldungen und einen verspäteten Player-Callback. Sechs JavaScript-Tests bestanden, der AIX-Check meldete null Diagnosen und das Paket enthält die Aufnahme. Bei diesem ersten Simulatorversuch war die hörbare Wiedergabe noch offen.

In der Studio-Vorschau erreichte der Nutzer die Audiokarte per Click. Sie meldete „Audio nicht verfügbar“. Ein Double-click führte zu „Exit detected“. Im lokalen Vergleich mit Rokid Ink Web 0.20.1 verweigerte das Ziel `_current` das Setzen von `AudioPlayer.autoplay`. Mit demselben Agenten im Ziel `_blank` meldete der Player „Wiedergabe beendet“. Der Nutzer bestätigte am 29.11.2026, dass er אוֹהֵב in der lokalen Vollbildvorschau auf seinem PC hörte.

**Physische Rokid Glasses mit Display, 29.11.2026:** AIUI Studio zeigte „Debug version ready“. Nach dem Sprachaufruf von Shekhina-Audiotest bestätigte der Nutzer die deutsche Startkarte auf der Brille und anschließend die hörbare Ausgabe der lokalen hebräischen Audioprobe. Auf der Karte עברית bestätigte der Nutzer, dass שָׁלוֹם rechts und עוֹלָם links stehen und die Niqqud auf dem Brillendisplay gut lesbar sind. Auf der aramäischen Karte ארמית bestätigte der Nutzer die Wortfolge תָּא rechts und שְׁמַע links sowie die gute Lesbarkeit der Vokalpunkte. Auf der Karte HE / EN bestätigte der Nutzer die vollständig lesbare Referenz „ברכות 2a · Berakhot“ mit zusammenhängender Amudkennung „2a“. Damit sind die Sichtprüfungen der Testkarten abgeschlossen. Der gesprochene Befehl „Beginne Daf Yomi“ mit Antwort des Gateways ist auf der Brille noch offen.

## 29.11.2026 · Bügelmenü und Freigabe am PC

Der Nutzer konnte das fokussierte Testcode-Feld und die drei Schaltflächen im bisherigen Gerätetest auf der Brille nicht bedienen. Der Kandidat auf Basis von bd9a7f7 ersetzt das Formular durch eine mit beiden Wischrichtungen und Einzeltipp bedienbare Auswahl. Eine neue Kopplung benötigt die sechs angezeigten Ziffern und die Freigabe mit dem Terminal-Testcode am PC.

21 Python- und 7 JavaScript-Tests bestanden. Der AIX-Check meldete null Diagnosen. In der Ink-Weblaufzeit 0.20.1 in Chromium zeigten die gerenderten Bilder alle vier Aktionen, die Rückwärtsnavigation und die Meldung „Gestoppt.“ nach Enter. Ein zweiter Durchlauf verband dieselbe Laufzeit und das PC-Formular über abgefangene Browseranfragen mit dem lokalen FastAPI-Testserver. Der sechsstellige Code erschien auf der Brillenansicht. Nach der Freigabe im PC-Browser wechselte die Ansicht zu „Sprechen“ und „Mit dem PC gekoppelt.“. Die neue Bedienung sowie die deutsche Spracheingabe über den Tunnel sind am physischen Gerät zu prüfen.

Die physische Brille erreichte mit der Bügelsteuerung „Sprechen“. Nach der PC-Freigabe und dem Sprachversuch meldete sie „Befehl nicht erkannt“. Der erkannte Wortlaut ist unbekannt. Der aktualisierte Gateway-Kandidat akzeptiert auch „Heute lernen“ und die Schreibweise „Beginne Daf Jomi“. Der HTTP-Test prüft die Antwort für alle Varianten und die Abweisung anderer Sätze. Eine erfolgreiche Sprachantwort auf der Brille ist noch offen.

### Sprachabruf auf der physischen Brille

Am 29.11.2026 bestätigte der Nutzer nach dem Gateway-Update den Sprachbefehl „Heute lernen“. Die Brille zeigte als Tages-Daf **Arakhin 12** an und spielte die separate hebräische Aufnahme **אוֹהֵב (ohév)** hörbar ab.

Der Nutzer bestätigte auch die hebräische Referenz unter der Tages-Daf-Antwort. Beim gesprochenen „Beginne Daf Yomi“ meldete die Brille weiterhin „Befehl nicht erkannt“. Der erkannte Wortlaut dieses Versuchs ist unbekannt. Der aktualisierte Agent nennt „Heute lernen“ als Sprachbefehl und zeigt bei HTTP 422 das erkannte Transkript auf der Brille an. Die neue Anzeige wurde lokal getestet.

Nach dem Geräteupdate meldete der Nutzer als erkannten Wortlaut „Beginne da filme (jömli)“. Der Gateway-Test deckt „Beginne da Filme“ sowie den Zusatz „jömli“ mit und ohne Klammern ab. Alle drei Eingaben lieferten am Referenzdatum 29.11.2026 dieselbe vollständige Antwort zu Arakhin 12 wie „Heute lernen“. Der erneute Sprachversuch mit dieser Zuordnung auf der Brille steht aus.

Auf der Brille gelang „Beginne Daf Yomi“ nach der ersten Korrektur nur gelegentlich. Der Nutzer meldete „Jummy“, „jo mi“, „filmi“, „jömli“ und „fjomi“. Der aktualisierte Gateway-Kandidat vergleicht die zusammengezogene Lautform des Studiennamens. Die Schnittstellenprüfung deckt alle fünf Angaben jeweils allein und mit vier Befehlsanfängen ab. Alle 25 Eingaben lieferten für den 29.11.2026 dieselbe Antwort wie „Heute lernen“, einschließlich Arakhin 12 und der hebräischen Referenz. Die Trefferquote des neuen Kandidaten auf der physischen Brille ist offen.

Weitere vom Gerät gemeldete Transkripte waren „Beginne darf jomi“, „Beginne das Film“, „Beginne das Jummy“, „Beginne Gafjomi“ und „Beginne darf yummy“. Im lokalen Gateway-Test riefen alle fünf denselben Daf wie „Heute lernen“ ab. „Beginne das Filmprojekt“ und „Beginne das Filmen“ wurden abgewiesen. Die Erkennung dieser Varianten beim nächsten Versuch auf der Brille ist offen.

Der Nutzer meldete bei weiteren Versuchen sieben Transkripte mit „Beginne“ oder „Beginner“. Alle sieben lösten in der lokalen Schnittstellenprüfung dieselbe zweisprachige Tages-Daf-Antwort wie „Heute lernen“ aus. Die Prüfung schließt „Beginne den Film“ und längere Filmsätze als Gegenbeispiele ein. Die Trefferquote beim Sprechen auf der Brille ist weiterhin offen.

Der Nutzer bestätigte im lokalen Arakhin-Leser den Quellenlink zu 6a und die Meldung für die unbelegte Seite 12a. Beim Wechsel verschwand der vorherige Kommentar.

## Beit Din Gadol · 29.11.2026

63.051 eindeutige Kennungen wurden am festgelegten Commit mit allen 239 Datendateien abgeglichen. Jede Indexzuordnung stimmte mit genau einem Datensatz überein. Die portable Ausgabe enthält Titel, Herkunft, Kennung, Prüfmerkmal, Chunknummer und Original-URL. Aus einem fehlenden oder negativen Prüfmerkmal wird keine inhaltliche Freigabe abgeleitet.

Der Browsertest des Online-Lesers verwendete lokal bereitgestellte Originaldateien. Die Beispielkennung aus Chunk 1 zeigte den hebräischen Titel, das Prüfmerkmal und beide Quellenlinks. Bei unbekannter Kennung verschwand der vorherige Treffer. Für die portable HTML-Datei wurde der Netzwerkzugriff deaktiviert und je eine Kennung aus dem ersten und letzten Chunk geprüft.

Der Nutzer bestätigte beim Beit-Din-Gadol-Test den Status „Prüfung ausstehend“ und den Aufruf der hebräischen Frage zu Hadassim auf din.org.il.

## Vom Tages-Daf zum Amud

Im Chromium-Test mit lokalem Gateway und festem Kalenderdatum 29.11.2026 funktionierte der öffentliche Abruf über „Zum heutigen Daf“ ohne Testcode. Arakhin 12a und 12b führten zur Editionsmeldung für einen leeren Amud. Aus der authentifizierten Antwort für den 28.11. führten die beiden Schaltflächen zu drei bzw. vier Abschnitten auf 11a bzw. 11b. Beim Wechsel zu Meilah 7 verschwanden die vorherigen Texte und Verweise. Die manuelle Suche nach Arakhin 6a war weiterhin möglich.

Am PC bestätigte der Nutzer den leeren Amud 12b, die drei Abschnitte zu Arakhin 11a, die vier zu 11b und das Ausblenden der vorherigen Abschnitte beim Wechsel zu Meilah 7. Der gepinnte Ben-Jehojada-Baum enthält zwei hebräische Meilah-Dateien mit dem Grundtext des Traktats. Ein als Ben Yehoyada auf Meilah ausgewiesener Senlake-Export wurde dort nicht gefunden. Der öffentliche Lernblattlink zu Meilah 7 führt zum Shiur „Meilah 7 — A stolen answer“.

Der Nutzer bestätigte beide Gemara-Links vom Meilah-7-Quellenblatt zu Sefaria und anschließend den Beginn von Ben Yehoyada zu Bekhorot 4a auf Sefaria.

## Bekhorot im PC-Leser

Der Originalexport ist 57.412 Byte groß. Alle 31 Abschnitte auf 17 Amudim stimmten beim Abruf der exakten Senlake-Ausgabe über Sefarias Text-API mit dem Export überein, einschließlich Auszeichnung und Vokalisation. Sämtliche geprüften Versionsantworten nannten die Lizenz Public Domain. Die erste belegte Stelle ist 4a, der letzte Marker 58a. Ein nicht enthaltener Amud ergibt HTTP 404. Leere vorhandene Amudim ab 2a erhalten den Status empty_in_edition. Die Originaldateien beider Werke wurden byteweise mit ihrem Git-Objekt verglichen.
