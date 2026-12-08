"""Neptune's orbit over 200 years with and without a uniform dark matter halo centred on the Sun."""
import sys

import numpy as np
import matplotlib.pyplot as plt

from run_solar_system import run
from nbody.physics import gravity, combine, dark_matter_halo

AU_PER_PC = 206264.806
RHO_LOCAL = 0.0106 / AU_PER_PC**3     # local dark matter density, 0.0106 Msun/pc^3 (~0.4 GeV/cm^3)
RHO = float(sys.argv[1]) if len(sys.argv) > 1 else 1e-5   # Msun/AU^3

NEPTUNE = 8


def perihelion_longitudes(t, r):
    """Times and longitudes [deg] of successive perihelia."""
    R = np.linalg.norm(r, axis=1)
    i = np.where((R[1:-1] < R[:-2]) & (R[1:-1] < R[2:]))[0] + 1
    return t[i], np.degrees(np.arctan2(r[i, 1], r[i, 0])), R


if __name__ == "__main__":
    print(f"rho = {RHO:.2e} Msun/AU^3 = {RHO * AU_PER_PC**3:.3g} Msun/pc^3 = {RHO / RHO_LOCAL:.2e} x local DM density")
    print(f"halo mass inside 30 AU = {4 / 3 * np.pi * RHO * 30**3:.3g} Msun")
    orbits = {}
    for label, rho in [("no halo", 0.0), ("halo", RHO)]:
        names, mass, t, P, V = run(accel=combine(gravity, dark_matter_halo(rho)))
        r = P[:, NEPTUNE] - P[:, 0]
        orbits[label] = r
        tp, lon, R = perihelion_longitudes(t, r)
        print(f"{label:8s}: Neptune r from {R.min():.2f} to {R.max():.2f} AU; "
              f"perihelia at t = {np.round(tp, 1)} yr, longitudes {np.round(lon, 1)} deg")
    np.savez("dark_matter.npz", t=t, rho=RHO, **{k.replace(' ', '_'): v for k, v in orbits.items()})

    fig, ax = plt.subplots(figsize=(7, 7))
    for label, r in orbits.items():
        ax.plot(r[:, 0], r[:, 1], lw=0.8, label=label)
    ax.plot(0, 0, "o", color="orange")
    ax.set_aspect("equal")
    ax.set_xlabel("x [AU]")
    ax.set_ylabel("y [AU]")
    ax.set_title(f"Neptune, 200 yr, rho = {RHO:.1e} Msun/AU$^3$")
    ax.legend()
    fig.savefig("dark_matter.png", dpi=150)
    print("saved dark_matter.png")
