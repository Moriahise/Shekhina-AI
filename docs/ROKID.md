# Rokid Glasses mit Display · Kompatibilität und Prüfprotokoll

## Herstellerstand, geprüft am 28.11.2026

| Weg | Herstellerangabe | Projektentscheidung |
|---|---|---|
| AIUI / AIUI Studio Global | JavaScript und Ink-Seiten für Rokid Glasses. Import aus GitHub inklusive Unterordner, Preview, Package AIX, dann im Hi-Rokid-Entwicklermenü das Ressourcenpaket aktualisieren. | Vorrangiger Testweg. Dokumentationsreferenz 0.20.0, lokales AIX-CLI 0.13.0, Ink-Webvorschau 0.20.1. Drei unterschiedliche Versionsnummern. |
| CXR-L | Öffentliches Android-/iOS-SDK über die Rokid AI App, Geräte-I/O für Anzeige, Audio und Befehle. Das Herstellerportal listet 1.1.2. | Smartphone-Fallback, wenn AIUI auf dem konkreten Gerät nicht verfügbar ist. Keine Integration in Phase 1. |
| CXR-M und CXR-S | CXR-M wird von Rokid als Business-Angebot für Android geführt, ergänzbar durch CXR-S auf der Brille. | Kein Business-Zugang erforderlich oder eingerichtet. |
| Standalone-Android | Rokid dokumentiert eigenständige Apps auf YodaOS-Sprite. | Nur bei belegtem Bedarf nach AIUI- und CXR-L-Prüfung. |
| AIUI-Einzelfunktionen | `SpeechRecognition` für Transkripte, HTTPS `fetch`, `AudioPlayer` für lokale und externe Dateien, `onKeyUp` für Tastenereignisse. | Testagent verwendet diese dokumentierten Schnittstellen. Antrag auf Deutsch über `lang='de-DE'` ist keine Zusicherung der Firmwareunterstützung. |

