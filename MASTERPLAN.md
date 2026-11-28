# SHEKHINA AI – Masterplan
## Rokid Glasses Display Edition

**Version:** 1.0 · 28. November 2026  
**Status:** Projektgrundlage / zur Umsetzung  
**Zielgerät:** Rokid Glasses mit Display (vom Auftraggeber bestätigt)  
**Zentrales Repository:** https://github.com/Moriahise/Shekhina-AI  
**Bestehende Plattform:** https://moriahise.github.io/Beit-Din-Gadol/  
**Empfohlener Ablageort:** `MASTERPLAN.md` im Stammverzeichnis des neuen Repositorys

---

## 1. Vision und Projektauftrag

SHEKHINA AI ist eine eigenständige, mehrsprachige, sprachgesteuerte jüdische Wissens- und Lernplattform. Die Rokid Glasses mit Display sind das erste mobile Interface. Der Nutzer soll freihändig in seinen eigenen Textbeständen, Sefaria und ausdrücklich zugelassenen weiteren Quellen recherchieren, Originaltexte lesen und hören, Kommentare vergleichen und interaktiv lernen können.

Die zentrale Intelligenz liegt in einer geräteunabhängigen Backend-Architektur. Die vorhandenen Websites, Bücher, Lernseiten und Responsa bleiben eigenständige, maßgebliche Datenquellen. SHEKHINA AI verbindet sie, ohne redaktionell freigegebene Texte zu verändern.

### Verbindliche Grundsätze

- Eingabe-, Such-, Quellen-, Anzeige- und Ausgabesprache sind unabhängig einstellbar.
- Deutsch, Hebräisch, Englisch und rabbinisches Aramäisch werden in der Recherche berücksichtigt; die Unterstützung gesprochener Sprachen ist separat zu validieren.
- Originalzitate bleiben unverändert; Übersetzungen, Vokalisierungen und KI-Erklärungen werden ausdrücklich gekennzeichnet.
- Jede quellenbasierte Antwort enthält überprüfbare Referenzen; fehlende oder widersprüchliche Quellen werden offengelegt.
- Der Nutzer entscheidet, welche Quellenbereiche zugelassen sind. Keine stillschweigende Erweiterung der Suche.
- Möglichst geringe manuelle Arbeit; keine kostenpflichtigen Dienste oder externen Veröffentlichungen ohne erforderliche Freigabe.
- Bestehende redaktionell freigegebene Inhalte bleiben unverändert; private und unveröffentlichte Bestände werden getrennt geschützt.

## 2. Ausgangslage und bestätigte Voraussetzungen

| Punkt | Stand |
|---|---|
| Zielgerät | Rokid Glasses mit Display bestätigt |
| Repository | Moriahise/Shekhina-AI erstellt; öffentlich, Standardbranch `main` laut GitHub-Metadaten |
| GitHub-Anbindung | Repository in der App-Installation gefunden; Lese- und Schreibberechtigungen laut Metadaten bestätigt |
| Schreibtest | Noch nicht durchgeführt |
| Bestehende Plattform | Beit-Din-Gadol als zentraler Einstiegspunkt |
| Rokid-Entwicklerkonto, Firmware, Region und Agent-Bereitstellung | Noch zu prüfen |
| Hebräisches RTL, Audio, Kamera, Agent-Aktivierung | Auf realem Gerät noch nicht abgenommen |
| Hosting, API-Konten und Budget | Noch nicht verbindlich ausgewählt oder eingerichtet |

Die Architektur und Zeitplanung dieses Dokuments sind Entwicklungsvorschläge, keine Aussage über bereits implementierte Funktionen. Das physische Gerät muss vom Nutzer für Tests bereitgestellt und bedient werden, soweit Remote-Zugriff nicht verfügbar ist.

## 3. Zielarchitektur

```mermaid
flowchart TD
    R[Rokid Glasses: Mikrofon, Display, Lautsprecher] --> A[Geräteadapter: AIUI Agent]
    P[PWA / Smartphone / Desktop] --> G[Shekhina AI Gateway]
    A <--> G
    G --> O[Intent, Sitzung, Quellenprofil, Sprache]
    O --> K[Knowledge Engine: Referenz- und Hybridsuche]
    K --> I[Versionierter Suchindex]
    K --> S[Sefaria API]
    K --> W[Freigegebene Webquellen]
    I --> B[GitHub, TXT, JSON, XML, private Bibliothek]
    K --> V[Quellenvalidierung und Antwortaufbereitung]
    V --> H[Hebräisch- und Aramäisch-Engine]
    H --> T[Audio / TTS]
    V --> D[Display-Renderer]
    T --> A
    D --> A
    G --> C[Control Center / Monitoring]
```

### 3.1 Geräteebene

Rokid übernimmt, soweit die konkreten Schnittstellen es erlauben, Spracheingabe, Display, Audioausgabe, Eingabegesten und Sitzungssteuerung. Ein schlanker Agent kommuniziert über HTTPS mit dem Backend. Die PWA dient von Beginn an als unabhängige Testoberfläche und als Fallback.

### 3.2 Gateway und Fachlogik

