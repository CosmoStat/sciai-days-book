"""Extra bodies that can be added to the system."""
import numpy as np

KMS_TO_AUYR = 0.21094502  # 1 km/s in AU/yr


def flyby(sun_pos, sun_vel, speed_kms, b_au, t_closest):
    """Position and velocity at t = 0 of a body moving in a straight line in the ecliptic plane
    (relative to the Sun's initial motion) that passes `b_au` from the Sun at time `t_closest` [yr]."""
    v = speed_kms * KMS_TO_AUYR
    pos = sun_pos + np.array([-v * t_closest, b_au, 0.0])
    vel = sun_vel + np.array([v, 0.0, 0.0])
    return pos, vel


def orbital_elements(r, v, mu):
    """Semi-major axis and eccentricity from relative position, velocity and G(M+m)."""
    rn = np.linalg.norm(r, axis=-1)
    energy = 0.5 * np.sum(v**2, axis=-1) - mu / rn
    a = -mu / (2 * energy)
    h = np.cross(r, v)
    e = np.sqrt(np.maximum(0, 1 + 2 * energy * np.sum(h**2, axis=-1) / mu**2))
    return a, e
