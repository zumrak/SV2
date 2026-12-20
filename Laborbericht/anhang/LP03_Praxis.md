# LP03 · Einordnung der Originalaufnahmen und Nachmessungen

Maßgeblich ist [LP03-OsciBasics.pdf](../../LP03-OsciBasics.pdf), S. 1–7. Die Angaben zum Versuch stehen in [LP03_Oszi.tex](../kapitel/LP03_Oszi.tex). Die Punkte gelten jeweils für die komplette Aufgabe. Die Bildkennungen entsprechen den Dateianfängen im Ordner [bilder/LP03](../bilder/LP03/).

## Was zuerst zu klären ist

1. **Kalibrierung.** Beide Kanäle sehen etwa gleich hohe Rechtecke bei um den Faktor zehn verschiedenen Skalen. Sondenschalter und Menüfaktoren an beiden Kanälen kontrollieren. Für die bisherige CH2-Messung gibt es keine gesicherte Umrechnung.
2. **Protokoll.** Im Projekt fehlen Laboraufzeichnungen zu den konkreten Handgriffen am Trigger und die Netzteilwerte. Auch „Neue Aufnahme 9.m4a“ ist hier nicht vorhanden. Vor einer Wiederholung Laborbuch, Audio und etwaige weitere Bilder prüfen.
3. **Schaltung.** Für die Sinusbilder fehlen die Messpunkte und Sondeneinstellungen. Die Differenzkurve ist eine Spannung. Der geforderte Leistungsplot fehlt. Die einzelnen Schritte für ein korrektes Nachmessen stehen unter Aufgabe 5.

## Bildverzeichnis

Die 14 JPEGs sind unveränderte Kopien aus dem Projektstamm. Alle zeigen das Rigol DHO924S mit 1024 × 600 Pixeln, Zeitachse von links nach rechts, CH1 gelb, CH2 türkis. Der erste Dateinamensbestandteil des Originals lautet jeweils „WhatsApp Image 2026-12-09 at “, danach folgen der Tabelleneintrag und „.jpeg“. Die Namen liefern keinen verlässlichen Beleg für die zeitliche Reihenfolge der Messungen oder den Labortermin. Der Bildinhalt, insbesondere das Triggerfeld oben und die Kanalanzeigen unten, ist für die Zuordnung ausschlaggebend.

Einheiten in der Tabelle sind Zeit pro Kästchen, Spannung pro Kästchen und der eingestellte Pegel der jeweils genannten Triggerquelle. Bei den Rechtecken ergibt sich aus dem Raster etwa 1 kHz. Die Cursorangaben im Text unterhalb der Tabelle sind Geräteablesungen.