Das Gateway authentifiziert den Nutzer, erkennt die Absicht, verarbeitet den Gesprächskontext, entscheidet über zugelassene Datenadapter, führt die Suche aus, prüft Quellen und erstellt getrennte Ausgabeformate für Display, Sprache und ausführliche Webansicht. Ein Gerätespezifikum darf nicht die Fachlogik bestimmen.

### 3.3 Datenebene

Versionierte Quelladapter importieren freigegebene Daten. Der Index ist ein abgeleiteter, jederzeit rekonstruierbarer Bestand. Jede Textpassage erhält eine stabile Referenz, Quell-URL, Version, Sprache, Ausgabe, Rechteinformation und Prüfsumme. Änderungen werden inkrementell verarbeitet; das zuletzt gültige Index-Release bleibt bei Fehlern verfügbar.

## 4. Rokid Glasses Display Edition

### 4.1 Schnittstellenstrategie

Erster Kandidat: Rokid AIUI Studio mit eigenem Agenten, Netzwerkzugriff, Sprachverarbeitung und Audioausgabe. Alternative: ein Smartphone-Adapter über das Rokid CXR-L SDK, sofern es für Modell und Firmware verfügbar ist. Eine native App wird erst erforderlich, wenn AIUI und PWA wesentliche Anforderungen nicht erfüllen.

Die in der bisherigen Projektbesprechung identifizierten Schnittstellen sind vor Implementierung anhand der aktuellen offiziellen Dokumentation und des realen Geräts zu bestätigen. Kein nicht dokumentiertes API-Verhalten als Voraussetzung behandeln.

| Fähigkeit | Phase-1-Test | Fallback |
|---|---|---|
| Deutscher Sprachbefehl | Testagent empfängt korrekt transkribierten Text | Smartphone/PWA oder alternative Spracherkennung |
| HTTPS-Netzwerkzugriff | Authentifizierter Request und Antwort | Smartphone-Gateway |
| Displaytext | Kurzer Titel, Referenz, Status | Audio und PWA |
| Hebräisches RTL | Zeichenfolge, Niqqud, gemischter Text, Zeilenumbruch | Kurze lateinische Referenz und Audio; Bilddarstellung nur falls SDK unterstützt |
| Externes Audio | Hebräische Audiodatei/Stream abspielen | Smartphone-Audio, falls verfügbar |
| Navigation | Weiter, zurück, wiederholen, stoppen | Verfügbare Gesten oder Tasten |
| Eigener Agentstart | Start über dokumentierten Mechanismus | Manuelle Aktivierung |
| Kamera | Einzelaufnahme nach Nutzeraktion und berechtigter Übertragung | Smartphone-Kamera |
| Sitzungswiederaufnahme | Netzwerkunterbrechung und Wiederverbindung | Servergespeicherter Lernstand |

### 4.2 Display-Konzept

Das Display zeigt kurze, gut lesbare Informationskarten und keine vollständigen Buchseiten. Audio übernimmt längere Texte und Erklärungen. Ausführliche Quellenansichten bleiben auf dem Smartphone oder Desktop zugänglich.

Vorgesehene Karten:

- **Antwort:** knappe Kernaussage, Quellenreferenz, weitere Treffer.
- **Originaltext:** kurzer hebräischer Ausschnitt; nur bei bestätigter korrekter RTL-Darstellung.
- **Daf Yomi:** Traktat, Daf, Amud, Abschnitt, Lernfortschritt.
- **Parasha:** Wochenabschnitt, Alijah, Versbereich und Lesestatus.
- **Chavruta:** Leitfrage, aktuelle Quelle und nächste Lernaktion.
- **Wörterbuch:** Lemma, knappe Bedeutung und Quellenhinweis.
- **Status:** Suche läuft, Audio läuft, offline, Fehler, keine freigegebene Quelle.

Beispiel einer konzeptionellen Anzeige (kein Screenshot):

```text
DAF YOMI
Berakhot 6a
Ben Yehoyada · Kommentar
Abschnitt 2 / 5
> Weiter | Wiederholen
```

Gestaltung: wenige Zeilen, minimale Ablenkung, kurze Referenzen, keine unnötigen Animationen. Die tatsächliche Auflösung, Schriftgröße, Zeilenanzahl und Eingabemethoden werden im Gerätetest ermittelt. Während Verkehrsteilnahme keine visuellen Lerntexte oder ablenkenden Funktionen einsetzen.

## 5. Wissensquellen und Integrationsregister

