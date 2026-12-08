"""Property test: physics must not depend on the orientation of the coordinate axes."""
import numpy as np
from hypothesis import given, settings, strategies as st

from nbody.ephemeris import solar_system
from nbody.integrators import integrate
from nbody.physics import gravity, energy

YEARS = 3
DT = 1 / 365.25
NAMES, MASS, POS, VEL = solar_system("2027-01-01")


def rotation_matrix(q):
    """Rotation matrix from a (not necessarily normalised) quaternion."""
    w, x, y, z = q / np.linalg.norm(q)
    return np.array([
        [1 - 2 * (y * y + z * z), 2 * (x * y - w * z), 2 * (x * z + w * y)],
        [2 * (x * y + w * z), 1 - 2 * (x * x + z * z), 2 * (y * z - w * x)],
        [2 * (x * z - w * y), 2 * (y * z + w * x), 1 - 2 * (x * x + y * y)],
    ])


def final_state(pos, vel):
    n_steps = int(round(YEARS / DT))
    _, P, V = integrate(pos, vel, MASS, DT, n_steps, gravity, save_every=n_steps)
    return P[-1], V[-1]


REF_POS, REF_VEL = final_state(POS, VEL)

quaternion = st.lists(st.floats(-1, 1), min_size=4, max_size=4).filter(
    lambda q: np.linalg.norm(q) > 0.1)


@settings(max_examples=25, deadline=None)
@given(quaternion)
def test_rotation_invariance(q):
    R = rotation_matrix(np.array(q))
    pos, vel = POS @ R.T, VEL @ R.T
    assert np.isclose(energy(pos, vel, MASS), energy(POS, VEL, MASS), rtol=1e-12, atol=0)
    P, V = final_state(pos, vel)
    assert np.allclose(P, REF_POS @ R.T, rtol=0, atol=1e-9)
    assert np.isclose(energy(P, V, MASS), energy(REF_POS, REF_VEL, MASS), rtol=1e-10, atol=0)
