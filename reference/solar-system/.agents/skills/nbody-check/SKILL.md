---
name: nbody-check
description: Check the solar-system N-body simulation. Use when asked to check, validate or verify the simulation, or after changing physics or integrators. Runs the pytest suite, remakes energy_error.png and reports pass or fail with the measured numbers.
---

# nbody-check

From the project root, run:

    .venv/bin/python .agents/skills/nbody-check/scripts/check.py

It prints one line per check (measured value, required value, PASS/FAIL), the pytest summary,
the max energy error of each integrator over 200 years, and an overall verdict.

Report to the user: the overall verdict, a short table of the checks with their numbers, and the
path `energy_error.png`. If anything fails, quote the failing line and the pytest failure; do not
edit code or loosen tolerances as part of the check.
