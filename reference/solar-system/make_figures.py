"""Book figures, re-rendered from the .npz files written by the participant-style runs."""
import sys
from pathlib import Path

import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt

SOLAR = Path(sys.argv[1])
OUT = Path(sys.argv[2])
OUT.mkdir(exist_ok=True)

INK, MUTED, GRID = "#1f1f1f", "#6b6b6b", "#d9d9d9"
SUN = "#2b2b2b"
PLANET = {  # validated categorical palette, fixed slot order by distance from the Sun
    "mercury": "#257de0", "venus": "#f47230", "earth": "#00b894", "mars": "#f2a600",
    "jupiter": "#ee7fac", "saturn": "#008a17", "uranus": "#6a4ce2", "neptune": "#ec4647",
}
DPI = 200

mpl.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Helvetica Neue", "Helvetica", "Arial", "DejaVu Sans"],
    "font.size": 11, "axes.labelsize": 11, "xtick.labelsize": 9.5, "ytick.labelsize": 9.5,
    "text.color": INK, "axes.labelcolor": INK, "axes.edgecolor": MUTED,
    "xtick.color": MUTED, "ytick.color": MUTED, "xtick.labelcolor": INK, "ytick.labelcolor": INK,
    "axes.spines.top": False, "axes.spines.right": False, "axes.linewidth": 0.8,
    "xtick.major.width": 0.8, "ytick.major.width": 0.8, "xtick.direction": "out",
    "figure.facecolor": "white", "axes.facecolor": "white", "savefig.facecolor": "white",
    "mathtext.fontset": "custom", "mathtext.rm": "Helvetica Neue", "mathtext.it": "Helvetica Neue:italic",
})


def sun(ax, label=True, size=7):
    ax.plot(0, 0, "o", ms=size, color=SUN, zorder=5)
    if label:
        ax.annotate("Sun", (0, 0), xytext=(6, -12), textcoords="offset points", fontsize=9, color=MUTED)


