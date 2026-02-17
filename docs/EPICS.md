# Produkt-Fahrplan & Epics

Dieser Fahrplan strukturiert die Entwicklung von Math-TCG in logische Phasen (Epics).

## Phase 1: Fundament & Prototyp (CORE)

### EPIC-01: Projekt-Setup & Tooling
**Ziel:** Eine stabile Entwicklungsumgebung und Datenvalidierung.
- [ ] Repository Struktur finalisieren (erledigt)
- [ ] Python Environment & Dependencies (`requirements.txt`)
- [ ] Pydantic Datenmodell für Karten (`src/tools/model.py`)
- [ ] Validierungs-Skript (`src/tools/validate.py`), das Constraints prüft (Max 1 Effekt, Caps).
- [ ] Unit-Tests für das Datenmodell.

### EPIC-02: CORE Set Design (Content)
**Ziel:** Das erste spielbare Set (Zahlenraum 1-6).
- [ ] Definition der 3 Fraktionen (Thematisch & Mechanisch vertiefen).
- [ ] Entwurf von 10 Karten für PLUS (Rot).
- [ ] Entwurf von 10 Karten für MINUS (Blau).
- [ ] Entwurf von 10 Karten für NEUTRAL (Grau), inkl. Mana-Karten.
- [ ] Review der Kartentexte auf Kinderfreundlichkeit.
- [ ] JSON-Datenbank (`data/cards/core.json`) befüllen.

### EPIC-03: Art Pipeline & Visualisierung
**Ziel:** Vom JSON zur druckbaren Bilddatei.
- [x] ComfyUI Setup & MCP Bridge (erledigt).
- [x] Basis-Templates generieren (Rot/Blau/Grau) (erledigt).
- [ ] Python "Compositor" Skript erstellen:
    - Lädt JSON Parameter.
    - Lädt Template.
    - Lädt/Generiert Artwork via ComfyUI.
    - Rendert Text (Name, Effekt, Stats) auf die Karte.
- [ ] Batch-Job zur Generierung aller CORE-Karten.

### EPIC-04: Print & Play Release v0.1
**Ziel:** Physisch testbares Spiel.
- [ ] PDF-Export Tool (A4 Bogen Layout, 9 Karten pro Seite).
- [ ] Kartenrückseiten-Design.
- [ ] Anleitung als PDF formatieren (Kurzfassung von RULES.md).

## Phase 2: Haptik & Simulation

### EPIC-05: Physische Komponenten (3D Druck)
**Ziel:** Unterstützung des Rechnens durch Hardware.
- [ ] CAD-Design: Summoner HP Dial (0-6 Variante für Core, 0-24 modular).
- [ ] CAD-Design: HP-Token (Herzen).
- [ ] Probedruck & Toleranz-Test.
- [ ] STL-Dateien ins Repo (`assets/3d/`).

### EPIC-06: Balancing Simulation
**Ziel:** Mathematische Fairness sicherstellen.
- [ ] Python-Simulation des Kampfsystems (Headless Simulation).
- [ ] Monte-Carlo-Simulation: Wie oft gewinnt ein 2 HP Biest gegen ein 3 HP Biest bei 1d6?
- [ ] Analyse der "First Turn Advantage" durch Mana-Regel.
- [ ] Anpassung der Kartenwerte basierend auf Daten.

## Phase 3: Skalierung (Expansion)

### EPIC-07: Expansion 1 (Zahlenraum 12)
**Ziel:** Level Up für 2. Klasse.
- [ ] Regel-Erweiterung für 2d6.
- [ ] Content: EXP1 Set Karten designen.
- [ ] Art-Assets für EXP1.

### EPIC-08: Expansion 2 (Zahlenraum 24)
**Ziel:** Expert Mode.
- [ ] Regel-Erweiterung für 4d6.
- [ ] Content: EXP2 Set Karten designen.

## Backlog / Future
- [ ] Web-basierter Deckbuilder.
- [ ] Digitale Version des Spiels (Godot Engine).
