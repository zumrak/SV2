# Laborbericht – Bearbeitungsstatus

Stand: 17.12.2026

## Statuslegende
- ERLEDIGT: theoretisch/sachlich vollständig belegbar
- ZU ÜBERPRÜFEN: vorhandene Daten widersprüchlich oder mit Faktor-/Zuordnungsprüfung erforderlich
- SCREENSHOT FEHLT: Ergebnis vorhanden, aber Abbildung fehlt
- MESSUNG FEHLT: experimenteller Messwert oder Durchführung fehlt
- IN BEARBEITUNG: teilweise bearbeitet
- OFFEN: nicht begonnen

## LP01 – Falstad
| Aufgabe | Beschreibung / Bewertungspunkte | Theorie | Simulation | Messung | Screenshot | Auswertung | Dateien | Status | Fehlendes |
|---|---|---:|---:|---:|---:|---:|---|---|---|
| 1.1 | Spannung unbelastet, Rechenweg | ja | ja | n/a | ja | ja | 1a.png; LP01_Aufgabe_01_unbelastet.png | ZU ÜBERPRÜFEN | Zuordnung des vorhandenen Screenshots bestätigen |
| 1.2 | Spannung belastet | ja | ja | n/a | ja | ja | 1b.png; 1b.2.png; Kopien LP01 | ZU ÜBERPRÜFEN | Anzeigewert und Knotenauswertung prüfen |
| 1.3 | Last-Slider, Leistungsmaximum | ja | nein | n/a | nein | ja | – | MESSUNG FEHLT | Falstad-Slider-/Leistungsplot |
| 1.4 | Ersatzspannungsquelle, Innenwiderstand | ja | nein | n/a | nein | ja | – | MESSUNG FEHLT | Ersatzschaltung/Plot |
| 2.1 | Hochohmiger Spannungsteiler | ja | nein | n/a | nein | ja | – | MESSUNG FEHLT | Virtuelles Messgerät, Screenshot |
| 2.2 | Voltmeterinnenwiderstand bei 1 % Fehler | ja | n/a | n/a | n/a | ja | – | ERLEDIGT | kein Screenshot erforderlich |
| 3.1 | RC-Zeitkonstante/Ladung | ja | nein | n/a | nein | ja | – | MESSUNG FEHLT | Lade-/Entladeplot |
| 3.2 | Spannungsänderung | ja | nein | n/a | nein | ja | – | MESSUNG FEHLT | Screenshot |
| 3.3 | Grenzfrequenz Analog Filter Applet | ja | nein | n/a | nein | ja | – | MESSUNG FEHLT | Afilter-Plot/Cursor |
| 4.1 | RC-Zeitkonstante ursprüngliche Schaltung | ja | nein | n/a | nein | ja | – | MESSUNG FEHLT | Screenshot |
| 4.2 | Ersatzschaltung | ja | nein | n/a | nein | ja | – | MESSUNG FEHLT | Ersatzschaltung/Screenshot |
| 4.3 | Zeitkonstantenvergleich | ja | nein | n/a | nein | ja | – | MESSUNG FEHLT | Gegenüberstellung beider Plots |

