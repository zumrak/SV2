"""LP04: AC-Knotenanalyse und optionaler Vergleich mit einer Labor-CSV.

Aufruf aus Laborbericht: python3 python/LP04_filter.py
Mit Messwerten: python3 python/LP04_filter.py --messung messdaten/LP04_Labor.csv
Benötigte Pakete: numpy, matplotlib. Keine Messdaten werden automatisch erzeugt.
"""
import argparse
import csv
from math import degrees, isfinite, pi
from pathlib import Path
from cmath import phase

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import NullFormatter

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "messdaten"
PICS = ROOT / "bilder" / "LP04"
RC_FG = 1 / (2 * pi * 1000 * 10e-9)
FREQ = {
    "RC": [k * RC_FG for k in (0.1, 0.5, 1, 5, 10)] + [5000],
    "RL": [1000, 5000, 10000, 50000, 100000, 75000],
}


def ac(art, f):
    """Löse die komplexen Knoten- und Quellengleichungen bei f in Hz."""
    jw = 2j * pi * f
    if art == "RC":
        g, y = 1 / 1000, jw * 10e-9
        theorie = 1 / (1 + jw * 1000 * 10e-9)
    elif art == "RL":
        g, y = 1 / 10, 1 / (jw * 200e-6)
        theorie = jw * 200e-6 / (10 + jw * 200e-6)
    else:
        raise ValueError(f"Unbekannter Filter {art}")
    # Unbekannte: Uin, Uout und Strom durch die ideale 5-V-Quelle (Spitzenwert).
    matrix = [[g, -g, 1], [-g, g + y, 0], [1, 0, 0]]
    u_in, u_out, i_quelle = np.linalg.solve(matrix, [0, 0, 5])
    h = u_out / u_in
    if abs(h - theorie) > 1e-12:
        raise ArithmeticError(f"Knotenlösung unplausibel bei {art} {f} Hz")
    return abs(h), degrees(phase(h)), abs(i_quelle)


def simulation():
    with (DATA / "LP04_AC.csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file, delimiter=";")
        writer.writerow(["Filter", "f_Hz", "Betrag_H", "Phase_Grad", "Ua_Spitze_V",
                         "Ua_ss_V", "dt_aus_minus_ein_us", "I_Spitze_A", "P_R_W"])
        for art, freqs in FREQ.items():
            r = 1000 if art == "RC" else 10
            for f in freqs:
                h, phi, i = ac(art, f)
                values = f, h, phi, 5*h, 10*h, -phi * 1e6 / (360*f), i, i*i*r/2
                writer.writerow([art, *(f"{x:.10g}" for x in values)])


def auswerten(datei):
    """Lies nur vollständige Zeilen aus einer ausgefüllten Kopie der Vorlage."""
    ergebnis = []
    with datei.open(encoding="utf-8-sig", newline="") as file:
        for i, row in enumerate(csv.DictReader(file, delimiter=";"), 2):
            art = row["Filter"].strip()
            werte = [row[key].strip() for key in
                     ("f_ist_Hz", "Uein_ss_V", "Uaus_ss_V", "dt_aus_minus_ein_us")]
            if not any(werte):
                continue
            if not all(werte):
                raise ValueError(f"Unvollständige Messung in Zeile {i}")
            f, uin, uout, dt = (float(x.replace(",", ".")) for x in werte)
            if (not all(map(isfinite, [f, uin, uout, dt])) or
                    min(f, uin, uout) <= 0 or abs(dt)*f > 5e5):
                raise ValueError(f"Zeile {i}: Frequenz, Spannungen oder Periodenwahl prüfen")
            h, phi, _ = ac(art, f)
            m = uout / uin
            p = -360 * dt * 1e-6 * f
            ergebnis.append((art, f, m, p, h, phi, 100*(m/h-1), p-phi,
                             uout/2, uin*h/2, row["Datei"]))
    if not ergebnis:
        raise ValueError("Keine Messdaten eingetragen. Für die Vorsimulation --messung weglassen.")
    with (DATA / "LP04_Vergleich.csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file, delimiter=";")
        writer.writerow(["Filter", "f_ist_Hz", "H_mess_Betrag", "Phase_mess_Grad",
                         "H_AC_Betrag", "Phase_AC_Grad", "Abweichung_H_Prozent",
                         "Differenz_Phase_Grad", "Ua_Spitze_mess_V", "Ua_Spitze_AC_bei_Uein_ist_V",
                         "Datei"])
        writer.writerows(ergebnis)
    return [(f/1000, m, p) for art, f, m, p, *_ in ergebnis if art == "RL"]


def rl_plot(messpunkte=()):
    """Vektorgrafik mit logarithmischen Frequenz-, Betrags- und Phasenachsen."""
    f_khz = np.geomspace(0.9, 112, 300)
    h, phi, _ = np.array([ac("RL", 1000*f) for f in f_khz]).T
    fig, axes = plt.subplots(1, 2, figsize=(6.3, 2.45))
    fig.subplots_adjust(left=.07, bottom=.19, top=.79, right=.97, wspace=.23)
    titel = [r"Spannungsverhältnis  $|U_\mathrm{aus}/U_\mathrm{ein}|$", "Phasenversatz in Grad"]
    ticks = [[.1, .2, .5, 1], [3, 5, 10, 20, 50, 100]]
    for j, ax in enumerate(axes):
        ax.loglog(f_khz, [h, phi][j], color="#006678", lw=1.6, label="Python-AC-Analyse")
        if messpunkte:
            x, y = np.array(messpunkte).T[[0, j+1]]
            if np.any(y <= 0):
                print("Nichtpositive Phasen nur in CSV, logarithmisch nicht darstellbar.")
            ax.scatter(x[y > 0], y[y > 0], color="#b54811", s=18, label="Messung", zorder=3)
        ax.set_title(titel[j], loc="left", fontsize=9, color="#203444")
        ax.set_xlabel("Frequenz in kHz", fontsize=8)
        ax.set_xticks([1, 2, 5, 10, 20, 50, 100], ["1", "2", "5", "10", "20", "50", "100"])
        ax.set_yticks(ticks[j], [str(t).replace(".", ",") for t in ticks[j]])
        ax.tick_params(labelsize=8, length=3)
        ax.xaxis.set_minor_formatter(NullFormatter())
        ax.yaxis.set_minor_formatter(NullFormatter())
        ax.grid(True, color="#dce3e8", lw=.65)
        ax.spines[["top", "right"]].set_visible(False)
    fig.legend(*axes[0].get_legend_handles_labels(), loc="upper center", ncol=2,
               fontsize=8, frameon=False, borderaxespad=0)
    name = "LP04_RL_Messvergleich.pdf" if messpunkte else "LP04_RL.pdf"
    fig.savefig(PICS / name, metadata={"CreationDate": None})
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--messung", type=Path, help="ausgefüllte Kopie von LP04_Vorlage.csv")
    args = parser.parse_args()
    if args.messung and args.messung.resolve() in {
            (DATA / name).resolve() for name in ("LP04_AC.csv", "LP04_Vergleich.csv")}:
        parser.error("Bitte die Labordaten unter einem eigenen Namen speichern.")
    simulation()
    rl_plot()
    print("AC-Vorsimulation und Vergleich mit beiden Spannungsteilern erfolgreich.")
    if args.messung:
        punkte = auswerten(args.messung)
        if punkte:
            rl_plot(punkte)
        print(f"Vergleichstabelle geschrieben. RL-Messpunkte: {len(punkte)}.")


if __name__ == "__main__":
    main()
