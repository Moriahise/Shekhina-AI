# Architekturentscheidungen

## Entscheidungsprotokoll · 28.11.2026

| Nr. | Entscheidung | Begründung und erneute Prüfung |
|---|---|---|
| 01 | AIUI auf der Brille zuerst | Offizieller Entwicklungsweg für Rokid Glasses und direkter GitHub-Import. CXR-L als Ausweichweg untersuchen, falls die Geräteabnahme für Anzeige oder Bedienung scheitert. |
| 02 | API und statische Leserplattform getrennt | GitHub Pages liefert bestehende Leseseiten. Lokales Gateway kann offline geprüft werden. Hosting, Authentisierung, TLS und Budget vor externer Erreichbarkeit entscheiden. |
| 03 | Zunächst reproduzierbare, festgeschriebene Daten | Datum, Quellrevision und Fehlerfälle sind kontrollierbar. Erst nach Vergleich automatisch neue Kandidaten erzeugen. |
| 04 | Eigene freigegebene Lesebestände zuerst | Redaktion und private Quellen bleiben unter ihrer bestehenden Freigabe. Änderungen ausschließlich im zentralen Entwicklungsrepository. |
| 05 | Tageswechsel in Asia/Jerusalem | Entspricht dem Daf-Kalender. Für Parashat haShavua Israel/Diaspora künftig explizit wählen, Wochen ohne reguläre Lesung aus dem Kalender übernehmen. |
| 06 | Halakha als belegtes Lernen | Quellenaussage, Erläuterung und Anwendung trennen. Keine automatische Erteilung eines persönlichen Psak. Chavruta-Fragen erkennbar als Lernfragen kennzeichnen. |
| 07 | Sprach- und Suchanbieter austauschbar | PostgreSQL/pgvector als späteres Ziel. Externe TTS, einschließlich Azure Speech als Option aus dem Masterplan, erst nach Sprachtest, Datenflussprüfung und Kostenfreigabe. |
| 08 | Verbesserungen über getestete Kandidaten | Fehler werden zu reproduzierbaren Fällen. Automatisierung kann Vorschläge vergleichen. Freigabe, Zusammenführung und Rücknahme bleiben nachvollziehbare Entscheidungen. |