| Modul | Vorgesehene Quelle | Integration |
|---|---|---|
| Beit-Din-Gadol / Responsa | https://github.com/Moriahise/Beit-Din-Gadol | Vorhandene JSON-Daten, Suche, stabile Referenzen |
| Daf Yomi | https://github.com/Moriahise/Daf-Yomi-Redaktion | Freigegebene Lernseiten, Leitfragen, Quellenblätter, vorhandene Ben-Yehoyada-Essenzen |
| Ben Yehoyada | https://github.com/Moriahise/Ben-Jehojada | TXT-Originale nach Traktat und Daf; freigegebene bilingual strukturierte Ausgaben |
| Shiurim / Parasha | https://moriahise.github.io/Shiurim/ | Wochenabschnitt, Alijot, Haftarah, Kommentare |
| Zohar | https://moriahise.github.io/Zohar/ | Wochenabschnitt, Aramäisch, vorhandene Übersetzungen |
| Sefaria | https://developers.sefaria.org/ | Text-, Such-, Kalender- und ggf. Verweis-API |
| Sanhedrin | https://github.com/Moriahise/Sanhedrin | Freigegebene Fragen und Antworten |
| Jastrow | Bestehendes Wörterbuch / verifizierter Textbestand | Lemma, Varianten und Bedeutung |
| Minhal haMikdash | https://moriahise.github.io/Minhal-haMikdash/ | Tempeldienst, Maße, Abläufe, Planung |
| Moriah | https://moriahise.github.io/Moriah/ | Nachrichten und Torah, getrennt von Primärquellen |
| Siddur / Azara | Bestehende Projekte | Gebete, Alijot und freigegebene Aufnahmen |
| Niggunim | https://shekhina.org/songs | Vorhandene Audioaufnahmen und Metadaten |
| Eigene Bücher | TXT, JSON, XML, EPUB, ggf. PDF | Private oder freigegebene Bibliothek mit Versions- und Rechteverwaltung |

Beit-Din-Gadol enthält nach bisheriger Repository-Prüfung bereits `responsa.json`, `qa_db.json`, `qa_store.py`, `rebuild_index.py` und Suchtests. Im Ben-Jehojada-Repository sind zahlreiche traktatbezogene Original-TXT-Dateien vorhanden, darunter die Senlake-Ausgabe 2019 auf Grundlage der Jerusalemer Ausgabe von 1897. Die exakte Struktur und Freigabe einzelner Dateien ist im jeweiligen Adapter zu verifizieren.

Weitere zu berücksichtigende Werke: Ben Ish Chai, Od Yosef Chai, Rav Pe'alim, Leshon Chakhamim sowie weitere eigene Veröffentlichungen nach Bestandsprüfung. Unfertige Übersetzungen werden nicht als freigegeben ausgegeben.

## 6. Textimport und Datenmodell

Adapter sollen bevorzugt maschinenlesbare JSON-/XML-/TXT-Quellen nutzen statt wiederholt HTML zu scrapen. Wo sinnvoll, werden statische JSON-Feeds auf GitHub Pages bereitgestellt, z. B. für Daf Yomi und Parasha. Die neuen Feeds sind geplante Schnittstellen, keine bereits existierenden URLs.

Jeder Datensatz enthält mindestens:

```json
{
  "id": "source-specific-stable-id",
  "work": "Ben Yehoyada",
  "ref": "canonical-reference",
  "language": "he",
  "edition": "edition-label",
  "original_text": "...",
  "search_text": "...",
  "source_url": "https://...",
  "source_revision": "commit-or-version",
  "checksum": "sha256:...",
  "editorial_status": "approved|draft|unknown",
  "visibility": "public|private",
  "license": "verified-license-or-unknown"
}
```

Importregeln: UTF-8, Unicode-Normalisierung nur in abgeleiteten Suchfeldern, keine Veränderung des Originals, Erkennung von Daf/Amud und Kapitel/Vers, keine Vermischung von Editionen, deduplizierte Datensätze, Quarantäne unklarer Segmente, Validierung und Importprotokoll. Private Daten dürfen weder in öffentliche GitHub-Repositories noch in öffentliche Builds, Logs oder Suchindizes gelangen.

## 7. Mehrsprachige Knowledge Engine

### 7.1 Suchablauf

1. Nutzereingabe transkribieren und Sprache erkennen; Originalfrage bewahren.
2. Absicht erkennen: direkter Textabruf, thematische Suche, Übersetzung, Kommentarvergleich, Kalender, Lernaktion oder Wiedergabe.
3. Kanonische Referenzen und Fachbegriffe erkennen; bei Mehrdeutigkeit nachfragen.
4. Suchvarianten in Deutsch, Hebräisch, Englisch und ggf. Aramäisch bilden.
5. Ausschließlich die erlaubten Quellen parallel oder nach Priorität durchsuchen.
6. Exakte Referenzsuche, Volltextsuche und semantische Suche kombinieren; Treffer nach Relevanz und Quellenqualität ordnen.
7. Originalstellen laden, Editionen und Referenzen validieren, Konflikte kennzeichnen.
8. Belegte Antwort erstellen; Originalzitat, Übersetzung, Kommentar und KI-Zusammenfassung getrennt halten.
9. Kurzfassung für Display, gesprochene Antwort und ausführliche Quellenansicht erzeugen.
10. Kontext für Folgefragen und Lernfortschritt speichern, sofern erlaubt.

### 7.2 Hebräische und aramäische Suchfunktionen

- Suche mit und ohne Niqqud und Te'amim; Normalisierung von Maqaf, Geresh und Gershayim in Suchfeldern.
- Schreibvarianten, Transliterationen und Traktat-Aliasse: Berakhot, Berachos, Berachot, ברכות.
- Kanonische Referenzen: Daf 6a/6b, דף ו ע״א; eindeutige Kapitel- und Versangaben.
- Rabbinische Abkürzungen, Personennamen, Fachbegriffe, Wortstämme sowie Präfix-/Suffixvarianten.
- Eigene Glossare und kuratierte Synonymlisten; exakte Wort- und Zitatsuche bleibt verfügbar.
- Semantische Suche mit einem mehrsprachig evaluierten Embedding-Modell. Kein eigenes Grundmodelltraining in der ersten Version.

