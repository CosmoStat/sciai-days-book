"""A 10 Msun black hole passes the solar system: outer planets with and without it, 300-yr run."""
import sys

import numpy as np
import matplotlib.pyplot as plt

from nbody.ephemeris import solar_system
from nbody.integrators import integrate
from nbody.physics import G, gravity
from nbody.perturbers import flyby, orbital_elements

BH_MASS = 10.0                 # Msun
BH_SPEED = 20.0                # km/s
B = float(sys.argv[1]) if len(sys.argv) > 1 else 100.0   # impact parameter: straight-line miss distance from the Sun [AU]
T_CLOSEST = 100.0              # yr
YEARS = 300
DT = 1 / 365.25
OUTER = [5, 6, 7, 8]


def simulate(with_bh):
    names, mass, pos, vel = solar_system("2027-01-01")
    if with_bh:
        p, v = flyby(pos[0], vel[0], BH_SPEED, B, T_CLOSEST)
        names, mass = names + ["black hole"], np.append(mass, BH_MASS)
        pos, vel = np.vstack([pos, p]), np.vstack([vel, v])
    t, P, V = integrate(pos, vel, mass, DT, int(round(YEARS / DT)), gravity, save_every=5)
    return names, mass, t, P, V


if __name__ == "__main__":
    runs = {label: simulate(with_bh) for label, with_bh in [("without", False), ("with", True)]}
    names, mass, t, P, V = runs["with"]
    d_bh = np.linalg.norm(P[:, 9] - P[:, 0], axis=1)
    print(f"b = {B} AU: closest Sun-BH distance {d_bh.min():.1f} AU at t = {t[d_bh.argmin()]:.1f} yr")
    print(f"closest BH approach to any planet: "
          f"{min(np.linalg.norm(P[:, 9] - P[:, i], axis=1).min() for i in range(1, 9)):.2f} AU")
    print(f"{'planet':8s} {'a0 [AU]':>8s} {'a_end':>8s} {'a_end no BH':>11s} {'e0':>6s} {'e_end':>6s} {'e_end no BH':>11s}")
    elements = {}
    for i in range(1, 9):
        mu = G * (mass[0] + mass[i])
        row = []
        for label in ["with", "without"]:
            _, _, _, Pk, Vk = runs[label]
            a, e = orbital_elements(Pk[:, i] - Pk[:, 0], Vk[:, i] - Vk[:, 0], mu)
            row.append((a, e))
        (a, e), (a_ref, e_ref) = row
        elements[names[i]] = (a, e, a_ref, e_ref)
        print(f"{names[i]:8s} {a[0]:8.3f} {a[-1]:8.3f} {a_ref[-1]:11.3f} {e[0]:6.3f} {e[-1]:6.3f} {e_ref[-1]:11.3f}")

    np.savez("black_hole.npz", t=t, b=B, names=names,
             P_with=runs["with"][3], P_without=runs["without"][3][:, :9])

    fig, axes = plt.subplots(1, 2, figsize=(12, 6), sharex=True, sharey=True)
    for ax, label in zip(axes, ["without", "with"]):
        Pk = runs[label][3]
        for i in OUTER:
            r = Pk[:, i] - Pk[:, 0]
            ax.plot(r[:, 0], r[:, 1], lw=0.6, label=names[i].capitalize())
        if label == "with":
            r = Pk[:, 9] - Pk[:, 0]
            ax.plot(r[:, 0], r[:, 1], "k--", lw=0.8, label="black hole")
        ax.plot(0, 0, "o", color="orange")
        ax.set_title(f"{label} black hole")
        ax.set_aspect("equal")
        ax.set_xlabel("x [AU]")
    axes[0].set_ylabel("y [AU]")
    axes[0].set_xlim(-80, 80)
    axes[0].set_ylim(-80, 80)
    axes[1].legend(loc="lower right", fontsize=8)
    fig.savefig("black_hole.png", dpi=150)
    print("saved black_hole.png")
