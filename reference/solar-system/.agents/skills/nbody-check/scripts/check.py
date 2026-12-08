"""Run the test suite, remake energy_error.png, and print pass/fail with the numbers."""
import subprocess
import sys

PY = sys.executable

pytest = subprocess.run([PY, "-m", "pytest", "-q", "-rf", "-p", "no:cacheprovider"],
                        capture_output=True, text=True)
summary = pytest.stdout.strip().splitlines()
failures = [line for line in summary if line.startswith("FAILED")]

measure = subprocess.run([PY, "-c", """
import numpy as np
from run_solar_system import run
from nbody.physics import energy, angular_momentum
names, mass, t, P, V = run(years=100, save_every=1)
E, L = energy(P, V, mass), angular_momentum(P, V, mass)
def period(i):
    r = P[:, i] - P[:, 0]
    return 2 * np.pi / np.polyfit(t, np.unwrap(np.arctan2(r[:, 1], r[:, 0])), 1)[0]
print(np.max(np.abs(E / E[0] - 1)))
print(np.max(np.linalg.norm(L - L[0], axis=-1)) / np.linalg.norm(L[0]))
print(period(3) * 365.25)
print(period(5))
"""], capture_output=True, text=True).stdout.split()[-4:]
dE, dL, p_earth, p_jup = map(float, measure)

checks = [
    ("energy error (100 yr)", f"{dE:.2e}", "< 1e-5", dE < 1e-5),
    ("angular momentum error (100 yr)", f"{dL:.2e}", "< 1e-8", dL < 1e-8),
    ("Earth period", f"{p_earth:.3f} d", "365.256 d +/- 0.1%", abs(p_earth / 365.256 - 1) < 1e-3),
    ("Jupiter period", f"{p_jup:.3f} yr", "11.86 yr +/- 1%", abs(p_jup / 11.86 - 1) < 1e-2),
]
for name, value, required, ok in checks:
    print(f"{'PASS' if ok else 'FAIL'}  {name:34s} {value:>12s}   required {required}")

print(f"pytest: {summary[-1]}")
for line in failures:
    print("  " + line)

plot = subprocess.run([PY, "energy_error.py"], capture_output=True, text=True)
for line in plot.stdout.splitlines():
    if "max |dE/E|" in line or "saved" in line:
        print(line)

passed = pytest.returncode == 0 and all(ok for *_, ok in checks) and plot.returncode == 0
print("OVERALL:", "PASS" if passed else "FAIL")
sys.exit(0 if passed else 1)