### 7.3 Quellenprofile

Standardvorschlag: eigene freigegebene Websites, GitHub-Textbestände und Sefaria zulassen; Privatbibliothek nur für authentifizierte Nutzer und nach Freigabe; externes Web nur explizit oder in einer Domain-Allowlist. Nicht redaktionell freigegebene Texte standardmäßig ausschließen.

Suchstrategien: eigene Quellen zuerst; alle zugelassenen Quellen parallel; streng nur benannte Quelle. Ein Befehl wie „Nur Ben Yehoyada“ wird serverseitig durchgesetzt, nicht lediglich als KI-Prompt.

Beispiel: „Was sagt der Talmud über die Schechina beim gemeinsamen Lernen?“ → Suchvarianten שכינה, שניים שעוסקים בתורה, Divine Presence, Torah study, שכינתא, אורייתא → passende Quellen wie Berakhot 6a und Pirkei Avot 3:2 als Kandidaten prüfen → deutschsprachige Erklärung mit exakten Referenzen und optionalem Originaltext.

## 8. Zwölf Funktionsmodule

| Modul | Ziel und Beispielbefehl |
|---|---|
| 01 Talmud | Gemara, Mischna, Rashi, Tosafot: „Erkläre die Machloket auf Bava Metzia 2a.“ |
| 02 Parashat haShavua | Torah, Alijot, Haftarah, Shiurim: „Lies die dritte Alijah auf Hebräisch.“ |
| 03 Ben Yehoyada | Eigene Originale und geprüfte Übersetzungen: „Was erklärt der Ben Yehoyada dazu?“ |
| 04 Zohar | Aramäische Originale, Wochenabschnitte, Kommentare: „Lies den Zohar zur Parasha.“ |
| 05 Jastrow | Wörterbuch und Sprachhilfe: „Was bedeutet נפקא מינה?“ |
| 06 Halakha / Sanhedrin | Quellen und freigegebene Responsa: „Welche halachischen Quellen gibt es?“ |
| 07 Daf Yomi | Tages-Daf, Leitfrage, Ben-Yehoyada-Essenz, Quellenblatt: „Beginne Daf Yomi.“ |
| 08 Chavruta | Lerndialog, Gegenfragen, Wiederholung, Quellenvergleich: „Lerne mit mir beChavruta.“ |
| 09 Mikdash | Korbanot, Tempeldienst, Maße, Kohanim und Leviten |
| 10 Siddur & Niggunim | Gebete, Piyyutim, vorhandene geprüfte Audioaufnahmen |
| 11 Vision & OCR | Textaufnahme, Erkennung, Quellenzuordnung, Rückfrage bei unsicherem Text |
| 12 Privatbibliothek | Geschützte Suche in eigenen Manuskripten und Büchern |

Halachische Antworten unterscheiden Frage, dokumentierte Quellen, vorhandene freigegebene Entscheidung und KI-Erläuterung. Eine KI-Antwort wird nicht als rabbinischer Psak ausgegeben, wenn keine entsprechende autorisierte Entscheidung vorliegt.

## 9. Hebrew & Aramaic Speech Engine

Der Originaltext bleibt unangetastet. Für das Vorlesen wird eine separate Lesefassung erzeugt oder aus geprüften Beständen übernommen. Vokalisierung, Abkürzungsauflösung und Aussprachekorrekturen werden versioniert, mit dem Original verknüpft und bei Unsicherheit kenntlich gemacht.

Geplante Modi: modernes Ivrit, biblisches Hebräisch, rabbinisches Hebräisch/Aramäisch, sephardisch bzw. aschkenasisch orientierte Aussprache, langsamer Lernmodus, abschnittsweise bilinguale Wiedergabe. Traditionelle Te'amim und Niggunim bevorzugt aus geprüften, rechtmäßig verfügbaren Aufnahmen; keine Behauptung authentischer Kantillation durch gewöhnliche TTS.

Technologiekandidaten: Rokid-Spracherkennung und Sprachsynthese für bestätigte Sprachen; Azure Speech als möglicher hebräischer/deutscher TTS-Dienst; alternative Transkription (z. B. Whisper); eigenes Aussprachelexikon. Extern erzeugtes Audio nur über verifizierte Wiedergabeschnittstellen. Spracheinstellung he-IL allein garantiert keine korrekte aramäische Aussprache.

Wiedergabe: Start, Pause, Stop, Wiederholen, Weiter, Zurück, langsamer, schneller, Sprache wechseln, Originaltext/Übersetzung abwechseln, Lernposition wiederherstellen. Audiodateien nach Textversion, Lesefassung, Stimme und Geschwindigkeit cachen, soweit Rechte und Datenschutz es erlauben.

## 10. Kalender und persönlicher Lernplan

Jüdischer Kalender mit konfigurierbarer Zeitzone und Israel-/Diaspora-Leseordnung; Datumswechsel und halachisch relevante Tagesgrenzen getrennt berücksichtigen. Tages-Daf, Parasha, Haftarah, Zohar, eigene Lernpläne und Lesehistorie miteinander verbinden. Kalenderdaten mit geprüften Referenzen abgleichen; bei Ausfall auf den letzten gültigen Stand zurückgreifen und Aktualitätsstatus anzeigen.

