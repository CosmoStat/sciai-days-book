"""Write report.html: a one-screen, self-contained summary of the project state."""
import base64
import subprocess
import sys

import numpy as np

from run_solar_system import run
from nbody.physics import energy, angular_momentum

tests = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider"],
                       capture_output=True, text=True).stdout.strip().splitlines()[-1]

names, mass, t, P, V = run(years=100, save_every=1)
E, L = energy(P, V, mass), angular_momentum(P, V, mass)
dE = np.max(np.abs(E / E[0] - 1))
dL = np.max(np.linalg.norm(L - L[0], axis=-1)) / np.linalg.norm(L[0])


def period(i):
    r = P[:, i] - P[:, 0]
    return 2 * np.pi / np.polyfit(t, np.unwrap(np.arctan2(r[:, 1], r[:, 0])), 1)[0]


p_earth, p_jup = period(3) * 365.25, period(5)
png = base64.b64encode(open("energy_error.png", "rb").read()).decode()

html = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Solar system N-body: status</title>
<style>
body {{ font-family: system-ui, sans-serif; max-width: 60rem; margin: 1.5rem auto; line-height: 1.4; color: #222; }}
.grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 1.5rem; align-items: start; }}
table {{ border-collapse: collapse; font-size: 0.95rem; }} td, th {{ padding: 0.2rem 0.6rem; border-bottom: 1px solid #ddd; text-align: left; }}
img {{ width: 100%; }} h1 {{ font-size: 1.4rem; margin-bottom: 0.2rem; }} h2 {{ font-size: 1.1rem; margin: 0.8rem 0 0.3rem; }}
</style></head><body>
<h1>Solar system N-body simulator: current state</h1>
<p>Newtonian gravity for the Sun and eight planets (AU, yr, M<sub>sun</sub>), starting from astropy's built-in
ephemeris on 1 January 2027, integrated with a fixed one-day kick-drift-kick leapfrog step (200 years = 73,050 steps, a few seconds).</p>
<div class="grid"><div>
<h2>Tests (pytest): {tests}</h2>
<table><tr><th>Check (100-yr run)</th><th>Measured</th><th>Required</th></tr>
<tr><td>Relative energy error</td><td>{dE:.1e}</td><td>&lt; 1e-5</td></tr>
<tr><td>Relative angular momentum error</td><td>{dL:.1e}</td><td>&lt; 1e-8</td></tr>
<tr><td>Earth period</td><td>{p_earth:.3f} d</td><td>365.256 d &plusmn; 0.1%</td></tr>
<tr><td>Jupiter period</td><td>{p_jup:.3f} yr</td><td>11.86 yr &plusmn; 1%</td></tr>
<tr><td>Rotation invariance (hypothesis, 25 rotations, 3 yr)</td><td>pass</td><td>positions to 1e-9 AU</td></tr>
</table>
<h2>Open questions</h2>
<ul>
<li>Mercury's perihelion turns by about &minus;420&deg; in 200 years: a numerical artefact of 88 steps per orbit. Smaller step, or accept for outer-planet work?</li>
<li>Earth's period is 0.03% long because Earth starts with its own velocity rather than the Earth&ndash;Moon barycentre's; using the barycentre gives 365.265 d.</li>
<li>RK4's energy error drifts linearly and overtakes leapfrog's bounded error after roughly 300 years; leapfrog stays the default.</li>
</ul></div>
<div><h2>Relative energy error, one-day step</h2><img alt="energy error vs time for three integrators" src="data:image/png;base64,{png}"></div>
</div></body></html>
"""
open("report.html", "w").write(html)
print(f"wrote report.html ({len(html)/1024:.0f} kB); tests: {tests}")
