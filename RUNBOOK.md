# Entwicklung, Betrieb und Rücknahme

## Reproduzierbarer Start

Ab Repository-Stamm Python 3.12 und Node 24 verwenden. Die Software läuft lokal. Der öffentliche Datenstand ist enthalten. Abhängigkeiten einmal installieren.

```sh
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
npm ci --ignore-scripts --no-audit --no-fund
.venv/bin/python -m unittest discover -s tests -v
.venv/bin/python -m tools.export_openapi --check
npm test
npm run pack:display
./node_modules/.bin/aix list shekhina-display.aix
.venv/bin/python -m tools.run_pilot
```

Unter Windows entspricht `.venv/bin/python` dem Programm `.venv\Scripts\python.exe`. Der Pilotstarter läuft im interaktiven Terminal. Die PWA unter http://127.0.0.1:8000/ zeigt das feste Referenzdatum für den Test. Der Starter erzeugt einen befristeten Sitzungscode, der innerhalb dieser Sitzung mehrfach benutzt werden kann. Ein Neustart ersetzt ihn, Strg+C beendet den Prozess. Für Metadaten ohne Sitzung reicht `python -m uvicorn gateway.app:app --host 127.0.0.1 --no-access-log`; der geschützte Testbefehl ist in diesem Modus gesperrt.

Die kostenlose lokale Prüfung löst keine Modell-, TTS- oder Hostingaufträge aus. Es gibt keinen Dauerdienst. Die PWA puffert nur ihre Oberfläche. Eigene Fragen, Hörproben und private Texte werden durch den Service Worker nicht gespeichert. Zur Geräteanbindung gelten die Schritte und die HTTPS-Voraussetzung im [Geräteprotokoll](docs/ROKID.md). Bei späterem externen Betrieb TLS, Origin-Freigabe, Rate-Limits, Protokollierung, Widerruf und Missbrauchsschutz prüfen. Der Pilot ist für einen einzelnen Bediener konzipiert.

## Datenstand nachbauen

In einem gemeinsamen Elternverzeichnis die beiden öffentlichen Git-Repositories als `Daf-Yomi` und `Beit-Din-Gadol` klonen. Die in `gateway/sources.py` genannten Commitobjekte müssen lokal verfügbar sein. Beispiel:

```sh
git clone --filter=blob:none --no-checkout https://github.com/Moriahise/Daf-Yomi ../Daf-Yomi
git clone --filter=blob:none --no-checkout https://github.com/Moriahise/Beit-Din-Gadol ../Beit-Din-Gadol
.venv/bin/python -m tools.build_snapshot .. --check
```

Der Import liest anhand der festgelegten Commit-IDs über Git. Er prüft Struktur, Quellenkennungen, Datumszuordnung und Existenz beider Leserdateien. Für ein neues Quellenpaar die Revisionen in einem Arbeitsbranch ändern, den Snapshot erzeugen, die Herkunft und Unterschiede prüfen, dann gegen den bisherigen Stand vergleichen.

```sh
git show main:gateway/data/snapshot.json > ../baseline.json
.venv/bin/python -m tools.build_snapshot ..
.venv/bin/python -m tools.review_candidate ../baseline.json gateway/data/snapshot.json
```

Die Ausgabedatei wird erst nach erfolgreichem Aufbau atomar ersetzt. Bei fehlender Quelle, fremdem Schema oder ungültiger Referenz scheitert die Prüfung. Bei einem fortgeschobenen Fenster historische Vergleichsfälle in einem eigenen festgeschriebenen Testbestand weiterführen, bevor die aktuellen Tagesfälle umgestellt werden.

## Kontrollierte Verbesserung

Ein reproduzierbarer Fehler wird als Testfall mit erwartetem Verhalten erfasst. Im Kandidatenbranch wird genau die beobachtete Ursache geändert. Der Vergleich blockiert verlorene Tage innerhalb des überlappenden Fensters, verlorene Publikationsbelege und abweichende Referenzen. Die CI prüft zusätzlich die Originalrevisionen und die fünf Displayzustände. Ein fachlich begründeter Quellenwechsel benötigt dokumentierten Vergleich, Review und eine Entscheidung. Automatisches Deployment, Merge, Kontoerstellung und Änderung fremder Repositories gehören nicht zum Workflow. Ob GitHub Review serverseitig erzwingt, hängt von den separat verwalteten Branchregeln ab.

Zur Rücknahme den letzten bestätigten Commit in einer separaten Arbeitskopie auschecken, QA ausführen und diesen Stand für den lokalen Test starten. Eine bereits übernommene fehlerhafte Änderung in einem Reparaturbranch per `git revert <commit>` rückgängig machen. Kein Umschreiben der Branchhistorie. Der Index ist aus den dokumentierten Quellen neu erzeugbar. Diese Phase erzeugt keine routinemäßigen Downloadarchive, keine privaten Logs und keine periodischen Backup-Jobs.

## Typische Ergebnisse

| Ergebnis | Behandlung |
|---|---|
| 401 | Neuen lokalen Pilotprozess starten und aktuellen Code verwenden. |
| 404 für ein Lerndatum | Fenster in `/v1/health` prüfen. Erweiterung nur aus geprüftem Quellenstand. |
| 422 | Testbefehl, ISO-Datum und genau ein erlaubtes Profil `daf-yomi` prüfen. |
| Anzeige klappt, Netztest fehlt | Feste HTTPS-Origin, richtige Pilotinstanz und Erreichbarkeit von der Brille prüfen. |
| Sprache/Audio auf Firmware nicht verfügbar | Teilbefund erfassen, PWA und danach CXR-L als Fallback prüfen. |

## Arakhin-Ausgabe verifizieren

Für CI und Offlinevergleich genügt eine Arbeitskopie von Moriahise/Ben-Jehojada mit der in `gateway/sources.py` angegebenen Revision. Der optionale Schalter ruft die konkrete Sefaria-Ausgabe über HTTPS ab. Unterschiede beenden die Prüfung mit Fehler. Weder der lokale Datenstand noch das Quellrepository werden dabei verändert.

```sh
.venv/bin/python -m tools.verify_arakhin ../Ben-Jehojada
.venv/bin/python -m tools.verify_arakhin ../Ben-Jehojada --sefaria
```

## Portabler Leser für Beit Din Gadol

Der Leser unter `/beit-din.html` lädt den öffentlichen Index beim ersten Nachschlagen und anschließend die Datei für die angegebene Kennung. Für den Windows-PC lässt sich aus dem festgelegten Git-Stand eine einzelne HTML-Datei mit den Metadaten erzeugen. Die Suche in dieser Datei läuft offline. Zum Öffnen der Quellenlinks ist ein Internetzugang nötig.

```sh
python -m tools.build_beit_reader ../Beit-Din-Gadol Beit-Din-Gadol.html
```