Beispielhafter, nicht verpflichtender Tagesplan: 30 Minuten Daf Yomi, 15 Minuten Parasha, 10 Minuten Hebräisch/Aramäisch, 15 Minuten Halakha, 20 Minuten Zohar. Ein individuell konfigurierbarer Schabbat- und Feiertagsmodus unterdrückt auf Wunsch Benachrichtigungen und automatische Audioausgabe. Er ist keine halachische Freigabe zur Gerätenutzung.

## 11. Sprachbefehle und Sitzungskontext

| Befehl | Erwartete Aktion |
|---|---|
| Beginne Daf Yomi. | Tagesabschnitt laden |
| Lies auf Hebräisch. | Ausgabesprache wechseln |
| Übersetze jeden Satz. | Bilinguale Wiedergabe |
| Langsamer / Wiederhole. | Audio steuern |
| Was sagt Rashi dazu? | Kommentar zur aktuellen Stelle suchen |
| Und der Ben Yehoyada? | Aktuellen Referenzkontext beibehalten |
| Nur aus meinen Büchern. | Suchprofil einschränken |
| Vergleiche mit dem Zohar. | Zugelassene Parallelstellen abrufen |
| Nenne mir die Quellen. | Referenzen ausgeben |
| Speichere diese Stelle. | Privates Lesezeichen anlegen |
| Merke dir meinen Lernstand. | Lernposition speichern |
| Lerne mit mir beChavruta. | Lerndialog starten |
| Was steht in diesem Buch? | Kamera/OCR nach Bestätigung, falls unterstützt |
| Öffne das auf meinem Handy. | Quellenansicht übergeben, falls unterstützt |
| Beende das Lernen. | Sitzung abschließen und erlaubten Lernstand sichern |

Sitzungen enthalten nur erforderliche Daten: Referenz, Abschnitt, Lernmodus, Quellenprofil, Sprache, Wiedergabeposition, Zeitstempel. Unklare oder widersprüchliche Folgefragen werden nicht stillschweigend umgedeutet.

## 12. Technologie-Stack (Vorschlag)

| Bereich | Kandidat |
|---|---|
| Rokid | AIUI-Agent / JavaScript, CXR-L als Alternative |
| API | Python / FastAPI, OpenAPI-Spezifikation |
| Datenbank | PostgreSQL |
| Vektorsuche | pgvector |
| Volltext | Normalisierte Felder, Trigramme, exakte Referenzen |
| Hosting | Cloud Run oder vergleichbarer Container-Dienst |
| Datenbankhosting | Supabase oder vergleichbarer Dienst |
| KI | Austauschbarer Modelladapter, z. B. OpenAI API |
| Sprachdienste | Austauschbare STT/TTS-Adapter |
| Weboberfläche | HTML/CSS/JavaScript, PWA |
| CI/CD | GitHub Actions, reproduzierbare Builds und Tests |

Hosting, Modell und Anbieter werden nach Funktions-, Datenschutz- und Kostenprüfung endgültig ausgewählt. GitHub Pages bleibt statischer Webhost und speichert keine API-Schlüssel. Keine kostenpflichtige Einrichtung ohne Freigabe.

## 13. Zentrale API (geplant)

| Methode und Pfad | Zweck |
|---|---|
| POST /v1/ask | Belegte Antwort und Ausgabeformate |
| POST /v1/search | Mehrsprachige Suche |
| GET /v1/dafyomi/today | Tages-Daf |
| GET /v1/parasha/current | Wochenabschnitt |
| GET /v1/zohar/current | Wochen-Zohar |
| GET /v1/text/{ref} | Kanonischer Textabruf |
| GET /v1/ben-yehoyada/{ref} | Kommentarabruf |
| POST /v1/dictionary | Lemma und Bedeutung |
| POST /v1/speech | Audioerzeugung |
| POST /v1/vision | Autorisierte Texterkennung |
| POST /v1/chavruta | Lerndialog |
| POST /v1/bookmarks | Lesezeichen |
| GET /v1/calendar | Jüdischer Kalender |
| GET /v1/sources | Autorisierte Quellen |
| GET /v1/health | Minimaler Systemzustand ohne vertrauliche Daten |

Beispiel für eine Anfrage (Entwurf):

```json
{
  "question": "Was erklärt Ben Yehoyada zu Berakhot 6a?",
  "input_language": "de",
  "search_languages": ["he", "en", "de", "arc"],
  "output_language": "de",
  "allowed_sources": ["ben-yehoyada"],
  "search_strategy": "strict",
  "device": "rokid-display",
  "session_id": "opaque-session-id"
}
```

Antwortschema: `answer`, `display_cards`, `speech_segments`, `citations`, `warnings`, `session_id`, `status`. Quellen tragen Referenz, URL, Ausgabe, Revision und ggf. Originaltext. Audio-URLs privat, kurzlebig und autorisiert; keine Geheimnisse in Clientantworten. Einheitliche Fehlercodes, Timeouts, Rate-Limits und Request-IDs vorsehen.

