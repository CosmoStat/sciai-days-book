"""Physical checks on a 100-year run of the Sun + eight planets with the production settings."""
import numpy as np
import pytest

from run_solar_system import run
from nbody.physics import energy, angular_momentum

YEARS = 100


@pytest.fixture(scope="module")
def sim():
    names, mass, t, P, V = run(years=YEARS, save_every=1)
    return dict(names=list(names), mass=mass, t=t, P=P, V=V)


def orbital_period(sim, planet):
    """Mean sidereal period [yr] from a linear fit to the unwrapped heliocentric longitude."""
    i = sim["names"].index(planet)
    r = sim["P"][:, i] - sim["P"][:, 0]
    phase = np.unwrap(np.arctan2(r[:, 1], r[:, 0]))
    omega = np.polyfit(sim["t"], phase, 1)[0]
    return 2 * np.pi / abs(omega)


def test_energy_conserved(sim):
    E = energy(sim["P"], sim["V"], sim["mass"])
    assert np.max(np.abs(E / E[0] - 1)) < 1e-5


def test_angular_momentum_conserved(sim):
    L = angular_momentum(sim["P"], sim["V"], sim["mass"])
    assert np.max(np.linalg.norm(L - L[0], axis=-1)) / np.linalg.norm(L[0]) < 1e-8


def test_earth_period(sim):
    assert orbital_period(sim, "earth") * 365.25 == pytest.approx(365.256, rel=1e-3)


def test_jupiter_period(sim):
    assert orbital_period(sim, "jupiter") == pytest.approx(11.86, rel=1e-2)
