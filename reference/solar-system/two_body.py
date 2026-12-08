"""Sun + Earth on a circular orbit at 1 AU for 3 years, one-day leapfrog step."""
import numpy as np
import matplotlib.pyplot as plt

from nbody.integrators import integrate
from nbody.physics import G, gravity

if __name__ == "__main__":
    mass = np.array([1.0, 3.003e-6])                 # Sun, Earth
    pos = np.array([[0.0, 0.0, 0.0], [1.0, 0.0, 0.0]])
    v_circ = np.sqrt(G * mass.sum() / 1.0)
    vel = np.array([[0.0, -v_circ * mass[1] / mass.sum(), 0.0],
                    [0.0, v_circ * mass[0] / mass.sum(), 0.0]])   # zero total momentum

    dt = 1 / 365.25
    n_steps = int(round(3 / dt))
    t, P, _ = integrate(pos, vel, mass, dt, n_steps, gravity)
    np.savez("two_body.npz", t=t, P=P)

    r = np.linalg.norm(P[:, 1] - P[:, 0], axis=1)
    print(f"steps: {n_steps}, dt = {dt*365.25:.2f} days")
    print(f"Earth-Sun distance: min {r.min():.6f} AU, max {r.max():.6f} AU")

    fig, ax = plt.subplots(figsize=(6, 6))
    ax.plot(P[:, 1, 0], P[:, 1, 1], label="Earth")
    ax.plot(0, 0, "o", color="orange", label="Sun")
    ax.set_aspect("equal")
    ax.set_xlabel("x [AU]")
    ax.set_ylabel("y [AU]")
    ax.legend()
    fig.savefig("orbit.png", dpi=150)
    print("saved orbit.png")