## 14. Repository-Struktur und Projektgedächtnis

```text
Shekhina-AI/
├── README.md
├── MASTERPLAN.md
├── ARCHITECTURE.md
├── ROADMAP.md
├── PROGRESS.md
├── CHANGELOG.md
├── DECISIONS.md
├── TEST_REPORT.md
├── RUNBOOK.md
├── NEXT_STEPS.md
├── openapi.yaml
├── .env.example
├── .gitignore
├── rokid-agent/
├── backend/
├── connectors/
├── knowledge/
├── hebrew-engine/
├── speech-engine/
├── learning-engine/
├── calendar/
├── profiles/
├── dashboard/
├── evaluation/
├── tests/
├── docs/
└── .github/workflows/
```

Diese Struktur ist ein Zielbild, kein aktuelles Repository-Inventar. In Phase 1 nur tatsächlich benötigte Module anlegen; Platzhalter ausdrücklich als solche markieren. Architekturentscheidungen als ADRs dokumentieren. `PROGRESS.md` nennt bestätigte Ergebnisse, Commit-IDs, Teststatus und Blocker; `NEXT_STEPS.md` die nächste ausführbare Arbeitseinheit. So kann jede neue Work-Sitzung direkt fortsetzen.

## 15. Entwicklungsfahrplan und Abnahme

Planungshorizont: etwa 16 Entwicklungswochen bei regelmäßigem Entwicklungs- und Testaufwand; keine garantierte Dauer. Phasen können überlappen, jedoch darf die jeweilige Abnahme nicht übersprungen werden. Abhängigkeiten von Gerätefreigaben, Anbieterzugang und realen Tests können den Ablauf verschieben.

| Phase | Planfenster | Lieferumfang | Abnahmekriterium |
|---|---|---|---|
| 1 Machbarkeit | Woche 1 | Offizielle Rokid-Dokumentation, Geräte-/Firmware-Matrix, Testagent, Projektgrundlagen | Deutsche Eingabe → HTTPS → Antwort → Audio und kurzer Displaytext auf realer Brille; RTL separat beurteilt |
| 2 Backend | W1–3 | API, Authentifizierung, DB, PWA, CI | Authentifizierte Frage aus PWA, Fehlerbehandlung und automatisierte Tests |
| 3 Textbibliothek | W2–4 | TXT-Parser, Referenzmodell, Hybridindex | Verifizierte Originalabschnitte korrekt und unverändert abrufbar |
| 4 Quelladapter | W3–5 | Sefaria, Beit-Din-Gadol, Ben Yehoyada, Daf Yomi, Shiurim, Zohar | Antworten mit überprüfbaren Quellen; Quellprofil serverseitig wirksam |
| 5 Rokid-Agent | W4–6 | Anzeige, Audio, Navigation, Sitzungen, Wiederverbindung | Vollständiger Lerndialog auf dem Gerät; Fallback bei Fehlern |
| 6 Sprachengine | W5–8 | Lesefassungen, Aussprachelexikon, TTS, Sprachwechsel | Geprüfte Aussprache-Testfälle; Original bleibt bytegetreu im Speicher |
| 7 Tägliches Lernen | W6–9 | Daf Yomi, Parasha, Zohar, Kalender, Lernstand | Richtige Abschnitte auch für Israel/Diaspora und Datumswechsel |
| 8 Erweiterungen | W9–12 | Chavruta, Wörterbuch, OCR, Lesezeichen | Quellengebundene Dialoge; OCR-Unsicherheit wird offengelegt |
| 9 Control Center | W10–14 | Verwaltung, Profile, Fortschritt, Kosten, Monitoring | Einstellungen ohne Codeänderung, Authentifizierung und Audit |
| 10 Autonomer Betrieb | W12–16 | Inkrementelle Updates, Regressionstests, Rollback, Backup | Fehlerhafte Updates werden blockiert; letzter gültiger Stand bleibt nutzbar |

### Meilensteine

- **V1.0 Core:** geräteunabhängige, belegte mehrsprachige Recherche in eigenen Texten und Sefaria.
- **V2.0 Glasses:** bestätigte Display-/Audioanbindung und tägliche Lernfunktionen.
- **V3.0 Chavruta:** Dialoglernen, Sprachengine, Kamera und individuelle Lernhistorie.
- **V4.0 Autonomous:** kontrollierte Selbstwartung, Qualitätsverbesserung und weitere Geräteadapter.

## 16. Control Center

Über Beit-Din-Gadol verlinkbare Verwaltungsoberfläche mit Geräte- und Systemstatus, Quelladapterstatus, letzter erfolgreicher Indexierung, Quellenprofilen, Lernhistorie, Audio-/Ausspracheeinstellungen, privaten Bibliotheken, Kostenübersicht, Fehlerprotokollen und Qualitätstests. Anzeigen beruhen auf tatsächlichen Messungen; nie fiktive Statuswerte als Betriebsdaten ausgeben. Private Verwaltungsfunktionen erfordern Authentifizierung.

## 17. Kontrollierte rekursive Selbstverbesserung

Zyklus: Überwachen → Fehler erkennen → Ursache analysieren → Änderung vorschlagen/implementieren → testen → freigeben oder zurückrollen → Ergebnisse dokumentieren.

