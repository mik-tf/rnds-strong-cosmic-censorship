# Draws figures/box.png, figures/plane.png and intro/figures/strip.png.
# Inputs: certificate/box_tiles.txt (the certified tiles) and certificate/chebyshev/box_modes.py
# (floating-point mode values, which illustrate the theorem and are not part of its proof).
# Needs matplotlib, numpy, scipy and the Latin Modern fonts of TeX Live.
import os, random, sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import Rectangle

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "certificate", "chebyshev"))
import box_modes as bm

for f in ("lmroman10-regular.otf", "lmroman10-bold.otf", "lmroman10-italic.otf"):
    p = os.path.join("/usr/share/texmf/fonts/opentype/public/lm", f)
    if os.path.exists(p):
        font_manager.fontManager.addfont(p)
plt.rcParams.update({"font.family": ["Latin Modern Roman", "serif"], "mathtext.fontset": "cm", "font.size": 10,
                     "axes.linewidth": 0.8, "savefig.dpi": 300, "axes.unicode_minus": True})
BLUE, RED, GREY, GOLD = "#1f4e79", "#a02020", "#555555", "#b36b00"
A0, A1, C0, C1 = 0.9495, 0.9505, 1.99, 2.01


def kratio(a, c):
    return (c - a) * (2 * a + 1 + c) / (a * a * (c - 1) * (2 + a + c))


def points():
    pts = [(a, c) for a in (A0, 0.95, A1) for c in (C0, 2.0, C1)]
    rng = random.Random(21)
    for _ in range(12):
        a = rng.uniform(A0, A1)
        pts.append((a, rng.uniform(C0, C1)))
    return pts


def box_axes(ax):
    ax.set_xlim(A0 - 0.00004, A1 + 0.00004)
    ax.set_ylim(C0 - 0.0008, C1 + 0.0008)
    ax.set_xticks([0.9495, 0.95, 0.9505], ["0.9495", "0.9500", "0.9505"])
    ax.set_yticks([1.99, 1.995, 2.0, 2.005, 2.01])
    ax.set_xlabel(r"$r_-/r_+$")
    ax.set_ylabel(r"$r_c/r_+$")


def fig_box():
    tiles = [l.split() for l in open(os.path.join(ROOT, "certificate", "box_tiles.txt")) if l.strip()]
    assert len(tiles) == 382
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(7.0, 3.7))
    # one style for each of the three tile sizes; smallest first, so that larger tiles lie on top
    style = {200: ("#9db8d2", 0.45), 50: ("#4f7fae", 0.8), 8: (BLUE, 1.7)}
    count = {}
    for t in tiles:
        count[t[4]] = count.get(t[4], 0) + 1
    ax.add_patch(Rectangle((A0, C0), A1 - A0, C1 - C0, fc=BLUE, alpha=0.07, ec="none"))
    for n in (200, 50, 8):
        seen = set()
        for a0, a1, c0, c1, part in tiles:
            if count[part] == n and (a0, a1, c0, c1) not in seen:
                seen.add((a0, a1, c0, c1))
                a0, a1, c0, c1 = map(float, (a0, a1, c0, c1))
                ax.add_patch(Rectangle((a0, c0), a1 - a0, c1 - c0, fill=False, ec=style[n][0], lw=style[n][1]))
        assert len(seen) == n
    ax.plot(0.95, 2.0, "D", ms=7, mfc=GOLD, mec="white", mew=1.0, zorder=6)
    box_axes(ax)
    ax.set_title("(a) the certified box and its tiles", fontsize=10)

    a = np.linspace(A0, A1, 121)
    c = np.linspace(C0, C1, 121)
    AA, CC = np.meshgrid(a, c)
    Z = 0.8 * kratio(AA, CC)
    assert 0.9195 < Z.min() and Z.max() < 0.9235
    bx.contourf(AA, CC, Z, levels=np.linspace(0.9195, 0.9235, 9), cmap="Blues", alpha=0.3)
    cs = bx.contour(AA, CC, Z, levels=[0.920, 0.921, 0.922, 0.923], colors=BLUE, linewidths=0.8)
    # one label on each of the three long contours, away from the marked point
    bx.clabel(cs, levels=[0.920, 0.921, 0.922], fmt="%.3f", fontsize=8.5, inline=True, inline_spacing=5,
              manual=[(0.95043, 2.005), (0.95022, 1.9945), (0.94972, 2.0025)])
    bx.add_patch(Rectangle((A0, C0), A1 - A0, C1 - C0, fill=False, ec=BLUE, lw=1.7))
    bx.plot(0.95, 2.0, "D", ms=7, mfc=GOLD, mec="white", mew=1.0, zorder=6)
    box_axes(bx)
    bx.set_title(r"(b) $\frac{4}{5}\,\kappa_-/\kappa_+$, below $1$ on the box", fontsize=10)

    h = [plt.Line2D([], [], color=style[n][0], lw=style[n][1] + 0.4) for n in (8, 50, 200)]
    h.append(plt.Line2D([], [], ls="", marker="D", ms=7, mfc=GOLD, mec="white"))
    fig.tight_layout(rect=(0, 0.12, 1, 1), w_pad=2.5)
    fig.legend(h, [r"$2\times4$ tiles", r"$5\times10$ tiles", r"$10\times20$ tiles", r"the point $(19/20,\,1,\,2)$"],
               loc="lower center", ncol=4, frameon=False, fontsize=9.5)
    fig.savefig(os.path.join(HERE, "box.png"))


