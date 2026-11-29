# Arbeitsstand · 29. November 2026

**Phase 1 ist implementiert und lokal geprüft. Der gesprochene Abruf des Tages-Daf ist auf der persönlichen Rokid-Brille bestätigt.**

- **Gerätetest, Kandidat vom 29.11.2026:** Nach der Kopplung über den PC rief der Nutzer auf der Brille mit „Heute lernen“ den Tages-Daf Arakhin 12 ab. Die hebräische Audioprobe אוֹהֵב war hörbar.
- **Neu am 29.11.2026:** Arakhin ist in der PWA und über `GET /v1/ben-yehoyada/{ref}` abrufbar. 54 hebräische Kommentarabschnitte auf 15 Amudim, gegen die gepinnte TXT-Datei und die genaue Sefaria-Ausgabe geprüft. Für 47 der 62 abrufbaren Amudim enthält die Ausgabe keinen Kommentar. Die beiden technischen Anfangsmarken 1a/1b sind ausgeklammert.
- Der erste vollständig integrierte Pilotstand ist [834cc8f](https://github.com/Moriahise/Shekhina-AI/commit/834cc8fb9c76182ae3710052432e43b94e917124). [GitHub-Prüflauf](https://github.com/Moriahise/Shekhina-AI/actions/runs/46188453086) erfolgreich. Für den aktuellen Commit siehe `git rev-parse HEAD`.
- Der initiale Schreibtest auf `main` gelang mit Commit `66852fa4d5ff3ecae45f19a6107ef3aea549f32c`. Der aktuelle integrierte Stand ist mit `git rev-parse HEAD` und `git log -1` identifizierbar. Der Masterplan 1.0 ist im Original übernommen. SHA-256 `f58f8274631964c9f3d6f623e68ca3f16d9b3a27442d2d70c459c8d59388d722`.
- Agent, PWA und Gateway sind vorhanden. Ohne Gerätezugang läuft der Pilot in der PWA. `POST /v1/ask` ist auf eine befristete Testsitzung, einen Befehl und einen erlaubten Quellenbereich begrenzt. Vom Masterplan vorgesehene weitere Endpunkte sind geplant.
- Der lokale Datenstand enthält die Kalendertage 28.11.2026 bis 25.02.2027. Das PC-Gateway war über den temporären HTTPS-Tunnel von der Brille erreichbar. Allgemeine Suche, Sefaria-Liveabruf und laufender Datenabgleich sind offen.
- Zehn Phasen sind mit überprüfbaren Kriterien beschrieben. Der erste Verbesserungszyklus hat eine fehlerhafte Darstellung der gemischten Referenz in der Vorschau korrigiert. Finanzielle Obergrenzen des Masterplans sind Planungsvorschläge und wurden nicht als Freigabe behandelt.
- Der [Testbericht](TEST_REPORT.md) enthält die tatsächlich ausgeführten Prüfungen. Für die Fortsetzung [NEXT_STEPS.md](NEXT_STEPS.md) lesen. Private und redaktionelle Systeme sind ausschließlich als Quellen berücksichtigt.