| Kopie | Original | Zeit/Div | CH1 / CH2 je Div | Trigger, steigend | Befund und Verwendung |
|---|---|---|---|---|---|
| [01a](../bilder/LP03/LP03_01a_Rechteck_CH1.jpeg) | 12.13.45 | 200 µs | 500 mV / aus | CH1, 1,49 V | Rechteck nur auf CH1, ca. 3 Vss und zwei Perioden. Passend zu 1.2–1.4. |
| [01b](../bilder/LP03/LP03_01b_Ueberlagerung.jpeg) | 12.13.45 (3) | 200 µs | 500 mV / 50 mV | CH1, 1,49 V | Spuren fast deckungsgleich. Die angezeigten Spannungen unterscheiden sich bei sechs Kästchen um Faktor zehn. |
| [01c](../bilder/LP03/LP03_01c_Kanaele_1490mV.jpeg) | 12.13.45 (1) | 200 µs | 1 V / 100 mV | CH1, 1,49 V | Spuren getrennt, je etwa drei Kästchen. CH2 oben. |
| [01d](../bilder/LP03/LP03_01d_Kanaele_1000mV.jpeg) | 12.13.45 (2) | 200 µs | 1 V / 100 mV | CH1, 1,00 V | Gleiche Positionen wie 01c, anderer Triggerpegel. Die Bilder 01b–d passen auch zur Vorbereitung von 2. |
| [02a](../bilder/LP03/LP03_02a_Kanaele_fuenf_Perioden.jpeg) | 12.13.45 (4) | 500 µs | 2 V / 100 mV | CH1, 1,60 V | Fünf Perioden, Gerät zeigt Triggerereignis. CH2 weicht von 1 V/Div ab. Raster für 3.1. |
| [02b](../bilder/LP03/LP03_02b_Stop_1000mV.jpeg) | 12.13.45 (5) | 500 µs | 2 V / 100 mV | CH1, 1,00 V | Beide Signale, STOP, Modus A. Keine eindeutige Single-Aufnahme. |
| [02c](../bilder/LP03/LP03_02c_Stop_3160mV.jpeg) | 12.13.45 (6) | 500 µs | 2 V / 100 mV | CH1, 3,16 V | STOP, A. CH2-Offset 0 V, passender Endzustand zu 2.8. Handgriff und 4-V-Versuch unbelegt. |
| [02d](../bilder/LP03/LP03_02d_Trigger_CH2_ohne_Rechteck.jpeg) | 12.13.45 (7) | 500 µs | 2 V / 100 mV | CH2, 4,00 mV | STOP, A. CH2 nahezu konstant, CH1 Rechteck. Die Triggerquelle ist hier der Kanal ohne Rechteck. |
| [03a](../bilder/LP03/LP03_03a_Cursor_CH2_Auto.jpeg) | 12.13.46 (1) | 1 ms | 2 V / 200 mV | CH2, 820 mV | AUTO. Cursor C2, ΔY = −315,6 mV. Die Schwelle liegt über dem sichtbaren Signal. |
| [03b](../bilder/LP03/LP03_03b_Cursor_CH2_Stop.jpeg) | 12.13.46 | 1 ms | 2 V / 200 mV | CH2, 820 mV | STOP. Cursor C2, ΔY = −318,7 mV. Etwas breitere Spur als in 03a. |
| [03c](../bilder/LP03/LP03_03c_Periode_CH1.jpeg) | 12.13.46 (2) | 1 ms | 2 V / 1 V | CH1, 1,00 V | STOP. Cursor C1, ΔX = 1 ms. Mehrere Perioden sichtbar, CH2 nur rund 0,3 Kästchen hoch. |
| [05a](../bilder/LP03/LP03_05a_Sinus_CH1.jpeg) | 12.57.08 | 200 µs | 50 mV / aus | CH1, 149,66 mV | STOP. Sinus, C1, ΔX = 406 µs, ΔY = −237,5 mV. Knoten unbekannt. |
| [05b](../bilder/LP03/LP03_05b_Sinus_CH2.jpeg) | 12.57.08 (1) | 200 µs | aus / 50 mV | CH1, 149,66 mV | STOP. Sinus, C2, ΔX = 400 µs, ΔY = −89,84 mV. CH1 als Trigger trotz ausgeblendeter Spur. Knoten unbekannt. |
| [05c](../bilder/LP03/LP03_05c_Differenz.jpeg) | 12.57.08 (2) | 200 µs | 50 mV / 50 mV | CH1, 149,66 mV | STOP. Links beide Sinusspuren, rechts Math1 = CH1 − CH2, ca. 270 mVss um 0 V, Skala 50 mV/Div. Kein Leistungsplot. |

Für die Aufnahmen 01a–d und 05a–c beträgt die angezeigte Abtastrate 2,50 MSa/s, für 02a–d 1,25 MSa/s und für 03a–c 500 kSa/s. Der dargestellte Speicherumfang beträgt jeweils 10 kpts. Ein deaktivierter Kanal belegt nur, dass die Spur ausgeblendet ist. Ob eine Sonde mechanisch abgeklemmt war, lässt sich daraus nicht ableiten.

### Cursorwerte zur Kontrolle