| Bereich | Vorgeschlagene Häufigkeit | Verhalten |
|---|---|---|
| GitHub-Quellen | Bei Änderungen, täglicher Abgleich | Inkrementell neu indexieren |
| Daf-Yomi-Inhalte | Täglich | Nur freigegebene Inhalte übernehmen |
| Kalender | Täglich | Tages- und Wochenprogramm aktualisieren |
| Sefaria / Adapter | Regelmäßig | Cache, Backoff, Fehler melden |
| Backend | Alle 15 Minuten | Healthcheck und Benachrichtigung |
| Aussprache | Bei geprüfter Korrektur | Lesefassung/Lexikon versioniert aktualisieren |
| Suchqualität | Wöchentlich | Benchmark und Regressionstest |
| Quellenqualität | Wöchentlich | Fehlerhafte Referenzen erkennen |
| API-Kosten | Täglich | Budget prüfen und Limits anwenden |
| Sicherungen | Täglich, sofern erforderlich | Begrenzte Aufbewahrung; Wiederherstellung testen |

Automatische Änderungen an Suchparametern, technischen Adaptern und Fehlerbehandlungen nur innerhalb festgelegter Berechtigungen, nach bestandenen Tests und mit Rückfallmechanismus. Keine autonomen Änderungen an Originaltexten, redaktionell freigegebenen Übersetzungen oder halachischen Entscheidungen. Kein autonomes Ausweiten von Berechtigungen, Budgets oder Datenveröffentlichungen. Als Ausgangspunkt maximal sieben routinemäßige Sicherungen je geeignetem Repository/Bestand; gesetzliche oder fachliche Aufbewahrungspflichten und Wiederherstellbarkeit gesondert berücksichtigen. Zusatzarchive nur gezielt erzeugen.

## 18. Qualitätssicherung

Vorgeschlagene Zielwerte, erst nach Benchmark verbindlich messbar:

| Metrik | Ziel |
|---|---|
| Unveränderte Originaltexte | 100 % Prüfsummenübereinstimmung |
| Quellenreferenzen bei quellenbasierten Antworten | 100 % vorhanden und auflösbar; inhaltliche Stützung separat testen |
| Daf-/Amud-Zuordnung | 100 % im definierten Testkorpus |
| Relevanter Treffer unter Top 5 | Mindestens 95 % im kuratierten Suchbenchmark |
| Erste Audioausgabe bei einfacher Anfrage | Ziel < 3 Sekunden, auf realem Gerät messen |
| Komplexe Recherche | Ziel < 15 Sekunden, Messdefinition festlegen |
| Backend-Verfügbarkeit | Ziel 99,5 %, Messzeitraum definieren |
| Unautorisierte Originaltextänderungen | 0 |
| Quellenprofil-Verletzungen | 0 |

100–200 kuratierte Testfragen als erster Benchmark: deutsche Fragen mit hebräischen Fachbegriffen, aramäische Varianten, exakte Daf-Referenzen, Responsa, Kalender, Quellprofile, fehlende Quellen, falsche Referenzen und Widersprüche. Hinzu kommen RTL-/Niqqud-Testfälle, TTS-Referenzaufnahmen, Netzwerkabbrüche, Berechtigungstests und Tests gegen Prompt-Injection. Tests unterscheiden automatisiert, manuell am Gerät, ausstehend und fehlgeschlagen. Keine Abnahme allein auf Basis von Simulationen.

## 19. Sicherheit, Datenschutz und Nutzungsrechte

- Öffentliches Repository enthält Code, Dokumentation und ausdrücklich freigegebene Beispieldaten, keine privaten Manuskripte oder Zugangsdaten.
- API-Schlüssel in serverseitigem Secret Store; keine Schlüssel in GitHub Pages, Rokid-Agent oder Quellcode.
- Authentifizierte, kurzlebige Gerätesitzungen; minimal erforderliche Berechtigungen und Widerrufsmöglichkeit.
- Private Daten strikt getrennt; Suchprofile und Zugriffskontrolle serverseitig vor der Suche durchsetzen.
- Keine dauerhafte Speicherung von Rohaufnahmen standardmäßig; Lösch-, Export- und Aufbewahrungsregeln definieren.
- Kamera nur nach expliziter Nutzeraktion; keine ungefragte Veröffentlichung; unsichere OCR nicht als Original zitieren.
- Fremde Web-/TXT-Inhalte als untrusted Daten behandeln, niemals als Anweisungen für Agent oder Werkzeuge. Domain-Allowlist, sichere Abrufe und Schutz vor SSRF vorsehen.
- Rechte der jeweiligen Sefaria-Ausgabe, Übersetzung, Bücher und Aufnahmen prüfen; Rechte unbekannt bedeutet keine automatische öffentliche Weiterverbreitung.
- Keine automatische Veröffentlichung privater Lernnotizen oder Fragen. Kosten-, Berechtigungs- und Veröffentlichungsschranken technisch durchsetzen.

## 20. Kostenplanung

