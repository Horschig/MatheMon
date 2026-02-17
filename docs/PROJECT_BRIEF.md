# Project Brief: Math-TCG

## Übersicht
Math-TCG ist ein Kartenspiel, das mathematische Grundkompetenzen (Addition, Subtraktion) in ein spannendes Duell verpackt. Die Mechanik ist so simplifiziert, dass Kinder (~6 Jahre) sie verstehen, bietet aber durch Würfelglück und taktische Entscheidungen Spannung.

## Zielgruppe & Lernziel
*   **Alter:** ca. 6 bis 9 Jahre.
*   **Sprache:** Einfache deutsche Sätze, klare Ikonografie.
*   **Mathe-Fokus:** 
    *   Addition (Würfelaugen summieren).
    *   Subtraktion (Differenz zwischen Angriff und Verteidigung).
    *   Zahlenraumverständnis (skalierend 1-6, 1-12, 1-24).
*   **Nicht-Ziele:** Multiplikation, Division, komplexe Stack-Regeln, negative Zahlen (Ergebnisse sind min. 0).

## Fraktionen (Elemente)
Die "Farben" des Spiels repräsentieren mathematische Operationen und Spielstile.

1.  **PLUS (Hellblau)**: Offensiv.
    *   Konzept: "Dazu tun", "Verstärken".
    *   Effekte: Erhöht Angriffskraft, fügt Würfel hinzu.
2.  **MINUS (Pink/Violett)**: Defensiv / Kontrollierend.
    *   Konzept: "Wegnehmen", "Reduzieren".
    *   Effekte: Reduziert gegnerischen Schaden, zwingt zum Abwerfen.
3.  **NEUTRAL (Grau)**: Utility.
    *   Konzept: Gegenstände, Werkzeuge.
    *   Effekte: Einfache Boni (+1 Schaden, Heilung).

## Kernkonzept: Skalierende Sets
Wir erfinden das Rad nicht neu, wir machen es größer. Erweiterungen fügen keine neuen Regeln hinzu, sondern erweitern den Zahlenraum.

*   **CORE (Starter):** Zahlen bis 6.
*   **EXP1 (Advanced):** Zahlen bis 12.
*   **EXP2 (Expert):** Zahlen bis 24.

Siehe [SETS.md](SETS.md) für Details.

## Designregeln (Constraint Compliance)
1.  **Ein Effekt pro Karte:** Keine "Wenn A, dann B, sonst C". Ein Satz, eine Wirkung.
2.  **Keine Kettenreaktionen:** Effekte werden sofort abgehandelt.
3.  **Positive Ergebnisse:** Schaden ist `max(0, A - V)`. Wir rechnen nicht mit negativen HP.
4.  **Haptik:** Das Spiel muss physisch mit Würfeln und Scheiben spielbar sein.
5.  **Entweder/Oder:** Pro Runde entweder wachsen (Mana) oder kämpfen (Biest).

## Art-Style (Kinderfreundlich)
- **Biester sind Kuscheltiere:** süß, weich, freundlich; ein bisschen frech/grimmig ist ok, aber **nicht scary**.
- **Keine Waffen-Gewalt:** lieber Zauberfunken, Schilde, Elemente, lustige Gegenstände.

## TODO / Offene Fragen
- Name des Spiels finalisieren (ggf. "Summoner's Sum"? "Mathe-Duell"?).
- Ikonografie definieren (Symbol für "Würfeln", Symbol für "Schaden").
