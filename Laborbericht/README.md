# Laborbericht Signalverarbeitung 2

## Übersicht
Das Projekt enthält die LaTeX-Arbeitsfassung für LP01 bis LP04. Originalaufgaben liegen außerhalb dieses Ordners im Projektordner `/Users/zumra/Documents/SV2`.

## Dateien
- `main.tex`: Hauptdokument
- `praambel.tex`: Pakete und Platzhalterbefehl
- `kapitel/`: vier Laborpraktika
- `bilder/LPxx/`: kopierte, thematisch benannte Screenshots
- `simulationen/LTspice/`: LTspice-Schaltungen
- `python/`: analytische Auswertung und Datenexport
- `STATUS.md`: vollständige Aufgabenübersicht
- `AGENTS.md`: Arbeitsregeln für weitere Bearbeitung

## Kompilierung
Mit lokaler LaTeX-Installation:

```sh
cd Laborbericht
latexmk -pdf main.tex
```

Oder mit `pdflatex` in mindestens zwei Durchläufen.

Über Overleaf: Ordner `Laborbericht` als ZIP importieren und `main.tex` als Hauptdokument auswählen.

## Python

```sh
python3 python/LP04_filter.py
python3 python/LP02_Zener.py
```

Für Python-Messdaten: `LP04_Vorlage.csv` kopieren und ausgefüllt unter einem eigenen Namen speichern. Das Skript weist keine Messwerte automatisch zu.

## Offene Inhalte
Der aktuelle Bearbeitungsstand, alle fehlenden Screenshots und Messungen stehen in `STATUS.md`. Die sichtbaren `[TODO: ...]`-Hinweise sind absichtlich kompilierbar gehalten.
