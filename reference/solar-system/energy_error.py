"""Relative energy error over 200 years for forward Euler, leapfrog and RK4, one-day step."""
import numpy as np
import matplotlib.pyplot as plt

from run_solar_system import run
from nbody.physics import energy

METHODS = {"euler": "Forward Euler", "leapfrog": "Leapfrog (ours)", "rk4": "RK4"}

if __name__ == "__main__":
    errors = {}
    for method in METHODS:
        names, mass, t, P, V = run(method=method)
        E = energy(P, V, mass)
        errors[method] = np.abs(E / E[0] - 1)
        print(f"{method:9s} max |dE/E| = {errors[method].max():.2e}, final = {errors[method][-1]:.2e}")
    np.savez("energy_error.npz", t=t, **errors)

    fig, ax = plt.subplots(figsize=(8, 5))
    for method, label in METHODS.items():
        ax.plot(t[1:], errors[method][1:], lw=0.8, label=label)
    ax.set_yscale("log")
    ax.set_xlabel("time [yr]")
    ax.set_ylabel("|relative energy error|")
    ax.legend()
    fig.savefig("energy_error.png", dpi=150)
    print("saved energy_error.png")
