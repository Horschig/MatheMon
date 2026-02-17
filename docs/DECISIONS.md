# Decisions Log

Hier werden wichtige Architekturentscheidungen und Design-Festlegungen dokumentiert.

## Status Codes
*   **PROPOSED**: Vorschlag, noch nicht beschlossen.
*   **ACCEPTED**: Beschluss gefasst, wird so umgesetzt.
*   **DEPRECATED**: Veraltet, nicht mehr gültig.

---

## 2026-02-17: Ressourcen-System (Mana)
**Status:** ACCEPTED

Einführung von Mana-Karten zur Pacing-Kontrolle.
*   **Regel:** "Entweder Mana-Karte ODER Biest spielen".
*   Dies verlangsamt den Aufbau von Biest-Armeen und zwingt zu taktischen Entscheidungen (Ressourcenaufbau vs. Board-Präsenz).
*   **Implikation:** Karten benötigen nun ein `cost` Feld.

## 2026-02-17: Kinderfreundliche Farbpalette & Beast-Artstyle
**Status:** ACCEPTED

Wir nutzen eine sanfte Farbpalette und "Kuschel"-Look für Biester.

*   **PLUS:** Hellblau (statt Rot)
*   **MINUS:** Pink/Violett (statt Blau)
*   **NEUTRAL:** Grau
*   **Beasts:** wie Kuscheltiere: süß, weich, freundlich; ein bisschen frech/grimmig ist ok, aber **nicht scary**

## 2026-02-17: Initiale Design-Parameter (Default v0)
**Status:** ACCEPTED

Initiales Regelset für Version 0.

*   **Sets & Skalierung:**
    *   CORE: 1d6, Max 6.
    *   EXP1: 2d6, Max 12.
    *   EXP2: 4d6, Max 24.
*   **Lebenspunkte (Summoner):**
    *   Skalieren analog zu Würfeln: 6 / 12 / 24.
*   **Faktionen / Elemente:**
    *   PLUS (Hellblau): Offensivmodifikatoren.
    *   MINUS (Pink/Violett): Defensivmodifikatoren.
    *   NEUTRAL (Grau): Utility.
*   **Karten-Komplexität:**
    *   Constraint: Maximal 1 Effekt pro Karte.
    *   Keine "Stack"-Mechanik (First-In-Last-Out), sondern sofortige Abwicklung.

## TODO / Offene Fragen
- Details zur Mana-Abwicklung (z.B. "Erschöpfen" vs. "verbrauchen").
