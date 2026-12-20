"""DC-Naeherung mit zwei Durchbruchstroemen, kein LTspice-Export."""
from math import exp

R1, R2, RS = 220.0, 22000.0, 0.25
UT = 1.380649e-23 * 300.15 / 1.602176634e-19  # 27 Grad Celsius


def point(bv, *, vin=None, vout=None):
    """Solve for the positive reverse junction voltage by bisection."""
    if (vin is None) == (vout is None):
        raise ValueError("Provide either vin or vout")
    lo, hi = 0.0, (vin if vin is not None else vout)
    for _ in range(60):
        uj = (lo + hi) / 2
        x = (uj - bv) / UT
        iz = 20.245e-3 * exp(x / 1.7) + 1.96e-3 * exp(x / 15)
        uo = uj + RS * iz
        i2 = uo / R2
        i1 = i2 + iz
        ui = uo + R1 * i1
        error = ui - vin if vin is not None else uo - vout
        if error > 0:
            hi = uj
        else:
            lo = uj
    return ui, uo, iz, R1 * i1**2, uo * iz, R2 * i2**2


if __name__ == "__main__":
    print("DC-Naeherung bei 27 Grad Celsius. Spannungen in V.")
    print("BV    Umin    Iz(4.5 V)/mA    Uout(10 V)   P1, PZ, P2 bei 10 V / mW")
    for bv in (4.7, 5.6):
        umin, _, iz, *_ = point(bv, vout=4.5)
        _, uout, _, *powers = point(bv, vin=10)
        print(f"{bv}  {umin:.5f}    {iz*1e3:.5f}          {uout:.5f}     ",
              *(f"{p*1e3:.4f}" for p in powers))
