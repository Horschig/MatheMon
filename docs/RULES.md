# Regeln

## Spielziel
Jeder Spieler ist ein "Beschwörer". Das Ziel ist es, die Lebenspunkte (HP) des gegnerischen Beschwörers auf 0 zu reduzieren.

## Setup
1.  Jeder Spieler wählt ein Deck.
2.  Jeder Spieler stellt seine **Beschwörer-HP** ein (abhängig vom Set: 6, 12 oder 24).
3.  Jeder Spieler zieht eine Starthand (z.B. 3 Karten - *noch zu definieren*).

## Rundenablauf
Eine Runde besteht aus einfachen Phasen:
1.  **Ziehen:** Ziehe 1 Karte.
2.  **Hauptphase:**
    *   **Entscheidung:** Du darfst in deiner Runde **entweder** eine Mana-Karte ausspielen **oder** ein Biest beschwören. Beides in einer Runde geht nicht.
    *   **Beliebig oft:** Du darfst beliebig viele Zauber und Gegenstände spielen (sofern du die Kosten bezahlen kannst).
3.  **Kampf:** Deine Biester greifen an.

## Ressourcen (Mana)
Um mächtige Karten zu spielen, benötigst du Mana.
*   **Mana-Karten:** Geben dir Energie.
*   **Kosten:** Jede Karte hat Kosten (z.B. 1 Mana). Um sie zu spielen, musst du diese Kosten bezahlen (Mena erschöpfen?).
*   *Detail-Regeln hierzu noch finalisieren.*

## Kampfmechanik
Der Kern des Spiels ist das Würfelduell.

### Der Angriff
1.  Wähle ein eigenes Biest als **Angreifer**.
2.  Wähle ein Ziel: Ein gegnerisches Biest oder (wenn keine Biester da sind) den gegnerischen Beschwörer.

### Die Berechnung
Beide Spieler würfeln gleichzeitig ihren Würfelpool (definiert durch das Set: 1d6, 2d6 oder 4d6).

1.  **Angriffswert (A)** = Summe der Würfel des Angreifers + Boni (durch Karten).
2.  **Verteidigungswert (V)** = Summe der Würfel des Verteidigers + Boni (durch Karten).
3.  **Schaden** = A - V.
    *   Ist V größer oder gleich A, ist der Schaden 0. (Keine negativen Zahlen).

### Schadensverteilung
*   **Ziel war ein Biest:** Schaden wird von den HP des Biests abgezogen. Sinkt HP auf 0, kommt das Biest auf den Ablagestapel.
    *   *Optional:* Überschüssiger Schaden geht auf den Beschwörer ("Durchschlag").
*   **Ziel war Beschwörer:** Schaden wird direkt von den Beschwörer-HP abgezogen.

---

## Varianten

### "Kind-Modus" (Leicht)
Für den absoluten Einstieg:
*   **Kein Überschuss-Schaden:** Wenn ein Biest besiegt wird, verfällt der Restschaden.
*   **Maximal 1 Biest:** Jeder Spieler darf nur genau ein Biest gleichzeitig haben. Erst wenn es besiegt ist, darf ein neues gespielt werden.
*   **Offene Handkarten:** Spieler helfen sich gegenseitig beim Lesen und Rechnen.

## TODO / Offene Fragen
- Wie viele Karten darf man pro Runde spielen? (Vorschlag: 1 Biest + beliebig viele Zauber/Items, oder begrenzte "Energie"?)
- Gibt es Ressourcenkosten für Karten? (Aktuelle Annahme: Nein, um Rechnen einfach zu halten. Limitierung nur durch Handkarten).
- Verteidigt der Beschwörer auch mit Würfeln, wenn er direkt angegriffen wird? (Aktuelle Annahme: Ja, er wehrt sich).