| Bild | Quelle | X-A / X-B | ΔX, 1/ΔX | Y-A / Y-B | ΔY laut Gerät |
|---|---|---|---|---|---|
| 03a | CH2 | −2,72 / −1,85 ms | 870 µs, 1,149 kHz | 303,1 / −12,5 mV | −315,6 mV |
| 03b | CH2 | −2,72 / −1,85 ms | 870 µs, 1,149 kHz | 300 / −18,75 mV | −318,7 mV |
| 03c | CH1 | −2,12 / −1,12 ms | 1 ms, 1 kHz | 4,955 / 4,298 V | −656,2 mV |
| 05a | CH1 | −626 / −220 µs | 406 µs, 2,463 kHz | 113,2 / −124,2 mV | −237,5 mV |
| 05b | CH2 | −626 / −226 µs | 400 µs, 2,5 kHz | 37,5 / −52,34 mV | −89,84 mV |

In 03a und 03b liegen die X-Cursor nicht auf aufeinanderfolgenden gleichgerichteten Flanken. In 03c messen die Y-Cursor keine vollständige Signalhöhe von CH1. Geringe Differenzen beim Nachrechnen aus den separat gerundeten Anzeigewerten sind möglich. Die in der Übergabe genannten −375 mV und 1,02 ms sind auf keinem der Bilder zu sehen.

Für die grobe Phasenschätzung in 05c sind nur die beiden linken Spuren im selben Zeitfenster verwendbar. Die türkisfarbenen Maxima bei etwa x = 154, 253 und 351 Pixel liegen vor den gelben bei x = 182, 281 und 380 Pixel. Aus etwa 28 von 99 Pixeln pro Periode folgen rund 0,28 Perioden bzw. ca. 102° Vorsprung von CH2 vor CH1. Die Größenordnung ist eine Rasterablesung. Ob eine dieser Spuren überhaupt eine Bauteilspannung darstellt, ist ungeklärt.

## Aufgabe 1 · Kompensation (2 Punkte)

1. Beide Sonden auf 10× schalten. In jedem Kanalmenü den Tastkopffaktor 10× kontrollieren und DC-Kopplung wählen. Einstellungen und Sonden fotografieren oder notieren.
2. CH1 an das Kalibrierrechteck und die zugehörige Masse anschließen. CH1 aktivieren, **Auto** drücken. Für CH2 wiederholen.
3. Flanken zeitlich vergrößern. Mit dem vorgesehenen Abgleichwerkzeug die Sonde so einstellen, dass nach dem Sprung ein ebenes Plateau folgt. Rundung bedeutet Unterkompensation, eine Spitze vor dem Plateau Überkompensation. Die Menüeinstellung 10× kompensiert den Spannungsmaßstab, die mechanische Trimmung ändert die Flanken.
4. Beide Signale mit gleichem Maßstab versetzt anzeigen. Die beiden Spannungswerte müssen am gleichen Ausgang plausibel übereinstimmen. Ein Bild beider kompensierter Rechtecke speichern. Weitere Bilder von Fehlstellungen sind im Blatt nicht gefordert.
5. Als Bonus ist ein Test der Netzwerkverbindung vorgesehen. Bei verfügbarem Labornetz die Weboberfläche des Geräts aufrufen und den Bildexport testen.

## Aufgabe 2 · Kanäle und Trigger (5 Punkte)

