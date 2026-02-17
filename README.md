# Math-TCG (Arbeitsname)

Ein kinderfreundliches Sammelkartenspiel zum spielerischen Lernen von Addition und Subtraktion.

## Projektübersicht

Math-TCG kombiniert klassische TCG-Mechaniken (Monster beschwören, Zauber wirken) mit mathematischen Grundlagen. Das Spiel skaliert über den Zahlenraum (6, 12, 24), sodass es mit den Fähigkeiten des Kindes wächst.

**Zielgruppe:** Kinder ab ca. 6 Jahren  
**Lernziel:** Festigung des Zahlenraums bis 24, schnelles Addieren (Würfelaugen) und Subtrahieren (Schadensberechnung).

## Dokumentation

Die detaillierte Projektdokumentation findest du im `docs/` Ordner:

*   **[Projekt Brief](docs/PROJECT_BRIEF.md)**: Ziele, Designphilosophie und Konzept.
*   **[Regelwerk](docs/RULES.md)**: Spielablauf, Kampfmechanik und Kind-Modus.
*   **[Sets & Skalierung](docs/SETS.md)**: Wie der Zahlenraum von CORE bis EXP2 wächst.
*   **[Datenmodell](docs/CARD_MODEL.md)**: Struktur der Kartendaten (JSON) und Beispiele.
*   **[Art Pipeline](docs/ART_PIPELINE.md)**: Generierung von Assets via ComfyUI.
*   **[3D-Druck](docs/3D_PRINTING.md)**: Konzepte für physische Spielhilfen (Tracker, Dials).
*   **[Entscheidungslog](docs/DECISIONS.md)**: Historie der Designentscheidungen.

## Next Steps Checkliste

- [ ] **Validierung**: Pydantic-Schema für `CARD_MODEL` erstellen.
- [ ] **Content**: Erste Liste von je 10 Karten für CORE-Set definieren.
- [ ] **Engine**: Einfache Python-Simulation für Wahrscheinlichkeiten (1d6 vs 1d6) implementieren.
- [ ] **Art**: Erste Templates für Rot/Blau/Grau in ComfyUI testen.
- [ ] **Print**: Prototyp für Summoner-HP-Drehscheibe (0-6) erstellen.
- [ ] **Playtest**: Papier-Prototyp mit Würfeln testen.

## Offene Fragen

- Soll es ein "Deckbau"-Limit geben oder feste Decks?
- Wie werden Token (z.B. +1 Würfel) physikalisch dargestellt?