def label_at(ax, x, y, text, color_ink=INK, **kw):
    ax.text(x, y, text, fontsize=9.5, color=color_ink, ha="center", va="center",
            bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none"), **kw)


def save(fig, name):
    fig.savefig(OUT / name, dpi=DPI)
    plt.close(fig)
    print("wrote", OUT / name)


# 1. Two-body orbit ---------------------------------------------------------------------------
d = np.load(SOLAR / "two_body.npz")
P = d["P"]
r = P[:, 1] - P[:, 0]
fig, ax = plt.subplots(figsize=(8, 7.2))
ax.plot(r[:, 0], r[:, 1], color=PLANET["earth"], lw=2)
ax.plot(r[0, 0], r[0, 1], "o", ms=8, color=PLANET["earth"], mec="white", mew=1.5, zorder=6)
ax.annotate("Earth at t = 0", (r[0, 0], r[0, 1]), xytext=(-12, 10), textcoords="offset points",
            ha="right", fontsize=10)
label_at(ax, 0.0, 0.62, "3 years, 1096 one-day leapfrog steps\nradius stays within 1.5×10⁻⁴ AU of 1 AU",
         color_ink=MUTED)
sun(ax)
ax.set_aspect("equal")
ax.set_xlim(-1.25, 1.25)
ax.set_ylim(-1.15, 1.15)
ax.set_xlabel("x [AU]")
ax.set_ylabel("y [AU]")
fig.tight_layout()
save(fig, "thread-01-two-body.png")

# 2. Solar system with inner-planet zoom ---------------------------------------------------------
d = np.load(SOLAR / "solar_system.npz")
names, P = list(d["names"]), d["P"]
helio = P - P[:, :1]
fig = plt.figure(figsize=(8, 5.6))
gs = fig.add_gridspec(1, 2, width_ratios=[1.55, 1], wspace=0.08)
ax, inset = fig.add_subplot(gs[0]), fig.add_subplot(gs[1])
for i, name in enumerate(names[1:], 1):
    ax.plot(helio[:, i, 0], helio[:, i, 1], color=PLANET[name], lw=1.0 if i > 4 else 0.6)
for name, ang in [("jupiter", 120), ("saturn", 125), ("uranus", 130), ("neptune", 135)]:
    i = names.index(name)
    a = np.mean(np.linalg.norm(helio[:, i, :2], axis=1))
    label_at(ax, a * np.cos(np.radians(ang)), a * np.sin(np.radians(ang)), name.capitalize())
sun(ax, label=False, size=3)
ax.set_aspect("equal")
ax.set_xlim(-32, 32)
ax.set_ylim(-32, 32)
ax.set_xlabel("x [AU]")
ax.set_ylabel("y [AU]")
ax.set_title("Sun and eight planets, 200 years from 1 Jan 2027", fontsize=10.5, loc="left", color=INK)
for i, name in enumerate(names[1:5], 1):
    inset.plot(helio[:, i, 0], helio[:, i, 1], color=PLANET[name], lw=0.6)
for name, y in {"Venus": 0.72, "Earth": -0.99, "Mars": 1.48}.items():
    label_at(inset, 0, y, name)
label_at(inset, 0, -0.03, "Mercury")
inset.plot(0, 0, "o", ms=2.5, color=SUN)
inset.set_xlim(-1.7, 1.7)
inset.set_ylim(-1.7, 1.7)
inset.set_aspect("equal")
inset.set_xticks([-1, 0, 1])
inset.set_yticks([-1, 0, 1])
inset.set_xlabel("x [AU]")
inset.set_title("inner planets", fontsize=10.5, loc="left", color=INK)
inset.text(0, -2.45, "Mercury's ring is the one-day step:\nits perihelion drifts −420° in 200 yr", fontsize=8.5,
           color=MUTED, ha="center", va="top")
fig.subplots_adjust(left=0.08, right=0.98, top=0.93, bottom=0.12)
save(fig, "thread-02-solar-system.png")

# 3. Energy error ----------------------------------------------------------------------------------
d = np.load(SOLAR / "energy_error.npz")
t = d["t"]
fig, ax = plt.subplots(figsize=(8, 5))
colors = {"euler": "#257de0", "leapfrog": "#f47230", "rk4": "#00b894"}
ax.plot(t[1:], d["euler"][1:], color=colors["euler"], lw=2)
# leapfrog oscillates with Mercury's 88-day period: show the range within each 1-year bin
lf = d["leapfrog"][1:]
tb = t[1:]
nb = int(tb[-1])
idx = np.minimum((tb).astype(int), nb - 1)
lo = np.array([lf[idx == k].min() for k in range(nb)])
hi = np.array([lf[idx == k].max() for k in range(nb)])
tc = np.arange(nb) + 0.5
ax.plot(tc, hi, color=colors["leapfrog"], lw=2)
ax.plot(t[1:], d["rk4"][1:], color=colors["rk4"], lw=2)
ax.set_yscale("log")
ax.set_ylim(1e-8, 1)
ax.set_xlim(0, 200)
ax.set_xlabel("time [yr]")
ax.set_ylabel("|relative energy error|")
ax.grid(axis="y", color=GRID, lw=0.5, which="major")
ax.text(198, 0.5, "forward Euler", color=INK, ha="right", va="top", fontsize=10.5)
ax.text(198, 5e-6, "leapfrog (ours): bounded", ha="right", va="bottom", fontsize=10.5)
ax.text(198, 6e-7, "RK4: drifts upward", ha="right", va="top", fontsize=10.5)
ax.text(198, 1.5e-8, "Sun + 8 planets, one-day step. Leapfrog curve: largest error within each year\n(it oscillates with Mercury's 88-day orbit)",
        fontsize=8.5, color=MUTED, va="bottom", ha="right")
fig.tight_layout()
save(fig, "thread-03-energy-error.png")

# 4. Dark matter halo ------------------------------------------------------------------------------
d = np.load(SOLAR / "dark_matter.npz")
rho = float(d["rho"])
fig, ax = plt.subplots(figsize=(8, 7.4))
ax.plot(d["no_halo"][:, 0], d["no_halo"][:, 1], color="#9a9a9a", lw=1.5)
r = d["halo"]
ax.plot(r[:, 0], r[:, 1], color=PLANET["neptune"], lw=1.8)
ax.plot(r[0, 0], r[0, 1], "o", ms=7, color=INK, zorder=6)
ax.annotate("start, 1 Jan 2027", (r[0, 0], r[0, 1]), xytext=(-8, -16), textcoords="offset points",
            ha="right", fontsize=9.5)
label_at(ax, -24, 24, "no halo:\nnear-circular Kepler orbit", color_ink=MUTED)
label_at(ax, 0, -6, "with halo: ρ = 10⁻⁵ solar masses per AU³\n(≈ 8×10¹² × the local dark matter density)\nperihelion turns ≈ −100° per orbit")
sun(ax)
ax.set_aspect("equal")
ax.set_xlim(-33, 33)
ax.set_ylim(-33, 33)
ax.set_xlabel("x [AU]")
ax.set_ylabel("y [AU]")
fig.tight_layout()
save(fig, "thread-04-dark-matter.png")

# 5. Passing black hole ----------------------------------------------------------------------------
d = np.load(SOLAR / "black_hole.npz")
names, b = list(d["names"]), float(d["b"])
fig, ax = plt.subplots(figsize=(8, 7.2))
for key, style in [("P_without", dict(color="#b5b5b5", lw=1.0)), ("P_with", None)]:
    Pk = d[key]
    for name in ["jupiter", "saturn", "uranus", "neptune"]:
        i = names.index(name)
        rr = Pk[:, i] - Pk[:, 0]
        ax.plot(rr[:, 0], rr[:, 1], **(style or dict(color=PLANET[name], lw=1.3)))
Pk = d["P_with"]
t = d["t"]
bh = Pk[:, 9] - Pk[:, 0]
ax.plot(bh[:, 0], bh[:, 1], color=INK, lw=1.4, ls=(0, (5, 3)))
k = np.argmin(np.linalg.norm(bh, axis=1))
ax.plot(bh[k, 0], bh[k, 1], "o", ms=6, color=INK)
ax.annotate(f"10 solar-mass black hole, 20 km/s\nclosest approach {np.linalg.norm(bh[k]):.0f} AU at t = {t[k]:.0f} yr",
            (bh[k, 0], bh[k, 1]), xytext=(10, 8), textcoords="offset points", fontsize=9.5, va="bottom")
ax.plot(0, 0, "o", ms=5, color=SUN, zorder=5)
for name, y in [("Jupiter", -5.2), ("Saturn", -9.6), ("Uranus", -19.4)]:
    label_at(ax, 0, y, name)
label_at(ax, 12, -39.5, "Neptune")
ax.text(90, -42, "grey: same 300 years without the black hole\n"
        "Neptune  a 30.1 to 31.7 AU,  e 0.009 to 0.16\n"
        "Uranus   a 19.2 to 18.9 AU,  e 0.046 to 0.056",
        fontsize=9, color=MUTED, va="bottom", ha="right")
ax.set_aspect("equal")
ax.set_xlim(-62, 92)
ax.set_ylim(-44, 90)
ax.set_xlabel("x [AU]")
ax.set_ylabel("y [AU]")
fig.tight_layout()
save(fig, "thread-05-black-hole.png")
