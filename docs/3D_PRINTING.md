# 3D Druck & Physische Komponenten

Das Spiel soll durch haptische Elemente unterstützt werden, um das Rechnen zu visualisieren.

## Komponenten

### 1. Beschwörer-HP-Tracker (Dial)
Eine Drehscheibe, um die eigenen Lebenspunkte festzuhalten.
*   **Anforderung:** Muss Zahlen von 0 bis 24 darstellen können.
*   **Design-Idee:**
    *   Zwei Scheiben übereinander (Fenster-Prinzip).
    *   Untere Scheibe hat Zahlen.
    *   Obere Scheibe hat ein Sichtfenster.
    *   **Rasterung:** Ein Klick-Mechanismus (Print-in-Place oder mit kleiner Nase), damit die Scheibe nicht verrutscht.
*   **Variante für CORE:** Nur Zahlen 0-6 (größere Ziffern, handlicher für kleine Hände).

### 2. Biest-HP-Marker
Da Biester wenig HP haben (1-5), reichen einfachere Lösungen.
*   **Idee A:** Kleine Drehscheiben (Dials) Größe ca. 2cm.
*   **Idee B:** Einfache Token (Herz-Form), die auf die Karte gelegt werden. 1 Herz = 1 HP.
    *   *Empfehlung:* Token sind für Kinder intuitiver ("Ich habe noch 2 Herzen").

### 3. Zahlenstrahl / Punkteleiste (Optional)
Eine Leiste 0-24, auf der man mit einem Clip den aktuellen Wert markiert.
*   **Vorteil:** Visualisiert "Abstand" und Subtraktion sehr gut (lineare Skala).
*   **Nachteil:** Sperrig zu drucken (>20cm). Müsste klappbar oder steckbar sein.

## Druck-Spezifikationen
*   **Material:** PLA / PETG.
*   **Farben:** Mehrfarbigdruck nicht zwingend, aber Zahlen sollten erhaben (embossed) sein, um sie mit Farbe (Pause-at-height oder anmalen) hervorzuheben.
*   **Toleranzen:** 0.2 - 0.3mm Clearance für bewegliche Teile (Dials).

## TODO / Offene Fragen
- Sollen wir .STL Dateien im Repo versionieren oder nur die CAD-Source (OpenSCAD/Fusion)?
- Brauchen wir Würfelschalen, damit die Würfel nicht vom Tisch rollen?
