# /// script
# dependencies = ["pyyaml"]
# ///
"""Draw docs/figures/talk-capability-trend.svg from METR's Time Horizons v1.1 results.

    uv run scripts/metr_figure.py

Adapted from the capability slide of Cail Daley's talks (make_metr_svg.py in the IAP deck),
in the same pencil-and-wash style as the other talk figures (see deck_svg.py).
Data: scripts/data/metr_time_horizons_v1_1.yaml, from https://metr.org/time-horizons/.
"""
import math
from datetime import datetime
from pathlib import Path

import yaml

from deck_svg import MEDIA, STYLE

HERE = Path(__file__).resolve().parent
DATA = yaml.safe_load((HERE / "data" / "metr_time_horizons_v1_1.yaml").read_text())
OUT = HERE.parent / "docs" / "figures" / "talk-capability-trend.svg"

W, H = 1200, 700
L, R, T, B = 190, 1150, 40, 590
t0, t1 = datetime(2023, 1, 1).timestamp(), datetime(2026, 7, 1).timestamp()
y_min, y_max = 1.0, 2880.0  # minutes


def ts(d):
    return datetime.strptime(str(d), "%Y-%m-%d").timestamp()


def sx(t):
    return L + (t - t0) / (t1 - t0) * (R - L)


def sy(minutes):
    m = min(max(minutes, y_min), y_max)
    return B - math.log(m / y_min) / math.log(y_max / y_min) * (B - T)


points = []
for name, e in DATA["results"].items():
    p50 = e["metrics"]["p50_horizon_length"]
    t = ts(e["release_date"])
    if t < t0 or float(p50["estimate"]) < y_min:
        continue
    points.append((name, t, *(float(p50[k]) for k in ("estimate", "ci_low", "ci_high"))))

# Trend wash: least-squares line in log2(minutes) against time, fitted to the points the
# suite can still measure (central estimate under 16 h); the label quotes METR's own fit.
fit = [(t, math.log2(est)) for _, t, est, _, _ in points if est < 16 * 60]
n = len(fit)
mt = sum(t for t, _ in fit) / n
my = sum(y for _, y in fit) / n
slope = sum((t - mt) * (y - my) for t, y in fit) / sum((t - mt) ** 2 for t, _ in fit)
doubling_days = DATA["doubling_time_in_days"]["from_2023_on"]["point_estimate"]


def trend(t, dex=0.0):
    return 2 ** (my + slope * (t - mt)) * 10 ** dex


s = []
# Grid and y labels
for val, lbl in [(1, "1 min"), (15, "15 min"), (60, "1 hour"), (480, "8 hours"), (2880, "2 days")]:
    y = sy(val)
    s.append(f'<line x1="{L}" y1="{y:.1f}" x2="{R}" y2="{y:.1f}" class="stroke-rule pencil" stroke-width="2"/>')
    s.append(f'<text x="{L - 16}" y="{y + 11:.1f}" text-anchor="end" font-size="32" class="fill-muted">{lbl}</text>')
for yr in (2023, 2024, 2025, 2026):
    x = sx(ts(f"{yr}-01-01"))
    s.append(f'<line x1="{x:.1f}" y1="{B}" x2="{x:.1f}" y2="{B + 10}" class="stroke-ink" stroke-width="2"/>')
    s.append(f'<text x="{x:.1f}" y="{B + 46}" text-anchor="middle" font-size="32" class="fill-muted">{yr}</text>')
s.append(f'<line x1="{L}" y1="{T}" x2="{L}" y2="{B}" class="stroke-ink pencil" stroke-width="2.6"/>')
s.append(f'<line x1="{L}" y1="{B}" x2="{R}" y2="{B}" class="stroke-ink pencil" stroke-width="2.6"/>')
s.append(f'<text x="{(L + R) / 2:.0f}" y="{B + 92}" text-anchor="middle" font-size="32" class="fill-muted">Model release date</text>')
s.append(f'<text transform="translate(40 {(T + B) / 2:.0f}) rotate(-90)" text-anchor="middle" font-size="32" '
         f'class="fill-ink">Task length for a human expert</text>')

# Trend wash: the fitted doubling, a factor of three either side
ta, tb = t0 + 0.02 * (t1 - t0), ts("2026-05-15")
band = [(sx(ta), sy(trend(ta, -0.48))), (sx(tb), sy(trend(tb, -0.48))),
        (sx(tb), sy(trend(tb, 0.48))), (sx(ta), sy(trend(ta, 0.48)))]
s.append('<polygon points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in band)
         + '" class="fill-sky wash" opacity="0.65"/>')

# METR's reference tasks, read off METR's own chart, in the empty corners
for mins, lbl, right in [(240, "train an adversarially robust image model", False),
                         (48, "train a classifier", False), (10, "find a fact on the web", False),
                         (1.8, "count words in a passage", True)]:
    y = sy(mins)
    x0, x1, xt, anchor = (R - 14, R, R - 22, "end") if right else (L, L + 14, L + 22, "start")
    s.append(f'<line x1="{x0}" y1="{y:.1f}" x2="{x1}" y2="{y:.1f}" class="stroke-muted" stroke-width="1.6"/>')
    s.append(f'<text x="{xt}" y="{y + 10:.1f}" text-anchor="{anchor}" font-size="27" font-style="italic" class="fill-muted">{lbl}</text>')

# Points with 95% intervals; the suite saturates at the top
for name, t, est, lo, hi in points:
    x, y = sx(t), sy(est)
    s.append(f'<line x1="{x:.1f}" y1="{sy(lo):.1f}" x2="{x:.1f}" y2="{sy(hi):.1f}" class="stroke-accent" stroke-width="2.4" opacity="0.5"/>')
    if hi > y_max:
        s.append(f'<path d="M {x - 6:.1f} {T + 10} L {x:.1f} {T} L {x + 6:.1f} {T + 10}" class="fill-none stroke-accent" stroke-width="2"/>')
    s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7.5" class="fill-accent pen"/>')

s.append(f'<text x="{sx(ts("2024-09-01")):.0f}" y="{sy(4):.0f}" font-size="34" class="fill-cobalt">'
         f'doubling every {doubling_days:.0f} days</text>')

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" '
       'aria-label="Length of tasks, in human-expert time, that AI agents complete with 50% '
       'reliability, by model release date from 2023 to 2026, on a logarithmic axis from one minute '
       f'to two days. The points rise along a straight line: a doubling every {doubling_days:.0f} days.">\n'
       f"<defs>\n<style>\n{STYLE}\n</style>\n{MEDIA}\n</defs>\n" + "\n".join(s) + "\n</svg>\n")
OUT.write_text(svg)
print(f"wrote {OUT}: {len(points)} models; fitted doubling {1 / slope / 86400:.0f} d, "
      f"METR's {doubling_days:.0f} d")
