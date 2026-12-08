"""Sun + eight planets from 1 January 2027, 200 years, fixed one-day leapfrog step."""
import numpy as np
import matplotlib.pyplot as plt

from nbody.ephemeris import solar_system
from nbody.integrators import integrate
from nbody.physics import gravity, energy, angular_momentum

YEARS = 200
DT = 1 / 365.25            # one day, in years
SAVE_EVERY = 5             # store every 5 days for plotting


def run(years=YEARS, dt=DT, accel=gravity, method="leapfrog", save_every=SAVE_EVERY):
    names, mass, pos, vel = solar_system("2027-01-01")
    n_steps = int(round(years / dt))
    t, P, V = integrate(pos, vel, mass, dt, n_steps, accel, method, save_every)
    return names, mass, t, P, V


if __name__ == "__main__":
    names, mass, t, P, V = run()
    E = energy(P, V, mass)
    L = np.linalg.norm(angular_momentum(P, V, mass), axis=-1)
    print(f"integrated {t[-1]:.1f} years")
    print(f"max relative energy error:           {np.max(np.abs(E/E[0]-1)):.2e}")
    print(f"max relative angular momentum error: {np.max(np.abs(L/L[0]-1)):.2e}")
    np.savez("solar_system.npz", names=names, mass=mass, t=t, P=P)

    fig, ax = plt.subplots(figsize=(8, 8))
    for i, name in enumerate(names):
        x, y = P[:, i, 0] - P[:, 0, 0], P[:, i, 1] - P[:, 0, 1]   # heliocentric
        ax.plot(x, y, lw=0.5, label=name.capitalize())
    ax.set_aspect("equal")
    ax.set_xlabel("x [AU]")
    ax.set_ylabel("y [AU]")
    ax.legend(loc="upper right", fontsize=8)
    inset = ax.inset_axes([0.02, 0.02, 0.3, 0.3])
    for i in range(5):
        inset.plot(P[:, i, 0] - P[:, 0, 0], P[:, i, 1] - P[:, 0, 1], lw=0.5)
    inset.set_xlim(-1.8, 1.8)
    inset.set_ylim(-1.8, 1.8)
    inset.set_aspect("equal")
    inset.set_xticks([])
    inset.set_yticks([])
    fig.savefig("solar_system.png", dpi=150)
    print("saved solar_system.png")
