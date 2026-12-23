# Pic Optimizer -- Benutzeranleitung

## Inhaltsverzeichnis

- [1. Ueberblick](#1-ueberblick)
- [2. Systemvoraussetzungen](#2-systemvoraussetzungen)
- [3. Starten der Anwendung](#3-starten-der-anwendung)
- [4. Ordnerauswahl](#4-ordnerauswahl)
- [5. Galerie](#5-galerie)
- [6. Bild-Editor](#6-bild-editor)
  - [6.1 Bewegen (Drehen und Spiegeln)](#61-bewegen-drehen-und-spiegeln)
  - [6.2 Zuschneiden](#62-zuschneiden)
  - [6.3 Freistellen (Hintergrund entfernen)](#63-freistellen-hintergrund-entfernen)
  - [6.4 Hintergrund bearbeiten](#64-hintergrund-bearbeiten)
  - [6.5 Entzerren](#65-entzerren)
  - [6.6 Anpassen (Farb- und Tonwertkorrektur)](#66-anpassen-farb--und-tonwertkorrektur)
  - [6.7 Zeichnen](#67-zeichnen)
  - [6.8 Retusche](#68-retusche)
  - [6.9 Text](#69-text)
  - [6.10 Bildgroesse aendern](#610-bildgroesse-aendern)
  - [6.11 Bildinfos (EXIF)](#611-bildinfos-exif)
- [7. Video-Editor](#7-video-editor)
- [8. Speichern und Sichern](#8-speichern-und-sichern)
- [9. Tastenkuerzel](#9-tastenkuerzel)
- [10. Tipps und Fehlerbehebung](#10-tipps-und-fehlerbehebung)
- [11. Schlagwortverzeichnis](#11-schlagwortverzeichnis)

---

## 1. Ueberblick

Der **Pic Optimizer** ist eine Desktop-Anwendung zur Bild- und Videobearbeitung, entwickelt mit Python und PyQt6. Die App bietet eine intuitive Benutzeroberflaeche mit drei Hauptbereichen:

1. **Ordnerauswahl** -- Waehlen Sie den Ordner mit Ihren Medien aus.
2. **Galerie** -- Uebersichtliche Thumbnail-Ansicht aller Bilder und Videos im Ordner.
3. **Editor** -- Umfangreiche Bearbeitungswerkzeuge fuer Bilder und Videos.

**Unterstuetzte Bildformate:**
- JPEG (.jpg, .jpeg)
- PNG (.png)
- RAW-Formate (.cr2, .nef, .arw, .dng u. a.)
- HEIC / HEIF (.heic, .heif)
- TIFF (.tif, .tiff)
- BMP (.bmp)
- WebP (.webp)

**Unterstuetzte Videoformate:**
- MP4 (.mp4)
- MOV (.mov)
- AVI (.avi)
- MKV (.mkv)
- und weitere gaengige Formate

<!-- SCREENSHOT: Hauptfenster-Uebersicht mit den drei Bereichen -->

---

## 2. Systemvoraussetzungen

| Anforderung | Mindestens |
|---|---|
| Betriebssystem | Windows 10 oder Windows 11 |
| Python | 3.10 oder hoeher |
| FFmpeg | Muss installiert und im PATH sein (fuer Video-Funktionen) |
| Arbeitsspeicher | 4 GB RAM (8 GB empfohlen) |
| Festplatte | ca. 500 MB fuer die App und Abhaengigkeiten |

**Wichtige Python-Pakete** (werden automatisch mit `pip install -r requirements.txt` installiert):
- PyQt6 -- Benutzeroberflaeche
- Pillow -- Bildverarbeitung
- rawpy -- RAW-Formate
- pillow-heif -- HEIC/HEIF-Unterstuetzung
- rembg -- KI-Hintergrundentfernung
- opencv-python -- Bildverarbeitung und Entzerrung
- numpy -- Numerische Berechnungen
- shapely -- Geometrische Operationen
- python-docx -- Export der Anleitung als Word-Dokument

---

## 3. Starten der Anwendung

Es gibt zwei Moeglichkeiten, den Pic Optimizer zu starten:

### Variante 1: VBS-Starter (empfohlen)
Doppelklicken Sie auf die Datei **Optimizer.vbs** im Projektordner. Dieser Starter oeffnet die Anwendung direkt, ohne dass ein Konsolenfenster erscheint.

### Variante 2: Python-Aufruf
Oeffnen Sie ein Terminal im Projektverzeichnis und fuehren Sie aus:
```
python main.py
```
oder mit der virtuellen Umgebung:
```
.venv\Scripts\python.exe main.py
```

Nach dem Start erscheint die **Ordnerauswahl**.

<!-- SCREENSHOT: Startbildschirm mit Ordnerauswahl -->

---

## 4. Ordnerauswahl

Die Ordnerauswahl ist der erste Bildschirm, den Sie nach dem Start sehen. Hier bestimmen Sie, welcher Ordner mit Bildern und Videos geladen werden soll.

### Letzten Ordner oeffnen
Wenn Sie die App nicht zum ersten Mal starten, zeigt der Startbildschirm den **zuletzt verwendeten Ordner** an. Klicken Sie auf den gruenen Button, um diesen Ordner direkt wieder zu oeffnen. Das spart Zeit, wenn Sie immer im selben Ordner arbeiten.

### Anderen Ordner auswaehlen
Klicken Sie auf den blauen Button **"Anderen Ordner auswaehlen"**, um einen beliebigen Ordner auf Ihrer Festplatte auszuwaehlen. Es oeffnet sich der Windows-Ordner-Dialog. Navigieren Sie zum gewuenschten Ordner und klicken Sie auf **"Ordner auswaehlen"**.

> **Tipp:** Navigieren Sie in den Zielordner hinein und klicken Sie dann auf "Ordner auswaehlen" -- auch wenn der Ordner nur Bilder und keine Unterordner enthaelt.

### Hilfe-Button
Ueber den Button **"? Anleitung"** am unteren Rand koennen Sie jederzeit diese Benutzeranleitung aufrufen.

<!-- SCREENSHOT: Ordnerauswahl-Bildschirm mit letztem Ordner und Auswahlbutton -->

---

## 5. Galerie

Nach der Ordnerauswahl werden alle unterstuetzten Bilder und Videos als **Thumbnails** (Vorschaubilder) in einem Raster dargestellt.

### Thumbnail-Raster
Jedes Thumbnail zeigt eine verkleinerte Vorschau des Bildes oder Videos. Unter jedem Thumbnail steht der Dateiname oder das Aufnahmedatum (je nach Einstellung).

### EXIF-Datum-Anzeige
Klicken Sie auf den Button **"Datum anzeigen"** in der Kopfzeile, um zwischen der Anzeige des Dateinamens und des EXIF-Aufnahmedatums unter den Thumbnails umzuschalten. Das Aufnahmedatum wird aus den EXIF-Metadaten ausgelesen, sofern vorhanden.

### Sortierung
Ueber den **Sortier-Button** ("Name" / "Datum") in der Kopfzeile koennen Sie die Reihenfolge der Anzeige umschalten:
- **Nach Name** -- Alphabetische Sortierung nach Dateiname.
- **Nach Datum** -- Chronologische Sortierung nach Aufnahmedatum.

### Navigation
- **Doppelklick** auf ein Thumbnail oeffnet das Bild oder Video im entsprechenden Editor.
- **Einfacher Klick** waehlt ein Bild/Video aus (zum Loeschen oder fuer Kontextmenue).
- **Rechtsklick** oeffnet ein Kontextmenue mit weiteren Optionen (z. B. Eigenschaften anzeigen).
- Die **Entf-Taste** loescht das aktuell ausgewaehlte Bild (nach Rueckfrage).

### Loeschen
Waehlen Sie ein Bild oder Video aus und klicken Sie auf den **"Loeschen"-Button** in der Kopfzeile, oder druecken Sie die **Entf-Taste**. Es erscheint eine Sicherheitsabfrage, bevor die Datei geloescht wird.

### Weitere Buttons in der Kopfzeile
- **Aktualisieren** -- Laedt die Galerie neu (z. B. wenn Sie manuell Dateien hinzugefuegt haben).
- **?** -- Oeffnet diese Benutzeranleitung.
- **X** -- Zurueck zur Ordnerauswahl.

<!-- SCREENSHOT: Galerie mit Thumbnails und Kopfzeile -->

---

## 6. Bild-Editor

Ein Doppelklick auf ein Bild in der Galerie oeffnet den **Bild-Editor**. Der Editor besteht aus:

- **Kopfzeile** -- Dateiname, Rueckgaengig, Speichern, Original wiederherstellen, Loeschen, Navigation.
- **Werkzeugleiste** -- Tabs fuer alle Bearbeitungsfunktionen.
- **Leinwand** -- Das Bild in der Mitte.
- **Seitenleiste** -- Einstellungen und Optionen des aktuell ausgewaehlten Werkzeugs.

Klicken Sie auf einen Tab in der Werkzeugleiste, um das entsprechende Werkzeug zu aktivieren. Die Seitenleiste rechts zeigt dann die zugehoerigen Optionen an. Ein erneuter Klick auf den gleichen Tab schliesst die Seitenleiste wieder.

<!-- SCREENSHOT: Bild-Editor-Uebersicht mit Werkzeugleiste und Seitenleiste -->

### Kopfzeile des Editors

| Button | Funktion |
|---|---|
| **< (Zurueck)** | Zurueck zur Galerie |
| **Rueckgaengig** | Letzte Aenderung rueckgaengig machen (bis zu 30 Schritte) |
| **Speichern** | Bild speichern (ueberschreibt die aktuelle Datei) |
| **Original** | Stellt das unbearbeitete Original wieder her |
| **Loeschen** | Loescht die aktuelle Datei |
| **< / >** | Vorheriges / Naechstes Bild im Ordner |
| **?** | Benutzeranleitung oeffnen |

---

### 6.1 Bewegen (Drehen und Spiegeln)

Das Werkzeug **"Bewegen"** dient zum Drehen und Spiegeln von Bildern.

**Buttons:**
- **90 Grad Uhrzeigersinn** -- Dreht das Bild um 90 Grad im Uhrzeigersinn.
- **90 Grad gegen Uhrzeigersinn** -- Dreht das Bild um 90 Grad gegen den Uhrzeigersinn.
- **Horizontal spiegeln** -- Spiegelt das Bild an der vertikalen Achse (links/rechts tauschen).
- **Vertikal spiegeln** -- Spiegelt das Bild an der horizontalen Achse (oben/unten tauschen).

**Feinrotation:**
Mit dem Schieberegler **"Feinrotation"** koennen Sie das Bild stufenlos um bis zu 45 Grad in beide Richtungen drehen. So laesst sich z. B. ein schiefer Horizont praezise korrigieren.

**Interaktives Drehen:**
Sie koennen das Bild auch direkt auf der Leinwand drehen, indem Sie mit gedrückter Maustaste nach links oder rechts ziehen.

<!-- SCREENSHOT: Bewegen-Panel mit Drehungs- und Spiegelungsoptionen -->

---

### 6.2 Zuschneiden

Das Werkzeug **"Zuschneiden"** bietet vier verschiedene Zuschneideformen:

**Formen:**
- **Kreis** -- Ziehen Sie ein Quadrat auf; der Inhalt wird kreisfoermig zugeschnitten. Alles ausserhalb des Kreises wird transparent.
- **Ellipse** -- Ziehen Sie eine Ellipse auf. Der Bereich ausserhalb wird transparent.
- **Rechteck** -- Ziehen Sie ein Rechteck auf. Dies ist die klassische Zuschneidemethode.
- **Freihand** -- Umfahren Sie den gewuenschten Bereich frei mit der Maus. Alles ausserhalb Ihrer gezeichneten Linie wird transparent.

**Seitenverhaeltnis sperren:**
Bei Rechteck und Ellipse koennen Sie das Seitenverhaeltnis des Bildes sperren, damit der Ausschnitt die gleichen Proportionen wie das Original behaelt.

**Kontur-Offset (nur Freihand):**
Nachdem Sie eine Freihand-Form gezeichnet haben, erscheint ein Schieberegler **"Kontur-Offset"**. Damit koennen Sie die Zuschneidelinie nach aussen (+) oder nach innen (-) verschieben -- nuetzlich, um den Ausschnitt feinzujustieren.

**Anwenden und Zuruecksetzen:**
- Klicken Sie auf **"Anwenden"**, um den Zuschnitt auszufuehren.
- Klicken Sie auf **"Letzten Zuschnitt zuruecksetzen"**, um den letzten Zuschnitt rueckgaengig zu machen.

> **Tipp:** Ziehen Sie den Zuschneidebereich direkt auf dem Bild auf. Die Ecken und Kanten koennen Sie nachtraeglich verschieben, um den Ausschnitt anzupassen.

<!-- SCREENSHOT: Zuschneiden-Panel mit Formauswahl und aufgezogenem Rechteck auf dem Bild -->

---

### 6.3 Freistellen (Hintergrund entfernen)

Das Werkzeug **"Freistellen"** entfernt den Hintergrund eines Bildes und macht ihn transparent. Es gibt drei Methoden:

**KI-Vollautomatik (empfohlen):**
Klicken Sie auf **"KI: Hintergrund automatisch entfernen"**. Die App nutzt die rembg-Bibliothek mit kuenstlicher Intelligenz, um das Hauptobjekt automatisch zu erkennen und freizustellen. Ideal fuer Produktfotos und Portraets.

> **Hinweis:** Beim ersten Aufruf wird das KI-Modell heruntergeladen. Dies kann einige Minuten dauern und erfordert eine Internetverbindung.

**Manuelles Lasso:**
Umfahren Sie das gewuenschte Objekt mit gedrückter Maustaste. Alles innerhalb der gezeichneten Linie bleibt erhalten, alles ausserhalb wird transparent. Lassen Sie die Maustaste los, um den Freisteller anzuwenden.

**Pinsel-Nachbearbeitung:**
Nach dem Freistellen koennen Sie das Ergebnis mit zwei Pinseln verfeinern:
- **Entfernen-Pinsel** (rot) -- Malt ueber Bereiche, die noch entfernt werden sollen.
- **Zurueckholen-Pinsel** (gruen) -- Malt ueber Bereiche, die faelschlicherweise entfernt wurden und wiederhergestellt werden sollen.

Die **Pinselgroesse** laesst sich ueber den Schieberegler einstellen (5-150 Pixel).

<!-- SCREENSHOT: Freistellen-Panel mit KI-Button und Pinsel-Nachbearbeitung -->

---

### 6.4 Hintergrund bearbeiten

Mit dem Werkzeug **"Hintergrund"** koennen Sie den Hintergrund eines Bildes gezielt veraendern, waehrend das Hauptobjekt unberuehrt bleibt.

**Schritt 1 -- Hintergrund festlegen:**
- **KI: Hintergrund erkennen** -- Die KI erkennt automatisch den Hintergrund.
- **Objekt im Bild markieren** -- Markieren Sie manuell einen Bereich, der als Vordergrund gelten soll. Alles andere wird als Hintergrund behandelt.

**Schritt 2 -- Hintergrund bearbeiten:**
Sobald der Hintergrund erkannt wurde, stehen drei Regler zur Verfuegung:
- **Helligkeit** (-100 bis +100) -- Macht den Hintergrund heller oder dunkler.
- **Unschaerfe** (0 bis 100) -- Verschwimmt den Hintergrund (Bokeh-Effekt).
- **Schaerfentiefe** (0 bis 100) -- Simuliert eine natuerliche Schaerfentiefe, bei der der Hintergrund sanft unscharf wird.

> **Tipp:** Kombinieren Sie Unschaerfe und leichte Abdunklung fuer einen professionellen Portrait-Look.

<!-- SCREENSHOT: Hintergrund-Panel mit erkanntem Hintergrund und Reglern -->

---

### 6.5 Entzerren

Das Werkzeug **"Entzerren"** korrigiert verschiedene optische Verzerrungen und Perspektivfehler.

#### Objektivverzerrung (Tonnen-/Kissenverzerrung)
Korrigiert die typische Verzerrung von Weitwinkelobjektiven:
- **Staerke** (-100 bis +100) -- Negative Werte korrigieren Tonnenverzerrung (gewoelbte Linien), positive Werte korrigieren Kissenverzerrung (eingewoelbte Linien).
- **Mittelpunkt X/Y** -- Verschiebt den Mittelpunkt der Korrektur.
- **Mittelpunkt im Bild anklicken** -- Aktiviert einen Modus, in dem Sie den Mittelpunkt direkt im Bild anklicken koennen.
- **Schnellvorschau** -- Bei aktivierter Option wird waehrend des Schieberegler-Ziehens eine reduzierte Aufloesung verwendet fuer flüssigere Vorschau.

#### 3D-Perspektive (stuerzende Linien / Keystoning)
Dreht das Bild dreidimensional um die Mittelachse:
- **Oben / Unten** -- Korrigiert stuerzende Linien in der Vertikalen (z. B. bei Gebaeude-Fotos von unten).
- **Links / Rechts** -- Korrigiert perspektivische Verzerrung in der Horizontalen.

#### 4-Punkt-Entzerrung (fuer Dokumente)
Ideal fuer schraeg fotografierte Dokumente, Whiteboards oder Schilder:
1. Klicken Sie auf **"4 Punkte setzen"**.
2. Klicken Sie die vier Ecken des zu entzerrenden Bereichs im Bild an.
3. Klicken Sie auf **"Anwenden"**, um das Bild zu entzerren.
4. **"Zuruecksetzen"** verwirft die gesetzten Punkte.

#### Horizont automatisch ausrichten
Klicken Sie auf **"Automatisch ausrichten"**, und die App erkennt den Horizont im Bild und richtet ihn gerade aus.

#### Chromatische Aberration korrigieren
Korrigiert Farbsaeume an kontrastreichen Kanten:
- **Staerke** (-50 bis +50) -- Verschiebt die Farbkanaele, um chromatische Aberration auszugleichen.

#### Vignettierung entfernen
Entfernt die typische Abdunklung in den Bildecken:
- **Staerke** (0 bis 100) -- Hellt die Ecken und Raender proportional auf.

<!-- SCREENSHOT: Entzerren-Panel mit Objektivkorrektur-Reglern und 4-Punkt-Modus -->

---

### 6.6 Anpassen (Farb- und Tonwertkorrektur)

Das Werkzeug **"Anpassen"** bietet umfangreiche Moeglichkeiten zur Farb- und Tonwertkorrektur.

**Histogramm:**
Oben in der Seitenleiste wird ein **RGB-Histogramm** angezeigt, das die Helligkeitsverteilung fuer Rot, Gruen und Blau darstellt. Es aktualisiert sich in Echtzeit waehrend Sie die Regler veraendern.

**9 Einstellungsregler:**

| Regler | Bereich | Beschreibung |
|---|---|---|
| **Helligkeit** | 1-200 | Macht das Bild insgesamt heller oder dunkler (100 = neutral) |
| **Kontrast** | 1-200 | Erhoeht oder verringert den Unterschied zwischen hellen und dunklen Bereichen (100 = neutral) |
| **Saettigung** | 0-200 | Steuert die Farbintensitaet. 0 = Schwarzweiss, 100 = neutral, 200 = stark gesaettigt |
| **Schaerfe** | 0-200 | Erhoeht die Kantenschaerfe im Bild (100 = neutral) |
| **Schatten aufhellen** | -100 bis +100 | Hellt dunkle Bildbereiche auf, ohne helle Bereiche zu beeinflussen |
| **Farbton** | -180 bis +180 | Verschiebt den gesamten Farbton (Hue-Rotation) |
| **Waerme** | -100 bis +100 | Negative Werte: kuehler/blaeulicher, positive Werte: waermer/gelblicher |
| **Belichtung** | -200 bis +200 | Simuliert eine Aenderung der Kamera-Belichtung |
| **Schwarzpunkt** | 0-100 | Erhoeht den Mindestwert fuer Schwarz -- hellt die dunkelsten Toene an |

**Interaktives Anpassen:**
Sie koennen den zuletzt berührten Regler auch direkt auf der Leinwand anpassen: Ziehen Sie mit gedrückter Maustaste nach links (verringern) oder rechts (erhoehen).

**KI-Optimierung:**
Klicken Sie auf **"KI-Optimierung"**, um die Regler automatisch auf optimale Werte fuer Ihr Bild einzustellen. Der kleine **"Rueckgaengig"-Button** daneben macht die KI-Aenderung wieder rueckgaengig.

**Alle zuruecksetzen:**
Klicken Sie auf **"Alle zuruecksetzen"**, um saemtliche Regler auf ihre Standardwerte zurueckzusetzen.

> **Tipp:** Jeder Regler hat einen eigenen Reset-Button (Pfeil-Symbol), um einzelne Werte zurueckzusetzen.

<!-- SCREENSHOT: Anpassen-Panel mit Histogramm und Reglern -->

---

### 6.7 Zeichnen

Das Werkzeug **"Zeichnen"** ermoeglicht es, Formen und Linien auf dem Bild zu malen.

**Werkzeuge:**
- **Rechteck** -- Zeichnet ein Rechteck.
- **Ellipse** -- Zeichnet eine Ellipse.
- **Linie** -- Zeichnet eine gerade Linie.
- **Freihand** -- Zeichnet frei mit der Maus (Standard).

**Einstellungen:**
- **Farbe** -- Klicken Sie auf das Farbfeld, um eine Farbe auszuwaehlen (Standard: Rot).
- **Staerke** (1-30) -- Strichbreite in Pixeln.
- **Gefuellt** -- Wenn aktiviert, werden Rechtecke und Ellipsen ausgefuellt statt nur als Umriss gezeichnet.

**Aktionen:**
- **"Letztes rueckgaengig"** -- Entfernt die zuletzt gezeichnete Form.
- **"Alle loeschen"** -- Entfernt saemtliche gezeichneten Formen.

> **Hinweis:** Die Zeichnungen werden erst beim Speichern dauerhaft ins Bild eingebrannt.

<!-- SCREENSHOT: Zeichnen-Panel mit Werkzeugauswahl und gezeichneten Formen auf dem Bild -->

---

### 6.8 Retusche

Das Werkzeug **"Retusche"** bietet drei Methoden zum Reparieren und Korrigieren von Bildbereichen.

#### Klonstempel (Pinsel)
Der Klonstempel malt ueber einen Bereich und ersetzt ihn automatisch mit Pixeln aus der Umgebung (Inpainting).
- **Pinselgroesse** (3-100) -- Groesse des Malpinsels.
- **Inpaint-Radius** (1-20) -- Bestimmt, wie weit die umgebenden Pixel zur Fuellung herangezogen werden.
- Malen Sie einfach ueber den Bereich, der retuschiert werden soll.

#### Rote-Augen-Korrektur
Entfernt den Rote-Augen-Effekt von Blitzlichtfotos:
1. Ziehen Sie ein Rechteck ueber dem roten Auge auf.
2. Die roten Pixel innerhalb des Rechtecks werden automatisch korrigiert.
- **Empfindlichkeit** (30-255) -- Bestimmt, wie stark rote Pixel erkannt werden. Bei zu wenig Korrektur den Wert erhoehen, bei zu viel Korrektur den Wert verringern.

#### Lasso-Fuellung (Content-Aware Fill)
Umfahren Sie einen stoerenden Bildbereich mit der Maus, und die App fuellt ihn mit umgebenden Pixeln:
- Umfahren Sie den Bereich mit gedrückter Maustaste.
- Lassen Sie die Maustaste los -- der Bereich wird automatisch gefuellt.
- **Radius** (1-20) -- Bestimmt die Groesse des Fuellfensters.

**Rueckgaengig:**
Jede Retusche-Aktion kann ueber den **"Rueckgaengig"-Button** im Panel oder den globalen Rueckgaengig-Button rueckgaengig gemacht werden.

<!-- SCREENSHOT: Retusche-Panel mit Klonstempel-Werkzeug aktiv -->

---

### 6.9 Text

Das Werkzeug **"Text"** ermoeglicht es, Beschriftungen und Wasserzeichen auf dem Bild zu platzieren.

**Text hinzufuegen:**
1. Geben Sie Ihren Text in das Eingabefeld ein.
2. Waehlen Sie Schriftart, Groesse und Farbe.
3. Klicken Sie auf **"+ Text hinzufuegen"**.
4. Der Text erscheint auf dem Bild und kann per Drag-and-Drop verschoben werden.

**Einstellungen:**
- **Schriftart** -- Waehlen Sie aus allen installierten System-Schriftarten.
- **Groesse** (8-200) -- Schriftgroesse in Pixeln.
- **Farbe** -- Klicken Sie auf das Farbfeld, um eine Farbe auszuwaehlen (Standard: Weiss).

**Text bearbeiten:**
- Klicken Sie auf einen platzierten Text auf dem Bild, um ihn auszuwaehlen.
- **"Ausgewaehlten aktualisieren"** -- Aendert Schriftart, Groesse, Farbe oder den Text des ausgewaehlten Elements.
- **"Ausgewaehlten loeschen"** -- Entfernt den ausgewaehlten Text.
- Verschieben Sie den Text durch Ziehen mit der Maus.

> **Tipp:** Text eignet sich hervorragend fuer Wasserzeichen, Bildbeschriftungen oder Copyright-Hinweise.

<!-- SCREENSHOT: Text-Panel mit platziertem Text auf einem Bild -->

---

### 6.10 Bildgroesse aendern

Das Werkzeug **"Bildgroesse"** bietet zwei Funktionen: Groesse aendern und Komprimierung.

#### Aufloesung aendern

**Manuelle Eingabe:**
- Geben Sie die gewuenschte **Breite** und **Hoehe** in Pixeln ein.
- **Seitenverhaeltnis sperren** -- Wenn aktiviert (Standard), wird beim Aendern einer Dimension die andere automatisch proportional angepasst.

**Prozent-Skalierung:**
- Geben Sie einen Prozentwert ein (z. B. 50% fuer die halbe Groesse) und klicken Sie auf **"Anwenden"**.

**Schnellauswahl (Voreinstellungen):**
- **Web 1920** -- Setzt die Breite auf 1920 Pixel.
- **HD 1280** -- Setzt die Breite auf 1280 Pixel.
- **Instagram 1080** -- Setzt die Breite auf 1080 Pixel.
- **Thumbnail 800** -- Setzt die Breite auf 800 Pixel.
- **Halbieren** -- Halbiert die aktuelle Groesse.
- **Verdoppeln** -- Verdoppelt die aktuelle Groesse.

**Interpolation:**
Waehlen Sie die Interpolationsmethode:
- **LANCZOS** (Standard) -- Beste Qualitaet, empfohlen fuer Verkleinerungen.
- **BILINEAR** -- Gute Qualitaet, schneller.
- **NEAREST** -- Schnellste Methode, fuer Pixel-Art geeignet.

Klicken Sie auf **"Groesse aendern"**, um die Aenderung anzuwenden. Die geschaetzte Dateigroesse wird unter den Einstellungen angezeigt.

#### Komprimierung

Speichern Sie eine komprimierte Kopie des Bildes:
- **Format** -- JPEG, WebP oder PNG.
- **Qualitaet** (1-100) -- Niedrigere Werte = kleinere Datei, aber weniger Qualitaet.
- **Speichermodus:**
  - **Ueberschreiben** -- Ersetzt die Originaldatei.
  - **Neue Datei** -- Speichert als neue Datei neben dem Original.

Die geschaetzte Dateigroesse wird in Echtzeit angezeigt, waehrend Sie die Qualitaet aendern.

<!-- SCREENSHOT: Bildgroesse-Panel mit Groessen- und Komprimierungseinstellungen -->

---

### 6.11 Bildinfos (EXIF)

Das Werkzeug **"Bildinfos"** zeigt die Metadaten (EXIF-Daten) des aktuellen Bildes an.

**Angezeigte Informationen (sofern vorhanden):**
- Aufloesung (Breite x Hoehe)
- Aufnahmedatum und -uhrzeit
- Kameramodell und Hersteller
- Brennweite
- Blende (f-Zahl)
- Belichtungszeit
- ISO-Wert
- GPS-Koordinaten (wenn vorhanden, wird eine Kartenvorschau angezeigt)

**Histogramm:**
Ein RGB-Histogramm zeigt die Helligkeitsverteilung des Bildes.

**Datum/Uhrzeit aendern:**
Ueber den EXIF-Dialog (erreichbar ueber Rechtsklick in der Galerie auf "Eigenschaften") koennen Sie das Aufnahmedatum und die Uhrzeit des Bildes nachtraeglich aendern. Dies ist nuetzlich, wenn Ihre Kamera falsch eingestellt war.

<!-- SCREENSHOT: Bildinfos-Panel mit EXIF-Metadaten und Histogramm -->

---

## 7. Video-Editor

Ein Doppelklick auf ein **Video** in der Galerie oeffnet den **Video-Editor**. Dieser bietet grundlegende Funktionen zur Videobearbeitung.

### Wiedergabesteuerung
- **Play/Pause** -- Startet oder pausiert die Wiedergabe.
- **Stopp** -- Stoppt die Wiedergabe und springt zum Anfang.
- **Einzelbild vor/zurueck** -- Springt exakt ein Frame vor oder zurueck.
- **Schleife** -- Wiederholt die Wiedergabe endlos.
- **Geschwindigkeit** -- Waehlen Sie die Wiedergabegeschwindigkeit (z. B. 0.5x, 1x, 2x).
- **Stumm/Laut** -- Schaltet den Ton ein oder aus.
- **Lautstaerke** -- Regelt die Lautstaerke.
- **Vollbild** -- Wechselt in den Vollbildmodus.

### Bereichswahl (IN/OUT-Punkte)
Die **Zeitleiste** am unteren Rand zeigt die Miniaturbilder des Videos. Hier koennen Sie einen Bereich auswaehlen:
- **IN-Punkt setzen** -- Legt den Startpunkt des Bereichs fest (aktuelle Wiedergabeposition).
- **OUT-Punkt setzen** -- Legt den Endpunkt des Bereichs fest.
- Alternativ koennen Sie die **IN/OUT-Markierungen** direkt auf der Zeitleiste verschieben.
- Die Zeitcodes koennen auch manuell in die Eingabefelder getippt werden.

### Trimmen
Waehlen Sie einen Bereich mit IN/OUT-Punkten aus und klicken Sie auf **"Trimmen"**. Das Video wird auf den ausgewaehlten Bereich zugeschnitten -- alles davor und danach wird entfernt.

### Segment entfernen
Aktivieren Sie den **"Entfernen"-Modus** und waehlen Sie den Bereich aus, der entfernt werden soll. Beim Trimmen wird dann nur der ausgewaehlte Bereich entfernt, und die restlichen Teile werden zusammengefuegt.

### Zuschneiden (Video-Crop)
Der Video-Editor bietet auch eine **Zuschneide-Funktion**:
1. Klicken Sie auf **"Zuschneiden"** in der Seitenleiste.
2. Ziehen Sie den gewuenschten Bildausschnitt im Video auf.
3. Passen Sie den Ausschnitt ueber die Ecken und Kanten an.
4. Klicken Sie auf **"Anwenden"**, um das Video auf den ausgewaehlten Bereich zuzuschneiden.

### Snapshot extrahieren
Klicken Sie auf **"Snapshot"**, um das aktuelle Einzelbild als PNG-Datei zu speichern. Die Datei wird im selben Ordner wie das Video abgelegt.

### Weitere Funktionen
- **Rueckgaengig** -- Macht die letzte Video-Bearbeitung rueckgaengig.
- **Original wiederherstellen** -- Stellt das unbearbeitete Original-Video wieder her.
- **Loeschen** -- Loescht das aktuelle Video.

<!-- SCREENSHOT: Video-Editor mit Zeitleiste und IN/OUT-Markierungen -->

---

## 8. Speichern und Sichern

### Speichern
Klicken Sie auf den gruenen **"Speichern"-Button** in der Kopfzeile des Editors, um Ihre Aenderungen zu speichern. Das Bild wird an seinem bisherigen Speicherort ueberschrieben.

> **Achtung:** Beim Speichern wird die aktuelle Datei ueberschrieben. Stellen Sie sicher, dass Sie mit dem Ergebnis zufrieden sind, bevor Sie speichern.

### Original wiederherstellen
Klicken Sie auf den orangen **"Original"-Button**, um zum unbearbeiteten Originalbild zurueckzukehren. Dies funktioniert auch nachdem Sie bereits gespeichert haben, da die App automatisch ein Backup anlegt.

### Backup-System (.optimizer_originals)
Beim **ersten Speichern** eines Bildes erstellt die App automatisch eine Kopie der Originaldatei im versteckten Unterordner **.optimizer_originals** innerhalb des aktuellen Bildordners.

Beispiel:
```
Meine_Fotos/
  foto1.jpg                       <-- bearbeitete Version
  .optimizer_originals/
    foto1.jpg                     <-- Originalversion (Backup)
```

Dank dieses Backups koennen Sie jederzeit zum Original zurueckkehren, selbst wenn Sie die App in der Zwischenzeit geschlossen und wieder geoeffnet haben.

### Loeschen
Klicken Sie auf den roten **"Loeschen"-Button**, um die aktuelle Datei unwiderruflich zu loeschen. Es erscheint eine Sicherheitsabfrage. Das zugehoerige Backup im .optimizer_originals-Ordner wird ebenfalls entfernt.

---

## 9. Tastenkuerzel

| Tastenkuerzel | Funktion | Verfuegbar in |
|---|---|---|
| **Pfeil links** / **Pos1** | Vorheriges Bild/Video | Editor, Video-Editor |
| **Pfeil rechts** / **Ende** | Naechstes Bild/Video | Editor, Video-Editor |
| **Entf** | Ausgewaehltes Bild loeschen | Galerie |
| **Leertaste** | Play/Pause | Video-Editor |
| **Maus: Links/Rechts ziehen** | Regler anpassen (Anpassen-Tab) | Bild-Editor |
| **Maus: Links/Rechts ziehen** | Bild drehen (Bewegen-Tab) | Bild-Editor |
| **Mausrad** | Pinselgroesse aendern | Retusche, Freistellen |

---

## 10. Tipps und Fehlerbehebung

### Allgemeine Tipps
- **Reihenfolge der Bearbeitung:** Beginnen Sie mit Entzerren und Zuschneiden, dann Farbanpassung, dann Retusche und Text. So erzielen Sie die besten Ergebnisse.
- **Rueckgaengig nutzen:** Die App speichert bis zu 30 Bearbeitungsschritte. Nutzen Sie die Rueckgaengig-Funktion grosszuegig.
- **Feinrotation vor Zuschneiden:** Korrigieren Sie zuerst den Horizont, dann schneiden Sie zu.
- **RAW-Bilder:** RAW-Dateien werden beim Laden automatisch in ein bearbeitbares Format konvertiert. Die Bearbeitung ist dadurch etwas langsamer als bei JPEG.

### Haeufige Probleme

**Problem: KI-Hintergrundentfernung funktioniert nicht**
- Loesung: Stellen Sie sicher, dass eine Internetverbindung besteht (fuer den ersten Modell-Download). Pruefen Sie, ob rembg korrekt installiert ist (`pip install rembg`).

**Problem: Videos werden nicht angezeigt**
- Loesung: Stellen Sie sicher, dass FFmpeg installiert und im Systempfad (PATH) verfuegbar ist. Laden Sie FFmpeg von https://ffmpeg.org herunter und fuegen Sie den bin-Ordner zum PATH hinzu.

**Problem: HEIC-Bilder werden nicht geladen**
- Loesung: Pruefen Sie, ob pillow-heif installiert ist (`pip install pillow-heif`).

**Problem: Die App startet nicht ueber Optimizer.vbs**
- Loesung: Stellen Sie sicher, dass sich der .venv-Ordner im Projektverzeichnis befindet und Python dort installiert ist. Alternativ starten Sie die App direkt mit `python main.py`.

**Problem: Bilder sehen nach dem Speichern anders aus**
- Loesung: JPEG-Bilder werden mit einer Standardqualitaet gespeichert. Fuer volle Kontrolle ueber die Qualitaet verwenden Sie die Komprimierungsfunktion im Tab "Bildgroesse".

**Problem: Video-Trimmen verursacht Audio/Video-Desync**
- Loesung: Dies ist ein bekanntes Problem bei bestimmten Videoformaten. Versuchen Sie, das Video zuvor in ein MP4-Format mit H.264/AAC-Codec zu konvertieren.

---

## 11. Schlagwortverzeichnis

| Begriff | Beschreibung | Siehe Abschnitt |
|---|---|---|
| **4-Punkt-Entzerrung** | Perspektivkorrektur durch Markierung der vier Ecken | 6.5 |
| **Anpassen** | Farb- und Tonwertkorrektur mit Reglern | 6.6 |
| **Backup** | Automatische Sicherungskopie im .optimizer_originals-Ordner | 8 |
| **Belichtung** | Simulierte Belichtungsaenderung | 6.6 |
| **Bewegen** | Drehen und Spiegeln von Bildern | 6.1 |
| **Chromatische Aberration** | Farbsaeume an Kanten korrigieren | 6.5 |
| **Entzerren** | Korrektur optischer Verzerrungen | 6.5 |
| **EXIF** | Metadaten in Bilddateien (Kamera, Datum etc.) | 6.11 |
| **Feinrotation** | Stufenlose Drehung bis 45 Grad | 6.1 |
| **Freistellen** | Hintergrund entfernen / transparent machen | 6.3 |
| **Freihand** | Freies Zeichnen oder Zuschneiden mit der Maus | 6.2, 6.7 |
| **Galerie** | Thumbnail-Uebersicht aller Medien | 5 |
| **Hintergrund** | Hintergrund bearbeiten (Unschaerfe, Helligkeit) | 6.4 |
| **Histogramm** | Grafische Darstellung der Helligkeitsverteilung | 6.6, 6.11 |
| **IN/OUT-Punkte** | Start- und Endpunkt fuer Video-Trimmen | 7 |
| **Inpainting** | Automatisches Fuellen von Bildbereichen | 6.8 |
| **Interpolation** | Methode zur Berechnung neuer Pixel bei Groessenaenderung | 6.10 |
| **KI-Optimierung** | Automatische Bildverbesserung per kuenstlicher Intelligenz | 6.6 |
| **Klonstempel** | Retusche-Werkzeug zum Ausbessern von Bildbereichen | 6.8 |
| **Komprimierung** | Dateigroesse durch Qualitaetsreduktion verringern | 6.10 |
| **Kontur-Offset** | Verschiebung der Freihand-Zuschneidelinie | 6.2 |
| **Lasso** | Werkzeug zum manuellen Freistellen | 6.3 |
| **Lasso-Fuellung** | Content-Aware Fill zum Entfernen von Objekten | 6.8 |
| **Objektivkorrektur** | Korrektur von Tonnen-/Kissenverzerrung | 6.5 |
| **Perspektive** | 3D-Perspektivkorrektur (stuerzende Linien) | 6.5 |
| **Retusche** | Bildfehler reparieren und korrigieren | 6.8 |
| **Rote-Augen-Korrektur** | Entfernt den Rote-Augen-Effekt | 6.8 |
| **Rueckgaengig** | Letzte Aenderung widerrufen (bis zu 30 Schritte) | 6 |
| **Schaerfentiefe** | Simulierter Tiefenschaerfe-Effekt | 6.4 |
| **Schwarzpunkt** | Aufhellung der dunkelsten Bildtoene | 6.6 |
| **Seitenverhaeltnis** | Proportionen des Bildes (z. B. 16:9, 4:3) | 6.2, 6.10 |
| **Snapshot** | Einzelbild aus Video als PNG speichern | 7 |
| **Speichern** | Bild an seinem Speicherort ueberschreiben | 8 |
| **Text** | Beschriftungen und Wasserzeichen hinzufuegen | 6.9 |
| **Thumbnails** | Kleine Vorschaubilder in der Galerie | 5 |
| **Trimmen** | Video auf einen Bereich zuschneiden | 7 |
| **Vignettierung** | Abdunklung in den Bildecken korrigieren | 6.5 |
| **Zeichnen** | Formen und Linien auf dem Bild malen | 6.7 |
| **Zuschneiden** | Bild auf einen Ausschnitt verkleinern | 6.2 |

---

*Diese Anleitung beschreibt den Pic Optimizer in der aktuellen Version. Fuer Fragen oder Probleme pruefen Sie bitte den Abschnitt "Tipps und Fehlerbehebung".*