## LP02 – LTspice
| Aufgabe | Beschreibung | Theorie | Simulation | Messung | Screenshot | Auswertung | Dateien | Status | Fehlendes |
|---|---|---:|---:|---:|---:|---:|---|---|---|
| 1.1 | DC-op-point | ja | ja | n/a | nein | ja | LP02_A1_DC.asc, LP02_A1_OP.cir | SCREENSHOT FEHLT | Text-Output und Screenshot |
| 1.2 | Zeitkonstante, transienter Strom/Spannung | ja | ja | n/a | nein | ja | LP02_A1_Tran.cir | SCREENSHOT FEHLT | Plot |
| 1.3 | DC-/Transientenvergleich | ja | ja | n/a | nein | ja | OP/Tran | ZU ÜBERPRÜFEN | Vergleich mit realem Output |
| 1.4 | 63,2 %, Induktivität | ja | ja | n/a | nein | ja | – | SCREENSHOT FEHLT | Cursor und benutzerdefinierte Pegellinie |
| 1.5 | V(VL)/d(I(L1)) | ja | ja | n/a | nein | ja | – | SCREENSHOT FEHLT | LTspice-Funktion und Ergebnis |
| 1.6 | Export/Python-Plot | ja | ja | n/a | nein | ja | LP02_Export.py | SCREENSHOT FEHLT | Exporttext und Plot |
| 2.1–2 | DC-Sweep, Uin/Uout/Ströme/Leistung | ja | ja | n/a | nein | ja | Zener .cir, LP02_Zener.py | ZU ÜBERPRÜFEN | LTspice-Screenshots und echte Logdateien |
| 2.3 | Widerstands-Bauformen | ja | n/a | n/a | n/a | ja | – | ZU ÜBERPRÜFEN | Verlustleistungswerte aus LTspice-Log |
| 2.4 | Umin 5,6 V | ja | ja | n/a | nein | ja | Zener_5_6V.cir | ZU ÜBERPRÜFEN | .log-Datei/Screenshot |
| 2.5 | 4,7-V-Modell vs. 5,6 V | ja | ja (Python-Näherung) | n/a | nein | ja | Zener_4_7V.cir | ZU ÜBERPRÜFEN | echte LTspice-Logausgabe 4,7 V |
| 3 | RC-AC/Bode/Grenzfrequenz | ja | ja | n/a | nein | ja | LP02_A3_RC.cir | SCREENSHOT FEHLT | Cursor-Bodeplot |
| 4.1 | Resonanzfrequenz | ja | n/a | n/a | n/a | ja | .cir-Dateien | ERLEDIGT |
| 4.2 | AC-Strom/Bode/Impedanzminimum | ja | ja | n/a | nein | ja | LP02_A4_AC.cir | SCREENSHOT FEHLT | Plot |
| 4.3 | R-Variable | ja | ja | n/a | nein | ja | LP02_A4_Param.cir | SCREENSHOT FEHLT | Plot |
| 4.4 | R-Sweep | ja | ja | n/a | nein | ja | LP02_A4_Step.cir | SCREENSHOT FEHLT | Plot/Farbzuordnung |
| 4.5 | Transiente/Phasenversatz | ja | ja | n/a | nein | ja | LP02_A4_Tran.cir | SCREENSHOT FEHLT | Plot und Phasenmessung |

