# Handoff

## What this project does
Newtonian N-body simulation of the Sun and eight planets in units of AU, years and solar masses (G = 4 pi^2).
`two_body.py` integrates Sun + Earth on a circular 1 AU orbit for 3 years (`orbit.png`).
`run_solar_system.py` starts from astropy's built-in ephemeris on 1 Jan 2027, integrates 200 years with a
fixed one-day leapfrog step (73,050 steps, ~3 s) and plots the orbits from above with an inner-planet inset (`solar_system.png`).

## State
Working. Over 200 years: max relative energy error 2.7e-6, angular momentum error 1.9e-14.
No test suite yet. Mercury's perihelion drifts by about -420 degrees in 200 years (the thick orange ring in
the inset); the real precession is about +0.3 degrees, so this is a numerical artefact of the one-day step
(only 88 steps per Mercury orbit), not physics.

## Decisions and why
- Leapfrog (kick-drift-kick): simple, symplectic, so energy error stays bounded instead of drifting.
- Package `nbody/` split into physics, integrators and ephemeris; forces are `accel(pos, mass)` functions
  combined with `physics.combine`, so new physics is a new function, not an edit to the integrator.
- Coordinates rotated from ICRS (equatorial) to the ecliptic so "seen from above" means the orbital plane.
- Centre-of-mass position and velocity removed at start, so the system does not drift.
- Masses are DE440 GM ratios; the Moon is not included (Earth mass alone).

## Next step
Write pytest tests for energy and angular momentum conservation and for Earth's and Jupiter's orbital
periods, before adding new physics. Then decide whether Mercury needs a smaller step.
