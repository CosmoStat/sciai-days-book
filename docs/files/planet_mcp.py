# /// script
# requires-python = ">=3.11"
# dependencies = ["mcp>=2,<3", "astropy", "numpy"]
# ///
"""MCP server (stdio) giving heliocentric planet states from astropy's built-in ephemeris."""
from typing import Literal

import astropy.units as u
import numpy as np
from astropy.coordinates import get_body_barycentric_posvel
from astropy.coordinates.matrix_utilities import rotation_matrix
from astropy.time import Time
from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError

TO_ECLIPTIC = rotation_matrix(23.4392911 * u.deg, "x")  # J2000 mean obliquity

Planet = Literal["mercury", "venus", "earth", "mars", "jupiter", "saturn", "uranus", "neptune"]

mcp = MCPServer("planets")


@mcp.tool()
def planet_state(planet: Planet, date: str) -> dict[str, str | list[float]]:
    """Heliocentric position [AU] and velocity [AU/yr] of a planet.

    `date` is ISO 8601 (e.g. "2027-01-01" or "2027-01-01T12:00:00"), read as TDB.
    Vectors are [x, y, z] in the J2000 ecliptic frame. The ephemeris is approximate;
    it is calibrated for 1900-2100 (Earth) and 1000-3000 (other planets).
    """
    try:
        t = Time(date, scale="tdb")
    except ValueError:
        raise ToolError(f"date {date!r} is not ISO 8601, e.g. 2027-01-01") from None
    body = get_body_barycentric_posvel(planet, t, ephemeris="builtin")
    sun = get_body_barycentric_posvel("sun", t, ephemeris="builtin")
    pos, vel = (
        TO_ECLIPTIC @ np.array((b.xyz - s.xyz).to_value(unit))
        for b, s, unit in zip(body, sun, (u.AU, u.AU / u.yr))
    )
    return {
        "planet": planet,
        "date_tdb": t.isot,
        "position_au": pos.tolist(),
        "velocity_au_per_yr": vel.tolist(),
    }


if __name__ == "__main__":
    mcp.run()
