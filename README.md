# SHEKHINA AI · Rokid Glasses Display Edition

SHEKHINA AI soll eine deutsch gesprochene Lernfrage innerhalb der gewählten Quellen auf Hebräisch, Aramäisch und Englisch recherchieren und Fundstellen auf der Brille anzeigen oder vorlesen. Beit Din Gadol ist die bestehende Wissensplattform. Die Quellprojekte behalten die redaktionelle Hoheit.

**Phase 1** liefert einen paketierbaren Rokid-Agenten mit fünf Anzeigekarten und ein lokal startbares, lesendes Gateway. Das Gateway beantwortet Daf-Yomi-Kalenderabfragen mit Quellenrevision und Links zur öffentlichen Lernseite und zum Quellenblatt. Die PWA und der optionale AIUI-Gerätetest verwenden denselben deutschen Pilotbefehl. Sprach-, Netzwerk- und Audioabnahme auf der persönlichen Brille sind offen.

| Einstieg | Zweck |
|---|---|
| [Verbindlicher Masterplan](MASTERPLAN.md) | Originalversion 1.0 vom 28.11.2026 |
| [Arbeitsstand](PROGRESS.md) | Verifizierte Ergebnisse, offene Aufgaben und direkter Wiedereinstieg |
| [Rokid und Geräteprüfung](docs/ROKID.md) | Offizielle Schnittstellen, Agentenimport und Prüfprotokoll |
| [Architektur und Entscheidungen](ARCHITECTURE.md) | Anforderungen, Module, Rechte und Datenverträge |
| [Quelleninventar](docs/QUELLEN.md) | Untersuchte Revisionsstände, tatsächliche Dateiformate und Importgrenzen |
| [Phasen und Abnahme](ROADMAP.md) | Zehn Phasen, Messverfahren und Freigabekriterien |
| [Betrieb und Qualität](RUNBOOK.md) | Wiederaufbau, Vergleich von Verbesserungen, Rücknahme |
| [OpenAPI](openapi.yaml) | Implementierte HTTP-Schnittstelle |
| [Geprüftes AIX-Paket](dist/shekhina-display-0.1.0.aix) | Paket aus dem protokollierten Simulatorlauf |
| [Display-Agent](agents/display) | In Rokid AIUI Studio importierbarer Projektordner |

## Ben Yehoyada auf Arakhin lesen

In der lokalen PWA „Ben Yehoyada auf Arakhin“ öffnen. `Arakhin 6a`, `Arachin 6a` und `ערכין דף ו ע״א` führen zum selben Originalabschnitt. Für 2a und 2b zeigt der Leser ausdrücklich, dass die untersuchte Ausgabe dort keinen Kommentar enthält. Jeder Absatz verlinkt die genaue Originalzeile. Der Leser ist auch über `GET /v1/ben-yehoyada/Arakhin%206a` erreichbar.

## Lokal starten

Python 3.12, Node.js 24 und npm. Beispiele für eine POSIX-Shell, im Repository-Stamm.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m tools.run_pilot
```

Die lokale PWA unter http://127.0.0.1:8000/ öffnen und den befristeten Code aus dem Terminal verwenden. In einer zweiten Shell:

```sh
curl 'http://127.0.0.1:8000/v1/dafyomi/today?on=2026-11-28'
npm ci --ignore-scripts --no-audit --no-fund
npm test
npm run pack:display
```

Der Beispieltag ergibt Arakhin 11 (ערכין דף 11), die Referenzen Arakhin 11a und 11b sowie beide Leserlinks. Der Datenstand im Commit umfasst 90 Tage vom 28.11.2026 bis 25.02.2027. Ohne Datumsparameter gilt das bürgerliche Datum in Jerusalem. Außerhalb des geprüften Zeitraums antwortet das Gateway mit HTTP 404. Für den vollständigen Testlauf siehe [Betrieb](RUNBOOK.md).