## LP03 – Oszilloskop
| Aufgabe | Beschreibung | Theorie | Simulation | Messung | Screenshot | Auswertung | Dateien | Status | Fehlendes |
|---|---|---:|---:|---:|---:|---:|---|---|---|
| 1.1–1.4 | Tastkopfkompensation | ja | n/a | ja | ja | ja | 01a–01d | ZU ÜBERPRÜFEN | Faktor- und Sondenabgleich prüfen; unter/über korrekt ersetzen |
| 2.1–2.4 | Kanal-Sollbelegung | ja | n/a | ja | ja | ja | 02a–02d | ZU ÜBERPRÜFEN | CH2-Skala und tatsächliche Triggerbeobachtung prüfen |
| 2.5–2.8 | Trigger, Single, Run/Stop, Positionsknopf | ja | n/a | teilw. | ja | ja | 02a–02d | ZU ÜBERPRÜFEN | High-Pegel 4 V und kurze Abklemmoperation bestätigen |
| 3.1 | Rasterabschätzung | ja | n/a | ja | ja | ja | 02a, 03a–03c | ZU ÜBERPRÜFEN | Raster-/Kanalzuordnung abschließend bestätigen |
| 3.2 | CH2-Cursor, Spitzen-Spitze | ja | n/a | ja | ja | ja | 03a/03b | ZU ÜBERPRÜFEN | 375 mV nicht bestätigt; Faktor/CH2 prüfen |
| 3.3 | CH1-Cursor, Periode | ja | n/a | ja | ja | ja | 03c | ZU ÜBERPRÜFEN | 1,02 ms nur früherer Wert, kein Screenshot |
| 4.1 | Netzteilrechnen | ja | n/a | nein | nein | ja | – | MESSUNG FEHLT | tatsächliche Netzteilwerte |
| 4.2–4.3 | 10 mA, Erwärmung, maximale Leistung | ja | n/a | nein | nein | ja | – | MESSUNG FEHLT | Laboraufnahmen/Audio |
| 5.1 | Generator f/V | ja | n/a | ja | ja | ja | 05a/05b | ZU ÜBERPRÜFEN | tatsächlicher Generator-Ausgang und CH-Skalierung |
| 5.2 | Einzelmessung R2/C1 | ja | n/a | teilw. | ja | ja | 05a/05b/05c | ZU ÜBERPRÜFEN | exakte Messpunkte und Massebezug |
| 5.3 | gleichzeitige Darstellung/Phase | ja | n/a | ja | ja | ja | 05c | ZU ÜBERPRÜFEN | Mathekanal-Zuordnung und echte Zeitdifferenz |
| 5.4 | Leistungsplot | ja | n/a | nein | nein | ja | – | SCREENSHOT FEHLT | Leistungsplot fehlt |
| 6.1–6.2 | Tastkopfersatzbild | ja | n/a | ja | nein | ja | – | ZU ÜBERPRÜFEN | Kompensationstest und Cs-Einheit prüfen |

## LP04 – AnalogBasics
| Aufgabe | Beschreibung | Theorie | Simulation | Messung | Screenshot | Auswertung | Dateien | Status | Fehlendes |
|---|---|---:|---:|---:|---:|---:|---|---|---|
| 1.1 | Einschalten/Ausschalten | ja | nein | nein | nein | ja | – | MESSUNG FEHLT | beide Oszi-Plot, Prellen |
| 1.2 | Filterwirkung/Roll-Modus | ja | nein | nein | nein | ja | – | MESSUNG FEHLT | beobachtete Filterwirkung |
| 2.1 | RC-Grenzfrequenz | ja | ja | nein | nein | ja | LP04_filter.py; LP04_AC.csv | MESSUNG FEHLT | Labormessung |
| 2.2 | Messreihe | ja | ja | nein | nein | ja | LP04_Vorlage.csv | MESSUNG FEHLT | Eingang/Ausgang/Phase bei allen Punkten |
| 2.3 | komplexer Spannungsteiler bei 5 kHz | ja | ja | nein | nein | ja | LP04_AC.csv | MESSUNG FEHLT | Messwert/Abweichung |
| 3.1 | RL-Grenzfrequenz/Filtertyp | ja | ja | nein | nein | ja | LP04_filter.py | MESSUNG FEHLT | Labormessung |
| 3.2 | Messreihe 1,5,10,50,100 kHz | ja | ja | nein | nein | ja | LP04_Vorlage.csv | MESSUNG FEHLT | 5 Messpunkte |
| 3.3 | doppelt-logarithmischer Verlauf | ja | ja | nein | nein | ja | LP04_RL.pdf | MESSUNG FEHLT | Messkurven und echte Screenshot-Uploads |
| 3.4 | Vergleich bei 75 kHz | ja | ja | nein | nein | ja | LP04_AC.csv | MESSUNG FEHLT | Messwert/Auswertung |

## Weitere fehlende Unterlagen
- Word-Bericht wurde im sichtbaren Projektordner nicht gefunden.
- Keine LTspice-/Falstad-Originalmessdaten oder -Logs außer den bereitgestellten .cir/.asc-Dateien gefunden.
- Keine Audioaufnahme gefunden.
- Keine Fotos von Laboraufbauten gefunden.
- Keine Bewertungskriterien in separaten Dateien neben den Original-PDFs gefunden.