def plane(ax, data, xmax, ymax, lmax):
    ax.axhspan(-0.8, 0, color=BLUE, alpha=0.16, lw=0)
    ax.axhline(0, color="black", lw=0.8)
    ax.axhline(-0.8, color=BLUE, lw=1.6)
    for l, x, y in data:
        for s in {x, -x}:
            ax.plot(s, -y, "x", color=RED, ms=5, mew=1.0)
    ax.plot(0, 0, "o", color="black", ms=6.5, zorder=6, clip_on=False)
    ax.set_xlim(-xmax, xmax)
    ax.set_ylim(-ymax, 0.32)
    ax.set_xlabel(r"$\mathrm{Re}\,\omega\,/\,\kappa_-$")
    ax.set_ylabel(r"$\mathrm{Im}\,\omega\,/\,\kappa_-$")


def mode_data(pts, lmax):
    out = []
    for a, c in pts:
        km = bm.geom(a, c)[4]
        for l in range(lmax + 1):
            out += [(l, x / km, y, a) for y, x in bm.modes(l, a, c)]
    return out


def fig_plane():
    pts = points()
    data = mode_data(pts, 3)
    lows = [(a, min(d[2] for d in mode_data([(a, c)], 1))) for a, c in pts]
    assert abs(min(v for _, v in lows) - 0.8982) < 6e-5
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(7.0, 3.7), gridspec_kw={"width_ratios": [1.12, 1]})
    plane(ax, [d[:3] for d in data], 43, 3.05, 3)
    ax.axhline(-0.5, color=GREY, lw=1.0, ls=(0, (5, 3)))
    ax.axhline(-0.6, color=GOLD, lw=1.0, ls=(0, (1, 1.5)))
    for l in (1, 2, 3):
        x = np.mean([d[1] for d in data if d[0] == l])
        for s in (1, -1):
            ax.text(s * x, -2.84, rf"$\ell={l}$", ha="center", va="center", fontsize=8.5)
    ax.text(3.0, -0.98, r"$\ell=0$", va="center", fontsize=9)
    ax.text(3.0, -1.81, r"$\ell=0$", va="center", fontsize=9)
    ax.text(2.6, 0.15, r"$\omega=0$, $\ell=0$", va="center", fontsize=9)
    ax.text(-41, -0.25, "no other mode", va="center", fontsize=9.5, color=BLUE)
    ax.set_title("(a) modes at 21 points of the box", fontsize=10)

    bx.axhspan(-0.8, 0, color=BLUE, alpha=0.16, lw=0)
    bx.axhline(0, color="black", lw=0.8)
    bx.axhline(-0.8, color=BLUE, lw=1.6)
    bx.axhline(-0.5, color=GREY, lw=1.0, ls=(0, (5, 3)))
    bx.plot([a for a, _ in lows], [-v for _, v in lows], "x", color=RED, ms=5.5, mew=1.1)
    bx.plot([0.95], [-0.6], "D", ms=7, mfc=GOLD, mec="white", mew=1.0, zorder=6)
    xl = A0 + 0.00002
    bx.text(xl, -0.455, r"threshold $1/2$", va="center", fontsize=9.5, color=GREY)
    bx.text(0.95005, -0.6, r"$3/5$ at one point", va="center", fontsize=9.5, color=GOLD)
    bx.text(xl, -0.75, r"$4/5$ on the whole box", va="center", fontsize=9.5, color=BLUE)
    bx.text(xl, -0.965, r"lowest nonzero mode, 21 points", va="center", fontsize=9.5, color=RED)
    bx.set_xlim(A0 - 0.00004, A1 + 0.00004)
    bx.set_ylim(-1.04, 0.05)
    bx.set_yticks([0, -0.2, -0.4, -0.6, -0.8, -1.0])
    bx.set_xticks([0.9495, 0.95, 0.9505], ["0.9495", "0.9500", "0.9505"])
    bx.set_xlabel(r"$r_-/r_+$")
    bx.set_ylabel(r"$\mathrm{Im}\,\omega\,/\,\kappa_-$")
    bx.set_title("(b) depth of the free strip", fontsize=10)
    fig.tight_layout(w_pad=2.0)
    fig.savefig(os.path.join(HERE, "plane.png"))


def fig_intro():
    data = [d[:3] for d in mode_data([(0.95, 2.0)], 2)]
    fig, ax = plt.subplots(figsize=(6.4, 3.7))
    plane(ax, data, 31, 3.05, 2)
    ax.axhline(-0.5, color=GREY, lw=1.1, ls=(0, (5, 3)))
    ax.text(-30, -0.38, r"needed: $1/2$", va="center", fontsize=10, color=GREY)
    ax.text(-30, -0.68, r"proved: $4/5$", va="center", fontsize=10, color=BLUE)
    ax.text(1.4, 0.16, "the constant, which does not fade", va="center", fontsize=10)
    ax.text(1.4, -0.98, "slowest fading tone", va="center", fontsize=10, color=RED)
    for l, x in [(d[0], d[1]) for d in data if d[0] > 0]:
        for s in (1, -1):
            ax.text(s * x, -2.8, rf"$\ell={l}$", ha="center", va="center", fontsize=10)
    ax.set_xlabel("pitch of the tone (in units of the inner horizon's surface gravity)")
    ax.set_ylabel("height: lower fades faster")
    fig.tight_layout()
    os.makedirs(os.path.join(ROOT, "intro", "figures"), exist_ok=True)
    fig.savefig(os.path.join(ROOT, "intro", "figures", "strip.png"))


if __name__ == "__main__":
    fig_box()
    fig_plane()
    fig_intro()
