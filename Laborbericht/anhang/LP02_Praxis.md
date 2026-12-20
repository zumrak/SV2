# LP02 mit LTspice durchführen

Die Reihenfolge folgt den vier Seiten von `LP02-LTSpice.pdf`. Die Vorlagen in [simulationen/LTspice](../simulationen/LTspice) sind vorbereitet, aber auf diesem Rechner nicht mit LTspice ausgeführt. Alle Zahlen unten sind Vergleichswerte. Für den Bericht fehlen eigene Bildschirmbilder, Textausgaben und die zugehörigen Daten. Insgesamt sind 35 Punkte ausgewiesen.

## Dateien und Bedienung

1. In LTspice für Windows die jeweilige Datei mit **File → Open** öffnen. Bei Bedarf die Dateiauswahl auf alle Dateien stellen. Eine `.cir` enthält die Schaltung als Text. Mit **Run** startet die darin angegebene Analyse. Für die in 1.1 geforderte Prüfung mit der Maus gibt es zusätzlich einen Schaltplan im Format `.asc`.
2. Im leeren Kurvenfenster per Rechtsklick **Add Trace** wählen und die genannten Ausdrücke eingeben. Weitere Diagramme über **Add Plot Pane** anlegen. Vor dem Hinzufügen in das gewünschte Diagramm klicken. Schreibweisen der Menüeinträge sind versionsabhängig.
3. Den Namen einer Kurve oben im Plot anklicken, um den Cursor zu aktivieren. Bei zwei Cursorn über das Kontextmenü des Kurvennamens den gewünschten Cursor zuordnen. Achsentitel, Skalierung, Kurvennamen und Cursorwerte müssen im Bild lesbar sein. Bei AC-Analysen die Frequenzachse logarithmisch lassen. Am linken Achsenrand die Amplitudendarstellung prüfen. Für eine explizit doppelt logarithmische Darstellung den Betrag in V bzw. A auf logarithmischer Skala wählen. Bei einer dB-Achse ist die logarithmische Umrechnung bereits enthalten.
4. Über **View → SPICE Error Log** das Protokoll einschließlich der Ergebnisse von `.meas` öffnen. Die jeweils erzeugte Logdatei sofort unter einem eindeutigen Namen archivieren, da ein neuer Lauf sie ersetzen kann.
5. Kopien der Bilder nach `bilder/LP02/`, Logs und Textdateien nach `messdaten/` legen. Name, Modell, Parameter und zugehörigen Plot eindeutig zuordnen. Die Abbildungen und Werte nach Prüfung im Abschnitt [LP02](../kapitel/LP02_LTSpice.tex) ergänzen und STATUS.md fortschreiben.

## 1 – Induktivität (11 Punkte)

### 1.1 Arbeitspunkt (2 Punkte)

- [LP02_A1_DC.asc](../simulationen/LTspice/LP02_A1_DC.asc) öffnen. V1 hat 12 V. Der Pluspol ist `Uin`. R1 mit 22 Ω liegt zwischen `Uin` und `VL`, L1 mit 100 mH zwischen `VL` und Masse. Der Minuspol liegt ebenfalls an Masse. `Rser=0` beschreibt die ideale Spule. [LP02_A1_OP.cir](../simulationen/LTspice/LP02_A1_OP.cir) ist die entsprechende Textschaltung.
- `.op` ausführen. Die Arbeitspunkttabelle als Text sichern und einen Screenshot mit Schaltplan aufnehmen. Im Schaltplan die Maus nacheinander auf R1, L1 und den Knoten VL bewegen. Angezeigte Werte stichprobenartig mit der Tabelle vergleichen und den Vergleich notieren.
- Erwartet werden etwa 545,45 mA in R1 und L1, 0 V an VL sowie ein negatives `I(V1)` für die liefernde Quelle.

### 1.2 und 1.3 Transiente und Vergleich (2 + 1 Punkte)

- [LP02_A1_Tran.cir](../simulationen/LTspice/LP02_A1_Tran.cir) öffnen. Die Quelle `PWL(0 0 1u 12)` fährt in 1 µs von 0 auf 12 V und bleibt dort. Die Startspannung beträgt damit tatsächlich 0 V. Die Flanke ist kurz im Vergleich zu τ = 4,545 ms. Die Anweisung `.tran 0 22.727273m 0 1u` setzt die Gesamtdauer auf 5τ und den maximalen Zeitschritt auf 1 µs.
- `I(L1)` und `V(VL)` übereinander mit gemeinsamer Zeitachse darstellen. Screenshot des gesamten Zeitbereichs sichern. Den Maximalwert mit dem Cursor oder über `Imax` im Log ermitteln.
- Die relative Differenz zu 1.1 als 100 · (I_DC − I_max) / I_DC in Prozent berechnen. Beim idealen Sprung sind nach 5τ noch 0,674 % des Endwerts offen.

