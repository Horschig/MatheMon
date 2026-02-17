# Datenmodell Karten

Wir verwenden ein striktes JSON-Schema für alle Karten, um Balancing und Export zu automatisieren.

## Felder Definition

| Feld | Typ | Beschreibung | Einschränkung |
| :--- | :--- | :--- | :--- |
| `id` | string | Eindeutige ID (z.B. `core_001_firebeast`) | muss unique sein |
| `name_de` | string | Anzeigename der Karte | Kinderfreundlich, kurz |
| `set_id` | enum | Zu welchem Set gehört die Karte? | `CORE`, `EXP1`, `EXP2` |
| `element` | enum | Fraktion/Farbe | `PLUS` (rot), `MINUS` (blau), `NEUTRAL` (grau) |
| `card_type` | enum | Typ der Karte | `BEAST`, `SPELL`, `ITEM`, `MANA` |
| `cost` | int | Kosten, um die Karte zu spielen | 0 für Mana-Karten. |
| `beast_hp` | int | Lebenspunkte (nur für Beasts) | Core: 1-3, Exp1: 2-5. `null` für Spells/Items |
| `effect_value` | int | Numerischer Wert des Effekts | Z.B. `1` für "+1 Schaden" |
| `rules_text_de` | string | Regeltext auf der Karte | Max. 1 Satz. Keine komplexen Konditionen. |
| `art_prompt` | string | Prompt für ComfyUI | Beschreibend, Stil-Vorgaben |
| `template_id` | enum | Welches Rahmen-Layout genutzt wird | `TPL_PLUS`, `TPL_MINUS`, `TPL_NEUTRAL` |

## Beispiele (CORE Set)

### 1. Biest (PLUS / Rot)
```json
{
  "id": "core_b_01_feuerwicht",
  "name_de": "Feuerwicht",
  "set_id": "CORE",
  "element": "PLUS",
  "card_type": "BEAST",
  "beast_hp": 2,
  "effect_value": 1,
  "rules_text_de": "Dein Angriffswurf bekommt +1.",
  "art_prompt": "cute plush toy fire imp, soft fabric look, friendly face, small and slightly grumpy but not scary, flat cartoon, vibrant colors",
  "template_id": "TPL_PLUS"
}
```

### 2. Zauber (MINUS / Blau)
```json
{
  "id": "core_s_01_nebel",
  "name_de": "Nebelwand",
  "set_id": "CORE",
  "element": "MINUS",
  "card_type": "SPELL",
  "beast_hp": null,
  "effect_value": 2,
  "rules_text_de": "Reduziere den Schaden dieses Angriffs um 2.",
  "art_prompt": "soft magical mist barrier, friendly sparkles, flat cartoon style, vibrant colors, not scary",
  "template_id": "TPL_MINUS"
}
```

### 3. Gegenstand (NEUTRAL / Grau)
```json
{
  "id": "core_i_01_schild",
  "name_de": "Holzschild",
  "set_id": "CORE",
  "element": "NEUTRAL",
  "card_type": "ITEM",
  "beast_hp": null,
  "effect_value": 1,
  "rules_text_de": "Dein Biest hat +1 Lebenspunkt.",
  "art_prompt": "simple wooden shield, round, cartoon style, grey background",
  "template_id": "TPL_NEUTRAL"
}
```
# 4. Mana (Alle Elemente)
```json
{
  "id": "core_m_01_energie",
  "name_de": "Zahlen-Energie",
  "set_id": "CORE",
  "element": "NEUTRAL",
  "card_type": "MANA",
  "cost": 0,
  "beast_hp": null,
  "effect_value": 1,
  "rules_text_de": "Gibt dir 1 Energie für diese Runde.",
  "art_prompt": "glowing mathematical energy orb, simple geometry, colorful",
  "template_id": "TPL_NEUTRAL"
}
```

##
## Constraints
*   **Max 1 Effekt:** Das Datenmodell unterstützt absichtlich keine Arrays von Effekten.
*   **Zahlenlimits:** Validate-Skripte müssen prüfen, dass `effect_value` nicht das Set-Cap sprengt (z.B. kein +10 Schaden im CORE Set).

## TODO / Offene Fragen
- Brauchen wir ein `cost` Feld (Kosten zum Ausspielen)? Siehe RULES.md Frage.
- Wie modellieren wir "Zieht 1 Karte"? Als speziellen Effect-Enum oder via Text parsing?
