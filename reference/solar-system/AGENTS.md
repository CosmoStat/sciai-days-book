# Solar system N-body simulator
Setup: `uv venv && uv pip install -r requirements.txt`. Run: `uv run python run_solar_system.py` (200 yr, Sun + 8 planets) or `uv run python two_body.py`.
Units: AU, years, solar masses; G = 4 pi^2. Positions are barycentric, ecliptic frame (x-y = orbital plane).
Layout: `nbody/physics.py` forces and conserved quantities, `nbody/integrators.py` fixed-step integrators, `nbody/ephemeris.py` initial conditions (astropy built-in ephemeris, 1 Jan 2027 TDB).
Add physics by writing an `accel(pos, mass)` function and summing it with `gravity` via `physics.combine`.
Test: `uv run pytest` (energy, angular momentum, Earth/Jupiter periods, rotation invariance). To check the simulation, follow the skill in `.agents/skills/nbody-check/SKILL.md`.
Do not change: the units, the fixed one-day step, the leapfrog default, or the 1 Jan 2027 start date without being asked.
Laptop only: single-process Python, runs take seconds; no multiprocessing.
