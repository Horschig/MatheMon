# Art Pipeline

Automatisierte Generierung von Karten-Assets mit ComfyUI und Templates.

## Stilvorgaben
*   **Stil:** "Flat cartoon", "Vector art style", "Vibrant colors".
*   **Kinderfreundlich:** Keine gruseligen Monster, keine Waffen (eher magische Effekte oder lustige Gegenstände).
*   **Hintergründe:** Einfach, nicht zu detailliert, damit der Text lesbar bleibt (falls Text im Bild steht) oder das Motiv klar erkennbar ist.

Zusatzregel für **Biester**:
*   **Kuscheltiere:** süß, weich, freundlich; ein bisschen frech/grimmig ist ok, aber **nicht scary**.

## Templates
Wir brauchen 3 Grundlayouts (Overlays):
1.  **TPL_PLUS (PLUS / Hellblau):** Dynamisch, freundlich. Placeholder für Plus-Icon.
2.  **TPL_MINUS (MINUS / Pink-Violett):** Rund/Schützend. Placeholder für Minus-Icon.
3.  **TPL_NEUTRAL (NEUTRAL / Grau):** Neutral/Stein. Placeholder für Tool-Icon.

## ComfyUI Integration

Der Workflow wird über eine JSON-Job-Datei gesteuert, die an den ComfyUI-Server gesendet wird.

### Job Format
```json
{
  "output_filename": "core_b_01_feuerwicht.png",
  "prompt": "cute fire imp, cartoon style, red color connection, smiling, fantasy creature",
  "negative_prompt": "scary, dark, realistic, photo, 3d render, complex details",
  "width": 512,
  "height": 512,
  "template_overlay": "assets/templates/TPL_PLUS.png" 
}
```

### Prozess
1.  Die Daten aus `cards.json` werden gelesen.
2.  Für jede Karte wird ein JSON-Job erstellt.
3.  Der ComfyUI Server generiert das Bild.
4.  (Optional) Ein Python-Skript setzt Text und Werte (HP, Name) auf das generierte Bild ("Card Compositing").

## TODO / Offene Fragen
- Sollen wir Text direkt im ComfyUI generieren lassen? (Nein, unzuverlässig. Besser Compositing danach).
- Wo speichern wir die Schriftarten? (Assets/Fonts).
