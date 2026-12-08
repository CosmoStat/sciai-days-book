"""Forces and conserved quantities. Units: AU, yr, Msun, so G = 4 pi^2.

An acceleration function has the signature accel(pos, mass) -> array like pos.
Extra physics is added by summing acceleration functions (see `combine`).
"""
import numpy as np

G = 4 * np.pi**2


def gravity(pos, mass):
    d = pos[None, :, :] - pos[:, None, :]          # d[i, j] = r_j - r_i
    r3 = np.sum(d**2, axis=-1) ** 1.5
    np.fill_diagonal(r3, np.inf)
    return G * np.einsum("j,ijk->ik", mass, d / r3[:, :, None])


def combine(*accels):
    return lambda pos, mass: sum(a(pos, mass) for a in accels)


def dark_matter_halo(rho):
    """Uniform-density halo of density rho [Msun/AU^3] centred on the Sun (body 0):
    a = -(4/3) pi G rho (r - r_sun)."""
    def accel(pos, mass):
        return -4 / 3 * np.pi * G * rho * (pos - pos[0])
    return accel


def energy(pos, vel, mass):
    kinetic = 0.5 * np.sum(mass * np.sum(vel**2, axis=-1), axis=-1)
    d = pos[..., None, :, :] - pos[..., :, None, :]
    r = np.sqrt(np.sum(d**2, axis=-1))
    i, j = np.triu_indices(len(mass), k=1)
    potential = -G * np.sum(mass[i] * mass[j] / r[..., i, j], axis=-1)
    return kinetic + potential


def angular_momentum(pos, vel, mass):
    return np.sum(mass[:, None] * np.cross(pos, vel), axis=-2)