[Global QuickStart 0.20.0](https://open.rokid.com/aiui/guide/quickstart/quickstart?lang=en-US&version=0.20.0) · [Laufzeit und Geräteunterschiede](https://open.rokid.com/aiui/guide/runtime/env?lang=en-US&version=0.20.0) · [SDK-Übersicht](https://developerdoc.rokid.com/sdk?lang=en) · [Spracherkennung](https://open.rokid.com/aiui/guide/basic/ai/asr?lang=en-US&version=0.20.0) · [HTTPS](https://open.rokid.com/aiui/api/network/https?lang=en-US&version=0.20.0) · [AudioPlayer](https://open.rokid.com/aiui/api/media/audio-player?lang=en-US&version=0.20.0) · [Herstellerbeispiele am untersuchten Commit](https://github.com/jsar-project/AIUI/tree/a6f2ad7472e0719c4e5c056356611000e8bee8df/packages/create-aiui-agent/template)

## Geräte-Matrix

| Merkmal | Gegenwärtiger Befund |
|---|---|
| Produktfamilie | Rokid Glasses mit Display, durch Nutzer bestätigt |
| Modellkennung, Firmware, Hi-Rokid-App-Version, Kontoregion | Auf der persönlichen Brille bzw. in der App abzulesen |
| Entwicklerzugang und Paket im eigenen Konto | Noch nicht praktisch geprüft |
| Websimulation | Siehe [Testbericht](../TEST_REPORT.md) |
| HE/ARC auf dem Display, deutscher ASR, Mikrofonfreigabe, HTTPS, Audioausgang, Bedienelemente | Reale Abnahme ausstehend |
| Kamera | Kein Kamerazugriff im Paket. Separater nutzerinitiierter Versuch vor einer OCR-Implementierung. |

## Erster Gerätetest

1. In [AIUI Studio Global](https://aiui-global.rokid.com/) mit dem eigenen Rokid-Konto anmelden. **Import from Github** wählen, Repository `Moriahise/Shekhina-AI`, gewünschten geprüften Commit bzw. `main`, Ordner `agents/display`. In der Vorschau die fünf Karten durchlaufen. Der Code benötigt für die Anzeigekarten keine Netzadresse.
2. Für einen privaten Test **Build & Review → Package AIX** wählen. In **Hi Rokid → Settings → Developer → Update glasses resource package** aktualisieren. Agent über die im eigenen Konto verfügbare Aktivierung starten. Der Hersteller nennt semantisches Öffnen als Beispiel. Verfügbarkeit und Sprachform können je Konto variieren. Eine Store-Einreichung gehört nicht zum Test.
3. DE, EN, HE mit Niqqud, ARC sowie die gemischte Referenz aufrufen. Enter beziehungsweise die entsprechende Brillenbedienung schaltet weiter. Wortfolge, Zuordnung der Punkte, vollständige Darstellung von „2a“, Zeilenumbruch und Lesbarkeit prüfen. Das Paket trennt Zahlen-/Amudreferenz und hebräischen Werktitel in eigene Textfelder.
4. Mit der im Simulator als **↓** belegten Eingabe die Testseite öffnen und **Audioprobe** wählen. Zu hören ist das hebräische Wort אוֹהֵב. Ein erfolgreicher Decoder-Aufruf allein bestätigt die hörbare Ausgabe auf der Brille noch nicht.
5. Für den vollständigen Sprachtest den lokalen Pilotserver starten. Für diesen Test muss dieselbe Instanz unter einer vom Gerät erreichbaren, vertrauenswürdigen HTTPS-Adresse bereitstehen. Im privaten Entwicklungsstand `agents/display/lib/config.js` auf genau diese Origin setzen und neu paketieren. Ein lokales Gateway auf 127.0.0.1 ist von der Brille aus nicht erreichbar. Zugang über vorhandene Infrastruktur prüfen, vor einer neuen externen Einrichtung Kosten und Zugriffsmodell klären.
6. Im Gerätetest durch Wischen blättern und mit einem einzelnen Tipp bestätigen. **Koppeln** zeigt sechs Ziffern an. Am PC unter http://127.0.0.1:8000 oben den Testcode aus dem Terminal eingeben, unter **Brille koppeln** die sechs Ziffern eingeben und **Brille freigeben** wählen. Auf der Brille **Kopplung prüfen** antippen. Die Freigabe der Ziffern ist drei Minuten möglich. Die Sitzung endet spätestens 15 Minuten nach dem Serverstart. **Sprechen** wählen und „Heute lernen“ oder „Beginne Daf Yomi“ sagen. Beide Formulierungen rufen den Tages-Daf ab. Erwartung: korrekter aktueller Daf in DE/HE, anschließend die separate hebräische **Audioprobe** über HTTPS. Sie ist ein Transporttest, keine Vertonung des Daf. Abgelaufener Code, nicht erkannter Befehl, fehlendes Netz, Stop, erneuter Start und verweigertes Mikrofon sind eigenständige Fälle.
7. Befund im Testbericht mit Datum, Commit, Modellkennung, Firmware, App-Version, Region und Ergebnis je Fall festhalten. Keine Seriennummer, Rohaufnahme, Testcodes oder privaten URLs eintragen. Bei fehlender Gerätefunktion PWA mit demselben Gateway testen und CXR-L als nächsten Vergleich dokumentieren.

## Ergebnisraster

| Fall | Bestehensnachweis | Am Gerät |
|---|---|---|
| Aktivierung und Navigation | Agent öffnet, alle Karten erreichbar, Wiederholung und Ende bedienbar | Offen |
| Schrift und gemischte Zeile | HE/ARC in Leserichtung, Niqqud richtig zugeordnet, 2a vollständig, Umbruch beurteilt | Hebräisch und Aramäisch mit Niqqud sowie die gemischte Referenz mit „2a“ als lesbar bestätigt. |
| Deutscher Befehl | Deutscher Satz tatsächlich gesprochen und korrekt zugeordnet | „Heute lernen“ lieferte Arakhin 12 auf Deutsch und Hebräisch. „Beginne Daf Yomi“ gelingt gelegentlich. Weitere Erkennungsarbeit bei erneutem Bedarf. |
| Transport und Authentifizierung | Gültiger Code liefert Antwort, abgelaufener Code wird abgewiesen | Offen |
| Audio | Lokale und über HTTPS geladene Probe vollständig hörbar | Offen |
| Unterbrechung | Stop beendet Verarbeitung, neuer Versuch nach Netzverlust möglich | Offen |
