# Projektregeln – Laborbericht Signalverarbeitung 2

## Ziel
Dieser Ordner enthält den vollständigen LaTeX-Bericht für LP01 Falstad, LP02 LTspice, LP03 Oszilloskop/Rigol DHO924S und LP04 AnalogBasics. Alle bewerteten Aufgaben und Unteraufgaben müssen erfasst werden.

## Strikte Datenregeln
- Keine erfundenen Messwerte, Screenshots, Beobachtungen oder Simulationsergebnisse.
- Theoretische Werte, echte Simulationsergebnisse, Laborwerte und fehlende Daten klar trennen.
- Unbestätigte Angaben aus Chats werden nicht als Messung übernommen. Vorhandene Screenshotwerte können als Beobachtung übernommen werden, müssen aber mit Sichtbarkeit und Kanalzuordnung geprüft werden.
- Kein Beispielbild aus einem Aufgabenblatt darf als eigener Screenshot oder eigener Versuch ausgegeben werden.
- Originaldateien und Messdaten nicht ändern oder löschen. Kopien in `bilder/` oder `messdaten/` anlegen.

## Arbeitsweise
1. Aufgabenblätter und Bewertungsmarker vollständig prüfen.
2. Vorhandene Dateien inventarisieren.
3. Berechnungen analytisch verifizieren.
4. Vorhandene Ergebnisse nur mit Belegen übertragen.
5. Fehlende Daten mit `\TODO{...}` kennzeichnen.
6. `STATUS.md` nach jeder Änderung aktualisieren.
7. LaTeX-Kompatibilität und Querverweise prüfen.

## Dateien
- Hauptdatei: `main.tex`
- Pakete: `praambel.tex`
- Kapitel: `kapitel/LP01_Falstad.tex`, `kapitel/LP02_LTSpice.tex`, `kapitel/LP03_Oszi.tex`, `kapitel/LP04_AnalogBasics.tex`
- Bilder: thematisch in `bilder/LP01` bis `bilder/LP04`
- Simulationen: `simulationen/Falstad`, `simulationen/LTspice`
- Daten und Skripte: `messdaten`, `python`

## LP03-Sicherheitsregeln
- Oszilloskop-Masseanschlüsse sind miteinander verbunden.
- Keine verschiedenen Schaltungsknoten durch Masseklemmen kurzschließen.
- Kanalbezüge und Sondenfaktor vor jeder Spannungsangabe prüfen.
- Der 375-mV-Wert aus früheren Chats ist nicht bestätigt; erst nach sichtbar geprüftem CH2-Cursor und Tastkopffaktor übernehmen.

## LP04
- RC- und RL-Ergebnisse aus dem Python-Skript sind Vorsimulationen und keine Messungen.
- Labormessungen erst mit ausgefüllten CSV-Werten eintragen.
- Bei  kHz beziehungsweise 1 kHz auf Belastbarkeit von Widerstand, Spule und Generator prüfen.

## Dokumentationsformat
- Deutsch, natürlicher studentischer Stil.
- SI-Einheiten mit `siunitx`.
- Abbildungen und Tabellen nummeriert, beschriftet und referenziert.
- Persönliche Angaben als sichtbare Platzhalter.