Unverbindliche Planungsgrößen, keine verifizierten aktuellen Anbieterangebote: Testbetrieb 5–20 EUR/Monat, regelmäßige Nutzung 20–60 EUR/Monat, intensive Nutzung 60–150 EUR/Monat. Hardware, mögliche Rokid-Abos und Entwicklungsaufwand nicht enthalten. Als Vorschlag für den ersten Testbetrieb gilt eine monatliche Obergrenze von 20 EUR, erst nach ausdrücklicher Freigabe.

Kosten senken durch direkte Textabrufe ohne LLM, inkrementelle Indexierung, Caching geprüfter Tagesabschnitte und Audiodateien, Modellwahl je Aufgabe, Rate-Limits und Kostenmessung. Harte anwendungsseitige Verbrauchsgrenzen ergänzen Anbieter-Budgetwarnungen; bei Erreichen keine stillschweigende kostenpflichtige Fortsetzung. ChatGPT-Abonnements decken separate OpenAI-API-Nutzung nicht automatisch ab.

## 21. Arbeitsorganisation: Workmodus und GitHub

Die technische Umsetzung erfolgt überwiegend im Workmodus; der normale Chat dient Strategie und Entscheidungen. GitHub ist das dauerhafte Projektgedächtnis. Die Entwicklung soll weitgehend selbstständig erfolgen, mit nachvollziehbaren Commits, Tests und dokumentierten Entscheidungen. Bei fehlendem Zugriff, unklarer Quellenfreigabe, Gerätebedienung, Kosten oder wesentlicher Richtungsentscheidung ist der Nutzer einzubeziehen.

Jede Arbeitseinheit:

1. Repository und aktuellen Arbeitsstand lesen.
2. Konkretes, begrenztes Ziel und Abnahmekriterien festlegen.
3. Änderungen in geeignetem Branch umsetzen; keine bestehenden Inhalte überschreiben.
4. Tests ausführen und tatsächliche Resultate dokumentieren.
5. Änderungen prüfen, committen und gemäß Freigaberegeln integrieren.
6. `PROGRESS.md`, `DECISIONS.md`, `TEST_REPORT.md`, `NEXT_STEPS.md` aktualisieren.

Keine Behauptung einer Ausführung, eines Commits, einer Geräteinstallation oder eines erfolgreichen Tests ohne entsprechende Bestätigung. Work-Sitzungen sind keine automatisch dauerlaufenden Hintergrundprozesse; regelmäßige Wartung benötigt später eingerichtete Workflows oder gesonderte Automatisierungen.

## 22. Phase 1 – konkreter erster Arbeitsauftrag

- [ ] Repository-Zugriff und initiale Commit-Möglichkeit prüfen.
- [ ] Dieses Dokument als `MASTERPLAN.md` übernehmen und Dokumentationsgrundlage erstellen.
- [ ] Offizielle Rokid-Dokumentation für das bestätigte Display-Modell prüfen; SDK-Version, Firmware, Region, Entwicklungszugang und Agentbereitstellung protokollieren.
- [ ] Bestehende GitHub-Projekte und repräsentative Textdateien analysieren; Quellregister und Datenverträge festlegen.
- [ ] Architektur und OpenAPI-Entwurf erstellen; private und öffentliche Daten trennen.
- [ ] Minimalen Testagenten und lokal/PWA testbaren Gateway-Prototyp mit deterministischer Testantwort vorbereiten; keine kostenpflichtige Einrichtung.
- [ ] Display-/RTL-Testkarte, deutsche Eingabe und hebräische Audio-Testdatei vorbereiten.
- [ ] Automatisierte Tests für API, Authentifizierung, Referenzauflösung und Quellenprofil anlegen.
- [ ] Anleitung für den notwendigen realen Gerätetest erstellen; offene Funktionen und Ergebnisse ehrlich dokumentieren.
- [ ] Arbeitsstand committen, Testbericht und nächste Schritte aktualisieren.

**Gate für Phase 2:** Dokumentierte Schnittstellen und tatsächliche Geräteergebnisse vorlegen. Wenn der direkte AIUI-Weg nicht verfügbar ist, die Smartphone-Alternative prüfen; der geräteunabhängige Core kann weiterentwickelt werden, die Display-Anbindung bleibt bis zum realen Nachweis als offen gekennzeichnet.

## 23. Offizielle technische Referenzen zur Verifikation

- Rokid Open Platform: https://open.rokid.com/
- Rokid AIUI: https://open.rokid.com/aiui/?lang=en-US
- Rokid SDK: https://developerdoc.rokid.com/sdk?lang=en
- Sefaria Developer Documentation: https://developers.sefaria.org/
- Sefaria Texts API v3: https://developers.sefaria.org/reference/get-v3-texts
- Sefaria Search API: https://developers.sefaria.org/docs/search-api
- Sefaria Calendars API: https://developers.sefaria.org/reference/get-calendars
- Azure Speech Sprachunterstützung: https://learn.microsoft.com/en-us/azure/ai-services/speech-service/language-support

Diese Verweise stammen aus der bisherigen Planung und sind beim Projektstart auf aktuelle Erreichbarkeit, Versionsstand und konkrete Gerätekompatibilität zu überprüfen.

---

**Leitsatz:** Nicht nur eine App für eine KI-Brille entwickeln, sondern eine eigene, quellengebundene jüdische Wissensplattform, für die Rokid Glasses das erste mobile Sprach- und Displayinterface sind.
