# LP04 · Laboranleitung und Checkliste für 26 Punkte

Grundlage ist `LP04-AnalogBasics.pdf`, Seiten 1–5. Die Nummerierung des Blatts beginnt stellenweise erneut bei 1 oder 2. In der Statusliste steht V für Vorbereitung, P für den Plot und H für die jeweilige Hausaufgabe. Die Punkte gelten für die gesamte Aufgabe.

| Aufgabe | Punkte | Vorbereitet | Im Labor aufnehmen | Danach auswerten |
|---|---:|---|---|---|
| 1 · Taster, S. 1–2 | 6 | Schaltplan, Pegel, Zeitkonstanten | Je ein Zweikanalbild beim Drücken und Loslassen, möglichst mit Prellen | Rohsignal mit Filterausgang vergleichen, optional Roll-Modus |
| 2 · RC-Tiefpass, S. 2–3 | 10 | Grenzfrequenz, komplexer Teiler, Python-AC-Analyse | Fünf Frequenzen und zusätzlich 5 kHz, je Amplitude und Phase. Bilder der beiden Randpunkte der Fünferreihe | Messfehler beurteilen, bei 5 kHz Rechnung, Simulation und Messung gegenüberstellen |
| 3 · RL-Hochpass, S. 3–5 | 10 | Grenzfrequenz, komplexer Teiler, Python-AC-Analyse, Diagramm, Belastung | Fünf Frequenzen, je Amplitude und Phase. Bilder bei 1 und 100 kHz | Amplitudenverhältnis und Phase doppelt logarithmisch darstellen, Filtertyp und Fehler begründen, bei 75 kHz Rechnung mit Simulation vergleichen |

**Mindestens sechs Originalaufnahmen** mit lesbaren Skalen, Kanalnamen und Messwerten sichern. Die Bewertungszeilen nennen bei RC „3×Messung“ und bei RL „4×Messung“. Der Aufgabentext fordert jeweils fünf konkrete Frequenzen. Alle fünf dokumentieren. Bei RC verlangt der Vergleich zusätzlich einen Messwert bei 5 kHz. Bei RL ist die Messung bei 75 kHz freiwillig.

## Vor dem Anschließen