1. Zunächst nur CH1 anschließen und **Auto** drücken, dann CH2 am selben Ausgang ergänzen. CH1 auf 2 V/Div unten, CH2 auf 1 V/Div oben. Mit 500 µs/Div ergeben sich bei 1 kHz fünf Perioden auf zehn Kästchen. Steigende Flanke, Quelle CH1, Pegel ungefähr auf halber Signalhöhe. Ersten Plot speichern.
2. Im Betrieb die Signalspitzen einzeln abnehmen und zurückstecken. Notieren, bei welcher abgezogenen Spitze das Bild wandert. Bei fehlender Triggerquelle unter **Trigger** die verbleibende Sonde wählen und die Schwelle zwischen ihre beiden Pegel setzen. Den zweiten Plot mit einem stabilen Rechteck und der passenden Triggerquelle speichern.
3. Schwelle auf etwa 4 V erhöhen. Modus, Anzeige und Bildstabilität notieren. Bei ca. 3 V High-Pegel wäre im Auto-Modus eine unregelmäßige Darstellung möglich. Im Normal-Modus wartet das Gerät auf eine gültige Flanke.
4. **Single** drücken und den Pegel absenken. Zustand vor der Auslösung, Zahl der Aktualisierungen, RUN/STOP und Anzeige nach kurzem Abklemmen notieren. Erst anschließend die fortlaufende Aufnahme wieder starten. Den Unterschied zwischen einer eingefrorenen Spur und laufenden Aktualisierungen beobachten.
5. Einen Kanal vertikal verschieben, den Drehknopf **Vertical Position** drücken, Position und Skala vorher und nachher festhalten. Laut [RIGOL-Handbuch, S. 22](https://eu.rigol.com/eu/Images/DHO900_UserGuide_EN_tcm30-6003.pdf#page=38) setzt der Druck die Position auf null. Die [Triggerarten stehen auf S. 64](https://www.rigol.com/dam/global/downloads/brochures/en/user-manual/oscilloscopes/DHO900_UserGuide_EN.pdf#page=80). Für die Beurteilung die eigene Beobachtung ergänzen.

## Aufgabe 3 · Raster und Cursor (3 Punkte)

1. Bei der Sollansicht aus 2.4 Kästchen zwischen den CH2-Plateaus und zwischen zwei steigenden Flanken zählen. Mit V/Div bzw. s/Div multiplizieren und vor der Cursormessung notieren.
2. Unter **Cursor** als Quelle CH2 wählen. Die horizontalen Linien durch die Mitte der ebenen Plateaus legen. Betrag von ΔY als Uss notieren und das erste Bild mit sichtbarer Quelle und Skala sichern.
3. CH1 als Cursorquelle wählen. Mit etwa 100 µs/Div und passender horizontaler Lage genau eine Periode zwischen zwei gleichgerichteten Flanken sichtbar machen. X-Cursor auf die beiden gleichartigen Flanken setzen. Bei verdecktem Rand die Ergebnisanzeige verschieben oder die Zeitbasis fein anpassen. ΔX, 1/ΔX und den zweiten Plot sichern. Mit der Rasterabschätzung vergleichen.

## Aufgabe 4 · Netzteil (3 Punkte)

Werte zuerst aus dem Laborprotokoll oder einer nachgereichten Aufnahme übernehmen. Falls eine Wiederholung erforderlich ist, die Temperaturmessung mit der Laborbetreuung abstimmen. **Den Widerstand nicht bis zur Schmerzgrenze berühren.** Heiße Bauteile können noch nach dem Ausschalten Verbrennungen verursachen. [Hinweise der Stanford University zu heißen Bauteilen, Anhang A](https://web.stanford.edu/class/ee152/resources/main020312.pdf#page=89).

1. Bei deaktiviertem Ausgang Spannungs- und Stromregler identifizieren. 10 V als Obergrenze und 10 mA als Stromgrenze vorgeben. Einstellungen kontrollieren, erst dann den 47-Ω-Widerstand an den ausgeschalteten Ausgang anschließen.
2. Ausgang einschalten. Betriebsart CC oder CV, tatsächliche Spannung, Strom und Erwärmung festhalten. Erwartet sind CC, rund 0,47 V und 4,7 mW.
3. Bei Freigabe mit einem geeigneten Temperaturmessgerät beobachten, während die Stromgrenze langsam erhöht wird. Innerhalb der freigegebenen Belastung mit Abstand unter 0,6 W bleiben. 113 mA sind die rechnerische Nennleistungsgrenze. Toleranz, Temperatur und Einbaubedingungen können die erlaubte Belastung verringern. Nie ungebremst 10 V anlegen.
4. Für den dokumentierten Arbeitspunkt U mal I berechnen. Spannung in Volt mal Strom in Milliampere ergibt Leistung in Milliwatt. Vor dem Umbauen Ausgang deaktivieren und Bauteil abkühlen lassen.

| Zustand | U in V | I in mA | CC/CV | Dauer | Temperatur oder Beobachtung | P in mW |
|---|---|---|---|---|---|---|
| Anfängliche Stromgrenze | | | | | | |
| Dokumentierter Erwärmungspunkt | | | | | | |

## Aufgabe 5 · Sinus und Reihenschaltung (6 Punkte)

Das Blatt nennt vier Bildschirmplots sowie Messung und Beurteilung. Die Einzelschritte verlangen zwei Einzelplots, eine gemeinsame Darstellung und einen Leistungsgraphen. Zusätzlich ist der Cursorwert der Quelle zu dokumentieren. Ein weiteres Bild der Generatorprüfung macht die Eingangsspannung nachvollziehbar.

### Aufbau und sichere Bezugspunkte

1. Generatorausgang deaktivieren. Am internen AFG oder externen Generator **Sinus**, 2,5 kHz, 6 Vss, 0 V Offset einstellen. Lastanzeige passend zur Beschaltung wählen. Vor und nach Anschluss der Schaltung direkt an E gegen G prüfen, welche Spannung tatsächlich anliegt. Ein Startwert ist 1 V/Div bei 100 µs/Div. Bei Bedarf gröber einstellen. Y-Cursor zwischen Maximum und Minimum, X-Cursor zwischen gleichen Flanken oder Maxima im Abstand einer Periode setzen. Ergebnis mit Uss, T und f dokumentieren.
2. Ausgang zum Verdrahten deaktivieren. Der Strompfad des Originalbildes ist **E → 100 Ω → A → 1 kΩ → B → 100 nF → D → 100 Ω → G**. E ist der Generatorausgang, G sein Rückleiter. Den unteren 100-Ω-Widerstand im Aufbau belassen.
3. Vor dem Anschließen mit der Laborbetreuung die Erdbezüge des Generators und des DHO924S prüfen. Beim gemeinsamen geerdeten Rückleiter alle passiven Masseklemmen ausschließlich an G. Niemals den Schutzleiter lösen. An A, B und D dürfen nur die Tastspitzen messen. Die [Sicherheitshinweise von RIGOL](https://eu.rigol.com/eu/Images/DHO900_UserGuide_EN_tcm30-6003.pdf#page=17) und die [Tektronix-Anleitung zur Differenzmessung](https://www.tek.com/en/support/faqs/how-can-i-make-differential-measurement-passive-probes) beschreiben den gemeinsamen Massebezug.
4. Foto mit erkennbaren Knoten, Sonden und Massepunkt sichern. Pro Bild die tatsächliche Belegung notieren. Eine Formel aus diesem Abschnitt gilt nur für die dort beschriebene Zuordnung.

### Einzelmessungen und gemeinsamer Plot

- **Mit einer geeigneten echten Differenzsonde** die Eingänge zuerst an A (+) und B (−) für uR2, danach an B (+) und D (−) für uC1 anschließen. Ausgang zum Umstecken deaktivieren. Für jeden Verlauf eine eigene Ansicht mit Maßstab und Cursorwert sichern. Zwei passende Differenzsonden ermöglichen anschließend eine gleichzeitige Aufnahme. Die zwei Eingänge einer Differenzsonde dürfen nicht mit Spitze und geerdeter Masseklemme einer passiven Sonde verwechselt werden.
- **Mit passiven Sonden** erfasst eine einzige Sonde in der Originalschaltung nur eine Knotenspannung gegen G. Deshalb die vom Aufgabenblatt abweichende Methode mit der Betreuung abstimmen. Bei zwei Sonden zuerst CH1 an A, CH2 an B, Math1 = CH1 − CH2 speichern. Für die separate Kondensatormessung CH1 an B, CH2 an D und erneut Math1 = CH1 − CH2 speichern. Danach für die gemeinsame Aufnahme drei passive Sonden verwenden, CH1 an A, CH2 an B, CH3 an D. Math1 = CH1 − CH2 ergibt uR2 und Math2 = CH2 − CH3 ergibt uC1. Beide Mathespuren im selben Zeitfenster sichern. Bei nur zwei verfügbaren passiven Sonden für die gleichzeitige Aufnahme eine dritte oder geeignete Differenzsonden ausleihen.
- **Die Zeitdifferenz** aus gleichgerichteten Nulldurchgängen ablesen. Bei ca. 50 µs/Div ist etwas mehr als eine Periode sichtbar. Δt = tC − tR ergibt bei 400 µs Periodendauer einen Vorlauf von uR2 um 0,9° pro Mikrosekunde. Die theoretischen Vergleichswerte sind 4,417 Vss an R2, 2,812 Vss an C1 und 100 µs Vorlauf von uR2, sofern am Eingang unter Last 6 Vss anliegen.

### Momentane Leistung am 1-kΩ-Widerstand

1. Die Belegung für uR2 nochmals kontrollieren. Am einfachsten ist eine echte Differenzsonde über A/B auf CH1 mit korrektem Umrechnungsfaktor.
2. Unter **Math** die Multiplikation A × B mit beiden Quellen auf dem Kanal für uR2 wählen. Bei passiven Sonden zunächst die Differenz CH1 − CH2 erzeugen und nur dann in einem weiteren Mathekanal mit sich selbst multiplizieren, wenn diese Differenz als Quelle wählbar ist. Andernfalls für den Leistungsplot die Differenzsonde einsetzen. Die Grundrechenarten beschreibt das [RIGOL-Handbuch, Abschnitt 9.1](https://www.rigol.com/dam/global/downloads/brochures/en/user-manual/oscilloscopes/DHO900_UserGuide_EN.pdf#page=130).
3. Für R2 = 1000 Ω entspricht jeder Zahlenwert in V² genau demselben Zahlenwert in mW. Beispielsweise entsprechen 2 V² hier 2 mW. Bei direkter Division durch 1000 ist die resultierende Leistung in W anzugeben. Die angewandte Skalierung in Bildunterschrift und Messprotokoll dokumentieren.
4. Nullniveau, Skalierung und mehrere Perioden speichern. Die Kurve muss bis auf Rauschen nichtnegativ sein. Rechnerisch liegen die Maxima 200 µs auseinander. Erwartet werden etwa 4,88 mW Spitzenleistung und 2,44 mW Mittelwert.

| Signal | Knoten und Sondenfaktor | Uss bzw. Leistung | T bzw. Zeitversatz | Datei |
|---|---|---|---|---|
| Eingang E gegen G | | | | |
| uR2 | | | | |
| uC1 | | | | |
| Gleichzeitige Aufnahme | | | | |
| pR2 | | | | |

## Aufgabe 6 · Kompensation (2 Punkte)

Beide Teile sind rechnerisch ausgearbeitet. Das Blatt nennt auf S. 7 ausdrücklich 45 nF, woraus für das Aufgabenmodell 5 nF folgen. Für den realen Analogeingang der DHO900-Serie gibt das [RIGOL-Datenblatt, S. 7](https://ow-cn.rigol.com/dam/global/downloads/brochures/en/data-sheet/oscilloscopes/DHO900_DataSheet.pdf#page=10) 15 pF ± 3 pF an. Das ist eine Geräteangabe ohne die zusätzliche Wirkung von Tastkopf und Kabel. Für diese Aufgabe wird kein weiterer Messplot gefordert.