### 1.4 Cursor und Bestimmung von L (2 Punkte)

- Im Stromdiagramm über **Add Trace** die horizontale Linie `(1-exp(-1))*12/22` ergänzen. Das sind 0,344793 A. Auf die gemeinsame Achsenskalierung mit dem Strom achten.
- Einen Cursor auf `I(L1)` an den Schnittpunkt setzen. Die Zeit vom Sprung bis zum Schnittpunkt ablesen. Bei der kurzen linearen Rampe ist deren Mitte bei 0,5 µs ein geeigneter Zeitbezug. Die Loggröße `t632` dient nur der Kontrolle.
- Bild mit Linie und Cursor sowie Rechnung L = 22 Ω · Δt sichern. Der ideale Sollwert liegt bei 100 mH.

### 1.5 Eigene Funktion (2 Punkte)

1. Bei aktivem Kurvenfenster **Plot Settings → Edit Plot Defs File** öffnen. Vorhandene Definitionen behalten und diese Zeile einmal hinzufügen.
   ```text
   .func LP02L(x,y) {x/d(y)}
   ```
2. Speichern und die Definitionen neu laden, bei Bedarf das Kurvenfenster neu öffnen. Die Funktion gehört zu den Plotdefinitionen. Im neuen Diagramm unter **Add Trace** `LP02L(V(VL),I(L1))` verwenden. Der direkte Ausdruck zur Kontrolle lautet `V(VL)/d(I(L1))`.
3. In der Vorlage fließt der positive Strom durch L1 von VL nach Masse. Wurde die Spule im eigenen Schaltplan umgekehrt, zuerst die Bezugsrichtung prüfen. Bei umgekehrtem Strombezug `-I(L1)` als zweites Argument verwenden. Keinen Betrag bilden, der einen Vorzeichenfehler verdeckt.
4. Einen Bereich im Anstieg abseits der Schaltflanke wählen. Bei nahezu konstantem Strom wird durch eine sehr kleine Zahl dividiert. Den Zahlenwert in H ablesen und mit 1.4 vergleichen. Bildschirmbild mit Funktionsname und Cursor sichern.

### 1.6 Export und Python (2 Punkte)

1. Im Kurvenfenster **Export Data as Text** wählen. Nur `I(L1)` und `V(VL)` aus einem einzelnen Transientenlauf exportieren, mit Zeit in Sekunden und Tabulator als Trennzeichen. Der Spaltenkopf muss `time`, `I(L1)` und `V(VL)` enthalten. Reihenfolge und Großschreibung sind frei. Die unveränderte Exportdatei als `messdaten/LP02_A1_Export.txt` ablegen.
2. Im Ordner `Laborbericht` mit einem Python-Interpreter mit Matplotlib ausführen.
   ```sh
   python3 python/LP02_Export.py
   ```
   Unter Windows geht auch `py python/LP02_Export.py`. Das [angepasste Skript](../python/LP02_Export.py) liest die Tabellenspalten über das Standardmodul csv ein und zeichnet den Spulenstrom wie in der Vorlage mit Matplotlib.
3. Die erzeugte Datei `bilder/LP02/LP02_A1_Export.png` mit dem ursprünglichen Plot vergleichen. Beim nächsten LaTeX-Lauf wird sie eingebunden. Für die Abgabe müssen Code und Ausgabe vorhanden sein.

## 2 – Eingangsbegrenzung (10 Punkte)

### 2.1 und 2.2 DC-Sweep und drei Diagramme (3 Punkte für 2.2)

[LP02_A2_Zener_4_7V.cir](../simulationen/LTspice/LP02_A2_Zener_4_7V.cir) enthält die elektrischen Parameter der auf Seite 2 abgedruckten 1N750. Für einen eigenen Schaltplan die Signalleitungen mit **Label Net** benennen. `Uin` liegt am Pluspol von V1 vor R1 = 220 Ω. `Uout` liegt hinter R1 und verbindet C1 = 10 nF, die **Kathode** von D1 und R2 = 22 kΩ. Die anderen Anschlüsse liegen auf Masse. `.dc V1 1 10 1m` läuft in 1-mV-Schritten von 1 bis 10 V.