1. Netzteil bzw. Generatorausgang ausschalten, Bauteilwerte und Steckverbindungen prüfen. Auf dem Steckbrett auf unterbrochene Versorgungsschienen und intern verbundene Tasterpins achten. Für alle Umbauten Ausgang ausschalten.
2. Beide passiven Tastköpfe auf 10× stellen, am Oszilloskop den gleichen Faktor wählen und die Kompensation prüfen. Die Eingänge hochohmig und DC-gekoppelt betreiben.
3. Beide Masseklemmen an denselben Massepunkt legen. Dieser muss mit dem Rückleiter der verwendeten Quelle übereinstimmen. Niemals eine Masseklemme an A, B oder den oberen Anschluss von C bzw. L setzen. Schutzleiter angeschlossen lassen. Siehe [Tektronix zur gemeinsamen Masse](https://www.tek.com/en/documents/technical-brief/floating-oscilloscope-measurements-and-operator-protection).
4. Für die Filter eine Kopie von [LP04_Vorlage.csv](../messdaten/LP04_Vorlage.csv) als `messdaten/LP04_Labor.csv` anlegen. Originalbilder und Gerätedaten unverändert aufbewahren. Für den Bericht jeweils eine beschreibend benannte Kopie unter `bilder/LP04/` ablegen.
5. Die folgenden Zeitbasen, Triggerpegel und Vertikalskalen sind Startwerte. Bei Abweichungen so anpassen, dass keine Kurve abgeschnitten wird. Das gespeicherte Bild nach jeder Aufnahme kurz kontrollieren.

## 1 · Taster entprellen

### Aufbau

- Von +5 V über den Pull-up-Widerstand 10 kΩ zum Knoten A, von A über den Schließer SW nach Masse.
- Von A über 4,7 kΩ zum Knoten B. Von B gehen der Kondensator 220 nF und der Pull-down-Widerstand 47 kΩ **parallel** nach Masse. B ist der vorgesehene Mikrocontrollereingang. Ein zusätzlicher Mikrocontroller ist zum Messen nicht erforderlich.
- CH1 an A, CH2 an B. Die Skizze im [Kapitel](../kapitel/LP04_AnalogBasics.tex) zeigt die Leitungen und Messpunkte.

### 1.1 Drücken und Loslassen

1. Die 5-V-Versorgung nach Kontrolle einschalten. Beide Kanäle auf etwa 1 V/Div stellen, ihre Nullmarken vertikal etwas versetzen und die Signalverläufe vollständig sichtbar halten. Bei offenem Schalter werden an A etwa 4,19 V und an B etwa 3,81 V erwartet, bei geschlossenem Schalter jeweils annähernd 0 V.
2. Für beide Richtungen mit 2 ms/Div beginnen. Den Trigger auf CH1, Typ Flanke, Pegel etwa 1 V und Position im linken Bildschirmdrittel einstellen. Beim Loslassen kann A zunächst nur auf rund 1,60 V springen, solange B noch entladen ist. Ein zu hoher Triggerpegel kann den Anfang dieses Vorgangs verpassen.
3. **Schließen**. Fallende Flanke wählen, bei offenem Taster Single aktivieren, einmal drücken und gedrückt halten. Beide Kurven mit dem Pegel vor und nach dem Schalten sichern, etwa als `LP04_A1_SW_zu.png`.
4. **Öffnen**. Bei weiterhin gedrücktem Taster steigende Flanke wählen, Single erneut aktivieren und loslassen. Beide Kurven als `LP04_A1_SW_offen.png` sichern.
5. Bei Bedarf wiederholen. Zeigt CH1 kurze Kontaktwechsel, die gespeicherte Aufnahme horizontal vergrößern. Falls die Zeitauflösung nicht reicht, zusätzlich mit etwa 50–200 µs/Div aufnehmen. Falls kein Prellen erkennbar ist, diesen Befund zusammen mit der Zeitauflösung dokumentieren.

### 1.2 Wirkung und Bonus

- Mit den Cursorn an CH2 die Zeit zwischen 10 und 90 % des tatsächlichen Spannungshubs messen, beim Abfall von 90 auf 10 %. Die Theorie ergibt beim Drücken ca. 2,07 ms und beim Loslassen ca. 5,41 ms. Mehrfachkontakte können die Bestimmung stören. Zur Prüfung der Zeitkonstanten einen möglichst störungsfreien Vorgang verwenden.
- Anzahl und Dauer der sichtbaren Sprünge an A, Spannungsschwankungen an B sowie Unterschiede zwischen Anstieg und Abfall festhalten. Ohne bekannte Schaltschwellen des Mikrocontrollers keine sichere Aussage über dessen Auslösezahl treffen.
- **Bonus**. Eine langsame Zeitbasis, z. B. 200 ms/Div, einstellen und den Roll-Modus aktivieren, sofern verfügbar. Mehrmals drücken und lösen. Festhalten, welche Details der Folge und welche Details einer einzelnen Flanke erkennbar bleiben.

## 2 und 3 · Gemeinsame Messmethode

1. Sinus ohne Gleichanteil verwenden. Das Blatt gibt **10 V Spitze-Spitze** vor, also 5 V Amplitude bzw. rund 3,54 V effektiv für den unverzerrten Sinus. Zunächst mit kleiner Amplitude beginnen. Für RL unbedingt erst die Belastungsprüfung unten durchführen.
2. CH1 an die Eingangsklemme des Filters direkt vor R und CH2 an den Ausgang direkt hinter R legen. Beide Masseklemmen bleiben am gemeinsamen Rückleiter. Frequenz und tatsächliche Eingangsspannung bei jeder Frequenz an CH1 prüfen. Eine Ausgangslasteinstellung wie „High Z“ kann die Generatoranzeige umrechnen, während der physische Innenwiderstand gleich bleibt. Das konkrete Modell nachsehen. [Tektronix beschreibt dies für die AFG3000-Serie.](https://www.tek.com/de/support/faqs/afg3000-output-load-selection-does-it-change-afg-output-impedance)
3. Trigger auf CH1, steigende Flanke, Pegel etwa 0 V. Run-Modus und etwa 2 V/Div für beide Kanäle bei 10 Vss wählen. CH2 bei kleinen Signalen nachjustieren, z. B. auf 200 mV/Div bei etwa 1 Vss. Auf dem Bildschirm zwei bis vier Perioden zeigen. Die untenstehenden Zeitbasen lassen sich bei Bedarf anpassen.
4. Über je zwei Y-Cursor oder die automatische Messfunktion auf CH1 und CH2 den Abstand zwischen Minimum und Maximum bestimmen. Als `Uein_ss_V` und `Uaus_ss_V` in Volt notieren. Amplitude = halber Spitze-Spitze-Wert. Bei verzerrtem Sinus Ausgang ausschalten und den Arbeitspunkt prüfen.
5. Frequenz aus CH1 ablesen oder aus einer Periode bestimmen. X-Cursor A an einen steigenden Nulldurchgang von CH1 und B an den nächstliegenden steigenden Nulldurchgang von CH2 setzen. Bei vertikal verschobenen Kurven die jeweilige Nullmarke verwenden. Zeitdifferenz **t(CH2) − t(CH1)** in µs mit Vorzeichen eintragen. CH2 rechts von CH1 ergibt positive Δt, links davon negative Δt. Der Betrag muss kleiner als eine halbe Periode sein.
6. Bei kleinen Zeitabständen horizontal vergrößern. Das Originalbild mit Skalierung und Cursorwerten sichern, bei Bedarf eine zusätzliche Detailansicht aufnehmen. Tatsächliche Frequenz, beide Spannungen, Zeitversatz, Dateiname und Auffälligkeiten in die Tabellenkopie eintragen. Die Sollwerte dienen allein der Plausibilitätskontrolle.

## 2 · RC-Tiefpass

**Schaltung**. Generatorausgang → CH1 → 1 kΩ → CH2 → 10 nF → Masse. Die Kanalangaben bezeichnen Messpunkte, an denen die Tastkopfspitze angesetzt wird.

**2.1** Aus 10 µs Zeitkonstante folgt fg = 15,9155 kHz. **2.2** Nacheinander die Frequenzen der ersten fünf Zeilen einstellen, dann den zusätzlichen Vergleichspunkt messen. Aufnahmen bei fg/10 und 10fg sichern. **2.H2 und 2.H3** Abweichungen und Messung bei 5 kHz mit den vorbereiteten Werten vergleichen.

| Stufe | f in kHz | Zeitbasis je Div | erwartete Δt in µs | Bilddatei |
|---|---:|---:|---:|---|
| fg/10 | 1,59155 | 100 µs | +9,967 | `LP04_A2_RC_fg10_unten.png` |
| fg/2 | 7,95775 | 20 µs | +9,273 | optional |
| fg | 15,9155 | 10 µs | +7,854 | optional |
| 5fg | 79,5775 | 2 µs | +2,747 | optional |
| 10fg | 159,155 | 1 µs | +1,471 | `LP04_A2_RC_10fg.png` |
| Vergleich | 5 | 50 µs | +9,689 | optional |

## 3 · RL-Hochpass

### 3.1 Belastung vor dem Einschalten klären

**Schaltung**. Generatorausgang → CH1 → 10 Ω → CH2 → 200 µH → Masse. Der Ausgang liegt über der Spule. Die Grenzfrequenz ist 7,958 kHz. Die Beispielkurve eines Bandpasses auf S. 5 ist kein Sollverlauf für diese Schaltung.

- Würden bei 1 kHz tatsächlich 10 Vss am Filtereingang anliegen, müssten bei idealen Bauteilen etwa **496 mA Spitze bzw. 351 mA effektiv** fließen. Der 10-Ω-Widerstand müsste rund **1,23 W** umsetzen. Auch bei 5 kHz wären es noch 0,896 W, bei 10 kHz 0,485 W. Das sind Modellwerte, keine Freigabe für die vorhandenen Bauteile.
- Zulässige Dauerleistung des Widerstands unter den Einsatzbedingungen, Effektivstrom und Sättigungsstrom der Spule sowie zulässige Last und Stromgrenzen des konkreten Generators vor dem Versuch mit den Datenblättern und der Laborbetreuung klären. Ein 0,6-W-Widerstand wäre für die beiden tiefsten Frequenzen bei vollen 10 Vss ungeeignet. [Coilcraft erklärt die Unterschiede zwischen thermischer Stromgrenze und Sättigung.](https://www.coilcraft.com/en-us/resources/application-notes/getting-started-an-introduction-to-inductor-specif/)
- Bei einem Generator mit 50 Ω Innenwiderstand und 10 Vss Leerlaufspannung sind bei 1 kHz rechnerisch nur etwa 1,68 Vss am Filtereingang zu erwarten. **Den Einbruch nicht durch unkontrolliertes Hochregeln ausgleichen.** Vor dem Einschalten eine geeignete Quelle und ausreichend belastbare Bauteile oder eine reduzierte Amplitude mit der Laborbetreuung festlegen. Jede Abweichung vom Sollwert dokumentieren und auf CH1 normieren.

### 3.2 Reihe und Zusatzpunkt

| f in kHz | Zeitbasis je Div | erwartete Δt in µs | Bilddatei |
|---:|---:|---:|---|
| 1 | 200 µs | −230,104 | `LP04_A3_RL_1kHz.png` |
| 5 | 50 µs | −32,143 | optional |
| 10 | 20 µs | −10,698 | optional |
| 50 | 5 µs | −0,502 | optional |
| 100 | 2 µs | −0,126 | `LP04_A3_RL_100kHz.png` |
| 75 | 2 µs | −0,224 | nur Rechnung und Simulation gefordert |

Bei 100 kHz ist der erwartete Zeitabstand nur etwa 126 ns. Dafür eine zweite Ansicht mit vergrößertem Nulldurchgang verwenden. Möglichst identische Tastköpfe und gleiche Bandbreiteneinstellungen verwenden. Bei Zweifeln beide Spitzen am gleichen Signal prüfen und einen verbleibenden Kanalversatz notieren.

## Auswertung am Rechner

**Vorsimulation.** [LP04_filter.py](../python/LP04_filter.py) löst das komplexe Knotengleichungssystem für ideale Bauteile und kontrolliert die Ergebnisse mit den geschlossenen Übertragungsfunktionen. Der Lauf hat [LP04_AC.csv](../messdaten/LP04_AC.csv) und [LP04_RL.pdf](../bilder/LP04/LP04_RL.pdf) erzeugt. Die CSV enthält ausschließlich Rechenwerte. Die optionalen LTspice-Dateien [LP04_RC.cir](../simulationen/LTspice/LP04_RC.cir) und [LP04_RL.cir](../simulationen/LTspice/LP04_RL.cir) sind vorbereitete Netzlisten. Bei Bedarf in LTspice öffnen, starten und `V(Uout)/V(Uin)` sowie `V(Uout)` anzeigen. Die AC-Quelle hat 5 V Spitzenwert. Die .meas-Ausgaben bei 5 bzw. 75 kHz stehen nach einem Lauf im Log. Ein solcher LTspice-Lauf ist hier nicht belegt.

**Messwerte.** In der Tabellenkopie das Semikolon als Feldtrenner beibehalten, Zahlen mit Dezimalpunkt oder Dezimalkomma und ohne Einheiten schreiben. Keine Tausendertrennzeichen verwenden. Die vier Felder für Messdaten pro Zeile ganz ausfüllen oder alle vier leer lassen. Das Skript benötigt Python 3, NumPy und Matplotlib. Die Befehle gelten ab dem Verzeichnis `Laborbericht/`.

```sh
python3 python/LP04_filter.py
python3 python/LP04_filter.py --messung messdaten/LP04_Labor.csv
```

Der zweite Aufruf erzeugt zusätzlich `messdaten/LP04_Vergleich.csv` sowie bei vorhandenen RL-Messpunkten `bilder/LP04/LP04_RL_Messvergleich.pdf`. Beide Achsen beider Diagramme sind logarithmisch. Null oder negative Phasen bleiben in der CSV und werden im logarithmischen Diagramm ausgelassen. In diesem Fall die Cursorzuordnung überprüfen und das Ergebnis separat dokumentieren. Erzeugte Ausgabedateien werden beim nächsten Lauf erneuert. Für Originalmessungen stets eigene Dateinamen verwenden.

- Aus f in Hz und Δt in µs folgt φ in Grad = −360 · f · Δt · 10⁻⁶. Das Verhältnis A = Uaus,ss / Uein,ss ist unabhängig von der Wahl zwischen Spitzen- und Spitze-Spitze-Werten, sofern beide Kanäle einheitlich ausgewertet werden.
- δA in Prozent = 100 · (A / |H| − 1). Δφ in Grad = φmess − φsim. Das Skript vergleicht bei der tatsächlich gemessenen Frequenz und berechnet die erwartete Ausgangsamplitude aus der tatsächlichen Eingangsspannung. Zusätzlich die Differenz zur Sollamplitude bei 10 Vss erklären, wenn der Eingang abweicht.
- Für jede Reihe größte Abweichung, Frequenz und Richtung angeben. Mögliche Ursachen anhand konkreter Hinweise prüfen, z. B. Eingangseinbruch, Wicklungswiderstand, Bauteiltoleranzen oder Cursorauflösung. Ein plausibler Einfluss ist noch kein nachgewiesener Grund.
- Die Messwerttabellen und Aufnahmen in das Kapitel übernehmen, die RL-Abbildung durch den geprüften Messvergleich ersetzen, die Bildunterschrift anpassen und den Status aktualisieren. Den anfänglichen Python-Plot und die Originalbilder separat erhalten.
