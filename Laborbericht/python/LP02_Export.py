"""LP02 1.6. Tabulatorgetrennter LTspice-Export eines RL-Zeitverlaufs."""
import csv
from math import isfinite
from pathlib import Path

import matplotlib.pyplot as plt

root = Path(__file__).resolve().parents[1]
source = root / "messdaten/LP02_A1_Export.txt"
target = root / "bilder/LP02/LP02_A1_Export.png"
data = source.read_bytes()
codec = "utf-16" if data.startswith((b"\xff\xfe", b"\xfe\xff")) else "utf-8-sig"
rows = csv.reader(data.decode(codec).splitlines(), delimiter="\t")
columns = [c.strip().lower() for c in next(rows)]
print(columns)
idx = [columns.index(c) for c in ("time", "i(l1)", "v(vl)")]
points = [[float(row[i].replace(",", ".")) for i in idx] for row in rows if row]
if len(points) < 2 or not all(isfinite(x) for row in points for x in row):
    raise ValueError("Zu wenige oder ungueltige Werte.")
time, current, voltage = zip(*points)
if any(a > b for a, b in zip(time, time[1:])):
    raise ValueError("Nur einen einzelnen Transientenlauf exportieren.")

fig, ax = plt.subplots(figsize=(9, 4))
ax.plot([1e3*t for t in time], [1e3*i for i in current],
        label="I(L1)", color="steelblue", linewidth=1.5)
ax.set(xlabel="Zeit (ms)", ylabel="Spulenstrom (mA)")
ax.grid(True, linestyle="--", alpha=0.5)
ax.legend()
fig.tight_layout()
target.parent.mkdir(parents=True, exist_ok=True)
fig.savefig(target, dpi=200, bbox_inches="tight")
print(target)
