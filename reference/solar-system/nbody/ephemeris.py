"""Initial conditions for the Sun and eight planets from astropy's built-in ephemeris.

Positions and velocities are barycentric and rotated from ICRS (equatorial) into the
ecliptic frame, so the x-y plane is the plane of the planets' orbits.
"""
import numpy as np
import astropy.units as u
from astropy.coordinates import get_body_barycentric_posvel, solar_system_ephemeris
from astropy.time import Time

NAMES = ["sun", "mercury", "venus", "earth", "mars", "jupiter", "saturn", "uranus", "neptune"]

# Masses in solar masses (IAU / JPL DE440 GM ratios). Earth excludes the Moon.
MASSES = np.array([1.0, 1.6601e-7, 2.4478e-6, 3.0035e-6, 3.2272e-7,
                   9.5479e-4, 2.8589e-4, 4.3662e-5, 5.1514e-5])

OBLIQUITY = np.deg2rad(23.4392911)  # J2000 mean obliquity of the ecliptic


def to_ecliptic(xyz):
    c, s = np.cos(OBLIQUITY), np.sin(OBLIQUITY)
    R = np.array([[1, 0, 0], [0, c, s], [0, -s, c]])
    return xyz @ R.T


def solar_system(date="2027-01-01"):
    """Return names, masses [Msun], positions [AU] and velocities [AU/yr] at `date` (TDB)."""
    t = Time(date, scale="tdb")
    pos, vel = [], []
    with solar_system_ephemeris.set("builtin"):
        for name in NAMES:
            p, v = get_body_barycentric_posvel(name, t)
            pos.append(p.xyz.to_value(u.AU))
            vel.append(v.xyz.to_value(u.AU / u.yr))
    pos, vel = to_ecliptic(np.array(pos)), to_ecliptic(np.array(vel))
    # remove the small centre-of-mass drift left by the truncated body list
    vel -= MASSES @ vel / MASSES.sum()
    pos -= MASSES @ pos / MASSES.sum()
    return NAMES, MASSES.copy(), pos, vel