| Diagramm | Ausdrücke für die vorgegebene Reihenfolge der Anschlüsse |
|---|---|
| Spannungen | `V(Uin)`, `V(Uout)` |
| Ströme in Richtung Masse | `I(R1)`, `-I(D1)`, `I(R2)` |
| Aufgenommene Leistungen | `V(Uin,Uout)*I(R1)`, `V(Uout)*(-I(D1))`, `V(Uout)*I(R2)` |

Den Wert des kleinen R2-Stroms und seiner Leistung bei Bedarf zusätzlich mit dem Cursor ablesen. Knotenregel prüfen. In der Vorlage ist der Sperrstrom durch die Diode positiv als `-I(D1)` definiert. Bei selbst gezeichneten Widerständen gegebenenfalls ebenfalls die Stromrichtung prüfen. Die drei Diagramme in einem lesbaren Bild sichern. Im Log die Größen `PR1max`, `PD1max` und `PR2max` in Watt ablesen und mit dem Plot vergleichen.

### 2.3 Bauformen (3 Punkte)

Die Maxima in mW mit den zulässigen Leistungen der Laborbauteile vergleichen. Bei [Vishay D/CRCW e3, S. 1–2](https://www.vishay.com/docs/20035/dcrcwe3.pdf) sind für den Standardbetrieb bei 70 °C 100 mW (0603), 125 mW (0805) und 250 mW (1206) anzusetzen. Erweiterte Betriebsbedingungen sind im Datenblatt separat ausgewiesen. Für den berechneten ungünstigeren Fall von rund 127 mW am R1 ist 1206 sinnvoll. Für R2 mit höchstens rund 1,43 mW reicht 0603. Bei einer anderen Baureihe die konkrete Belastbarkeit und das Temperatur-Derating prüfen.

### 2.4 und 2.5 Schwellwerte (2 + 2 Punkte)

1. Die Anweisung ist in beiden Dateien enthalten. Falls für den ersten Sweep eine eigene Schaltung verwendet wurde, die folgende Direktive ergänzen und erneut starten.
   ```text
   .meas Umin FIND V(Uin) WHEN V(Uout)=4.5
   ```
2. Im Spannungsdiagramm den Cursor bei `V(Uout)=4.5` platzieren. Die abgelesene Eingangsspannung mit `umin` im Log vergleichen. Plot und Log mit Dateinamen sichern.
3. Mit [LP02_A2_Zener_5_6V.cir](../simulationen/LTspice/LP02_A2_Zener_5_6V.cir) wiederholen. Die Modellbezeichnung ist `1N750New`, die einzige geänderte elektrische Modellgröße ist `bv=5.6`. Das Feld `Vpk` bleibt wie auf dem Aufgabenblatt erhalten. D1 muss das neue Modell tatsächlich verwenden. Die Differenz der Eingangsschwellen mit dem geänderten Sperrstrom bei 4,5 V erklären.
4. Aus der Übergabe stammt der folgende **noch unbestätigte** Ausschnitt. Die ursprüngliche Netzliste und das zugehörige Log waren nicht im Projekt enthalten.
   ```text
   Circuit: LP02_2_Zener_5_6V.cir
   umin: V(Uin)=4.57031245672 at 4.57031230769
   ```
5. Eigene Vergleichsrechnung mit `python3 python/LP02_Zener.py` ausführen. [Das Skript](../python/LP02_Zener.py) löst die Knotengleichung durch Intervallhalbierung für die Spannung am inneren pn-Übergang. Es verwendet den Serienwiderstand sowie die beiden [SPICE-Durchbruchterme für große und kleine Ströme](https://www.mathworks.com/help/simscape-electrical/ref/spicediode.html) bei 27 °C. Kleine Leckstromanteile und Temperaturänderungen bleiben unberücksichtigt. Die Sollwerte liegen bei etwa 4,84905 V und 4,57031 V. Für die Abgabe werden die beiden LTspice-Ergebnisse separat benötigt.

## 3 – RC-Tiefpass (2 Punkte für die gesamte Aufgabe)

1. [LP02_A3_RC.cir](../simulationen/LTspice/LP02_A3_RC.cir) öffnen. Die Kleinsignalamplitude ist `AC 1`. R1 = 1 kΩ liegt in Serie, C1 = 100 nF zwischen Out und Masse. `.ac dec 500 10 1Meg` ist ein gewählter Frequenzbereich mit 500 Punkten je Dekade.
2. `V(Out)` über der Frequenz auf logarithmischen Achsen auftragen. Die Grenzfrequenz liegt bei 1/√2 des Tieffrequenzwerts. Bei der gewählten Quelle sind das 0,7071 V oder −3,010 dB bezogen auf 1 V.
3. Mit dem Cursor Frequenz, Betrag und Phase erfassen. Den Plot speichern und die relative Abweichung zum Sollwert 1,59155 kHz angeben. Der Logwert `fg` ist eine zusätzliche Kontrolle.

## 4 – Reihenschwingkreis (12 Punkte)

R1, C1 = 1 µF und L1 = 1 mH liegen in dieser Reihenfolge in Serie von der Quelle nach Masse. Die Spannung am oberen Spulenanschluss ist `V(VL)`. Die Amplitude von 1 V wurde als Bezugswert gewählt.

| Teil | Vorlage | Arbeitsschritt und Nachweis |
|---|---|---|
| 4.1 · 1 P. | [Kapitel](../kapitel/LP02_LTSpice.tex) | Mit f₀ = 1/(2π√(LC)) ergeben sich 5,03292 kHz. |
| 4.2 · 4 P. | [LP02_A4_AC.cir](../simulationen/LTspice/LP02_A4_AC.cir) | Zuerst 100 Ω verwenden. `.ac dec 500 10 10Meg` ausführen, `I(L1)` doppelt logarithmisch darstellen. Cursor aufs Maximum setzen, Frequenz und Betrag notieren. Das Impedanzminimum aus 1 V geteilt durch den Strombetrag bestimmen. Plot sichern. |
| 4.3 · 2 P. | [LP02_A4_Param.cir](../simulationen/LTspice/LP02_A4_Param.cir) | R1 besitzt den Wert `{R}`, dazu `.param R=200`. Bei gleicher Skala den veränderten Verlauf dokumentieren. |
| 4.4 · 2 P. | [LP02_A4_Step.cir](../simulationen/LTspice/LP02_A4_Step.cir) | Mit `.step param R list 10 100 1000` drei Kurven erzeugen. Über **Notes & Annotations → Annotate Steps** die Werte farblich kennzeichnen. Mit **Select Steps** je einen Schritt anzeigen und die Zuordnung prüfen. Für das Bild alle Kurven und die Legende aktivieren. Spitzenstrom und Breite vergleichen. |
| 4.5 · 3 P. | [LP02_A4_Tran.cir](../simulationen/LTspice/LP02_A4_Tran.cir) | Parameterlauf deaktiviert, R = 200 Ω als fester Vergleich zu 4.3. Sinus mit 5032,92121 Hz und 1 V Spitze, Dauer 2 ms. `V(Uin)` und `V(VL)` gemeinsam als Zeitverläufe darstellen. |

Für 4.5 die letzten Perioden verwenden. T zwischen zwei benachbarten steigenden Nulldurchgängen derselben Kurve messen. Anschließend je einen Cursor an den zeitlich nächsten steigenden Nulldurchgang von Eingang und Spulenspannung setzen. Mit Δt = t_in − t_L und φ = 360° · Δt / T bedeutet ein positives Vorzeichen ein Voreilen der Spulenspannung. Erwartet sind etwa 49,67 µs und +90°. Übersichtsbild mit beiden Kurven und Cursorwerten sichern, bei Bedarf zusätzlich eine Vergrößerung.

## 5 – Beispiele (unbewertet)

Bei verbleibender Zeit ein integriertes LTspice-Beispiel öffnen und eine Bauteiländerung in einer Kopie ausprobieren. Das Blatt fordert dafür keinen Nachweis.

## Bedienhinweise des Herstellers

Die [LTspice-Referenz zum Kurvenfenster](https://analogdevicesinc.github.io/ltspice-reference/ai_ref/WAVEFORM-VIEWER-GUIDE.html) erläutert eigene Funktionen, Achsen und Cursor. Analog Devices zeigt die [Zuordnung der Schritte über die Legende](https://www.analog.com/en/resources/technical-articles/ltspice-using-the-step-command-to-perform-repeated-analysis.html) sowie die [Einzelauswahl der Kurven](https://ez.analog.com/design-tools-and-calculators/ltspice/f/q-a/592192/no-colors-in-dc-sweep/557499).
