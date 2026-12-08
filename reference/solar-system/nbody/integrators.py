"""Fixed-step integrators. Each step function maps (pos, vel, mass, dt, accel) -> (pos, vel)."""
import numpy as np


def leapfrog(pos, vel, mass, dt, accel):
    """Kick-drift-kick leapfrog: second order, symplectic."""
    vel = vel + 0.5 * dt * accel(pos, mass)
    pos = pos + dt * vel
    vel = vel + 0.5 * dt * accel(pos, mass)
    return pos, vel


def euler(pos, vel, mass, dt, accel):
    """Forward Euler: first order, not symplectic (for comparison only)."""
    return pos + dt * vel, vel + dt * accel(pos, mass)


def rk4(pos, vel, mass, dt, accel):
    """Classical fourth-order Runge-Kutta: accurate per step, not symplectic."""
    k1x, k1v = vel, accel(pos, mass)
    k2x, k2v = vel + 0.5 * dt * k1v, accel(pos + 0.5 * dt * k1x, mass)
    k3x, k3v = vel + 0.5 * dt * k2v, accel(pos + 0.5 * dt * k2x, mass)
    k4x, k4v = vel + dt * k3v, accel(pos + dt * k3x, mass)
    pos = pos + dt / 6 * (k1x + 2 * k2x + 2 * k3x + k4x)
    vel = vel + dt / 6 * (k1v + 2 * k2v + 2 * k3v + k4v)
    return pos, vel


STEPPERS = {"leapfrog": leapfrog, "euler": euler, "rk4": rk4}


def integrate(pos, vel, mass, dt, n_steps, accel, method="leapfrog", save_every=1):
    """Return times, positions and velocities saved every `save_every` steps."""
    step = STEPPERS[method]
    print(f"[integrate] {method}: dt = {dt:.10f} yr = {dt * 365.25:.6f} days, "
          f"{n_steps} steps, {n_steps * dt:.4f} yr, saving every {save_every} steps")
    n_out = n_steps // save_every + 1
    P = np.empty((n_out, *pos.shape))
    V = np.empty((n_out, *vel.shape))
    P[0], V[0] = pos, vel
    for k in range(1, n_steps + 1):
        pos, vel = step(pos, vel, mass, dt, accel)
        if k % save_every == 0:
            P[k // save_every], V[k // save_every] = pos, vel
    t = np.arange(n_out) * save_every * dt
    return t, P, V
