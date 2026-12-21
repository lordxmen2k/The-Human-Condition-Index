#!/usr/bin/env python3
"""Draw the two cover plates for The Human Condition Index.

Style: blueprint (research/cover_draw.json, attempt 0). White line on a ground of
Prussian blue, a drawing grid, a sheet frame, and three exhibit drawings: the odds
curve of the poverty channel, the state of a unit, and the effect against baseline.
No lettering is baked into the plates; the type is set over them in LaTeX.
"""
import pathlib
import matplotlib
matplotlib.use("Agg")
matplotlib.rcParams["pdf.fonttype"] = 3
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import Rectangle, FancyArrowPatch

ROOT = pathlib.Path(__file__).resolve().parent.parent
FONTS = ROOT / "fonts"
for name in ("Archiv0-Regular.otf", "Archiv0-Medium.otf", "Archiv0-SemiBold.otf"):
    font_manager.fontManager.addfont(str(FONTS / name))
FAMILY = font_manager.FontProperties(fname=str(FONTS / "Archiv0-Regular.otf")).get_name()

BLUE = "#163A5F"
DEEP = "#0F2A45"
LINE = "#E9F1F6"
CYAN = "#8FC3E0"
TEAL = "#7FD3C4"

W, H = 6.0, 9.0


def page(bg=BLUE, grid=True, frame=True):
    fig = plt.figure(figsize=(W, H), dpi=300)
    fig.patch.set_facecolor(bg)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W)
    ax.set_ylim(0, H)
    ax.axis("off")
    ax.set_facecolor(bg)
    if grid:
        for i in range(1, 36):
            x = i * 0.17
            ax.plot([x, x], [0, H], color=LINE, lw=0.25, alpha=0.06, zorder=0)
            ax.plot([0, W], [x, x], color=LINE, lw=0.25, alpha=0.06, zorder=0)
    if frame:
        ax.add_patch(Rectangle((0.30, 0.30), W - 0.60, H - 0.60, fill=False,
                               ec=LINE, lw=0.7, alpha=0.55))
        ax.add_patch(Rectangle((0.35, 0.35), W - 0.70, H - 0.70, fill=False,
                               ec=LINE, lw=0.35, alpha=0.30))
        for cx, cy in [(0.30, 0.30), (W - 0.30, 0.30), (0.30, H - 0.30), (W - 0.30, H - 0.30)]:
            ax.plot([cx - 0.06, cx + 0.06], [cy, cy], color=LINE, lw=0.4, alpha=0.6)
            ax.plot([cx, cx], [cy - 0.06, cy + 0.06], color=LINE, lw=0.4, alpha=0.6)
    return fig, ax


def panel(ax, x0, y0, x1, y1, label):
    ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fill=True, fc=DEEP, alpha=0.55,
                           ec=LINE, lw=0.35, zorder=1))
    ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fill=False, ec=LINE, lw=0.4,
                           alpha=0.55, zorder=2))
    ax.text(x0 + 0.06, y1 - 0.10, label, color=CYAN, fontsize=4.6, family=FAMILY,
            va="top", ha="left", zorder=5, fontweight="medium")


def odds_panel(ax):
    x0, y0, x1, y1 = 0.55, 4.45, 2.85, 6.45
    panel(ax, x0, y0, x1, y1, "FIG. 1   THE POVERTY CHANNEL")
    ax0, ax1 = x0 + 0.34, x1 - 0.12
    ay0, ay1 = y0 + 0.28, y1 - 0.34
    ax.plot([ax0, ax1], [ay0, ay0], color=LINE, lw=0.4, alpha=0.8, zorder=3)
    ax.plot([ax0, ax0], [ay0, ay1], color=LINE, lw=0.4, alpha=0.8, zorder=3)
    for t in (10, 20, 30, 40, 50):
        x = ax0 + (t / 50.0) * (ax1 - ax0)
        ax.plot([x, x], [ay0, ay0 - 0.05], color=LINE, lw=0.35, alpha=0.7, zorder=3)
        ax.text(x, ay0 - 0.08, str(t), color=LINE, alpha=0.75, fontsize=3.6, family=FAMILY,
                ha="center", va="top", zorder=5)
    for v in (2, 6, 10, 14):
        y = ay0 + (v / 16.0) * (ay1 - ay0)
        ax.plot([ax0 - 0.04, ax0], [y, y], color=LINE, lw=0.35, alpha=0.7, zorder=3)
        ax.text(ax0 - 0.06, y, str(v), color=LINE, alpha=0.75, fontsize=3.6, family=FAMILY,
                ha="right", va="center", zorder=5)
    ps = [0.0625 + i * (0.5 - 0.0625) / 80 for i in range(81)]
    xs = [ax0 + (p / 0.5) * (ax1 - ax0) for p in ps]
    ys = [ay0 + min((1 - p) / p, 16.0) / 16.0 * (ay1 - ay0) for p in ps]
    ax.plot(xs, ys, color=LINE, lw=0.8, zorder=4)
    for p in (0.418, 0.230, 0.059):
        x = ax0 + (p / 0.5) * (ax1 - ax0)
        y = ay0 + min((1 - p) / p, 16.0) / 16.0 * (ay1 - ay0)
        ax.plot([x], [y], "o", ms=1.6, color=TEAL, zorder=6)
    ax.text((ax0 + ax1) / 2, y0 - 0.02 + 0.02, "share below the line, per cent",
            color=LINE, alpha=0.7, fontsize=3.8, family=FAMILY, ha="center", va="bottom", zorder=5)
    ax.text(x0 + 0.06, y0 + 0.10, "odds", color=LINE, alpha=0.7, fontsize=3.8,
            family=FAMILY, ha="left", va="bottom", zorder=5)


def state_panel(ax):
    x0, y0, x1, y1 = 3.15, 4.45, 5.45, 6.45
    panel(ax, x0, y0, x1, y1, "FIG. 2   THE STATE OF A UNIT")
    s = 0.40
    gx, gy = x0 + 0.34, y1 - 0.36 - 3 * s
    vals = {(0, 0): "0.60", (1, 1): "0.30", (2, 2): "0.10"}
    for i in range(3):
        for j in range(3):
            cxx, cyy = gx + j * s, gy + (2 - i) * s
            if (i, j) in vals:
                ax.add_patch(Rectangle((cxx, cyy), s, s, fc=LINE, alpha=0.82, ec="none", zorder=3))
                ax.text(cxx + s / 2, cyy + s / 2, vals[(i, j)], color=BLUE, fontsize=4.0,
                        family=FAMILY, ha="center", va="center", zorder=5)
            else:
                ax.add_patch(Rectangle((cxx, cyy), s, s, fill=False, ec=LINE, lw=0.3,
                                       alpha=0.5, zorder=3))
                if (i, j) in ((0, 1), (1, 0)):
                    ax.text(cxx + s / 2, cyy + s / 2, "0.05", color=LINE, alpha=0.8,
                            fontsize=3.4, family=FAMILY, ha="center", va="center", zorder=5)
    ax.text(x0 + 0.06, y0 + 0.10, "diagonal: the shares   off-diagonal: the coherence",
            color=LINE, alpha=0.7, fontsize=3.8, family=FAMILY, ha="left", va="bottom", zorder=5)


def gap_panel(ax):
    x0, y0, x1, y1 = 0.55, 1.95, 5.45, 3.95
    panel(ax, x0, y0, x1, y1, "FIG. 3   THE EFFECT AGAINST BASELINE")
    ax0, ax1 = x0 + 0.45, x1 - 0.25
    ay0, ay1 = y0 + 0.34, y1 - 0.44
    ax.plot([ax0, ax1], [ay0, ay0], color=LINE, lw=0.4, alpha=0.8, zorder=3)
    ax.plot([ax0, ax0], [ay0, ay1], color=LINE, lw=0.4, alpha=0.8, zorder=3)
    years = [2026, 2027, 2028, 2029, 2030]

    def X(y):
        return ax0 + (y - 2026) / 4.0 * (ax1 - ax0)
    for y in years:
        ax.plot([X(y), X(y)], [ay0, ay0 - 0.05], color=LINE, lw=0.35, alpha=0.7, zorder=3)
        ax.text(X(y), ay0 - 0.08, str(y), color=LINE, alpha=0.75, fontsize=3.6,
                family=FAMILY, ha="center", va="top", zorder=5)

    def Y(v):
        return ay0 + (v - 0.92) / 0.40 * (ay1 - ay0)
    for v, lab in ((1.0, "1.00"), (1.1, "1.10"), (1.2, "1.20"), (1.3, "1.30")):
        ax.plot([ax0 - 0.04, ax0], [Y(v), Y(v)], color=LINE, lw=0.35, alpha=0.7, zorder=3)
        ax.text(ax0 - 0.06, Y(v), lab, color=LINE, alpha=0.75, fontsize=3.6,
                family=FAMILY, ha="right", va="center", zorder=5)
    xs = [X(y) for y in years]
    ax.plot(xs, [Y(1.0 + 0.06 * (y - 2026)) for y in years], color=LINE, lw=1.0, zorder=4)
    ax.plot(xs, [Y(1.0 + 0.025 * (y - 2026)) for y in years], color=CYAN, lw=0.8,
            ls=(0, (3, 2)), zorder=4)
    ax.add_patch(FancyArrowPatch((X(2030) + 0.12, Y(1.10)), (X(2030) + 0.12, Y(1.24)),
                                 arrowstyle="<->", mutation_scale=4, color=TEAL, lw=0.7,
                                 zorder=6))
    ax.text(X(2030) + 0.19, Y(1.17), "E", color=TEAL, fontsize=4.4, family=FAMILY,
            va="center", ha="left", zorder=6)


def front():
    fig, ax = page()
    odds_panel(ax)
    state_panel(ax)
    gap_panel(ax)
    ax.text(0.36, 0.16, "DWG 2026-12-20   SHEET 1 OF 2", color=LINE, alpha=0.55,
            fontsize=3.4, family=FAMILY, ha="left", va="bottom")
    ax.text(W - 0.36, 0.16, "SCALE IN LOG ODDS", color=LINE, alpha=0.55, fontsize=3.4,
            family=FAMILY, ha="right", va="bottom")
    fig.savefig(ROOT / "figures" / "cover_front_art.pdf")
    plt.close(fig)


def back():
    fig, ax = page()
    # one large exhibit: the three channels as three traces feeding the Index
    x0, y0, x1, y1 = 0.55, 1.28, 5.45, 4.45
    panel(ax, x0, y0, x1, y1, "FIG. 4   THREE CHANNELS AND ONE EFFECT")
    ax0, ax1 = x0 + 0.55, x1 - 0.55
    ay0, ay1 = y0 + 0.55, y1 - 0.55
    ax.plot([ax0, ax0], [ay0, ay1], color=LINE, lw=0.4, alpha=0.5, zorder=3)
    ax.plot([ax0, ax1], [(ay0 + ay1) / 2, (ay0 + ay1) / 2], color=LINE, lw=0.4, alpha=0.25, zorder=3)
    ax.plot([ax0, ax1], [ay0, ay0], color=LINE, lw=0.4, alpha=0.8, zorder=3)
    ax.plot([ax0, ax1], [ay1, ay1], color=LINE, lw=0.4, alpha=0.8, zorder=3)
    tx = [ax0 + i * (ax1 - ax0) / 40 for i in range(41)]
    ax.plot(tx, [ay0 + (1 - (t - ax0) / (ax1 - ax0)) ** 2 * (ay1 - ay0) for t in tx],
            color=LINE, lw=0.9, zorder=4)
    ax.plot(tx, [ay0 + (ay1 - ay0) * (0.52 + 0.30 * ((t - ax0) / (ax1 - ax0)) ** 2) for t in tx],
            color=CYAN, lw=0.8, zorder=4)
    ax.plot(tx, [ay0 + (ay1 - ay0) * (0.48 + 0.22 * ((t - ax0) / (ax1 - ax0)) ** 0.6) for t in tx],
            color=TEAL, lw=0.8, ls=(0, (2, 1.5)), zorder=4)
    ax.text(ax0, ay1 + 0.10, "poverty", color=LINE, fontsize=4.0, family=FAMILY, ha="left", va="bottom")
    ax.text(ax0 + 1.8, ay1 + 0.10, "distribution", color=CYAN, fontsize=4.0, family=FAMILY,
            ha="left", va="bottom")
    ax.text(ax0 + 3.4, ay1 + 0.10, "wellbeing", color=TEAL, fontsize=4.0, family=FAMILY,
            ha="left", va="bottom")
    ax.text((ax0 + ax1) / 2, y0 + 0.10, "each channel rises or falls against the same baseline",
            color=LINE, alpha=0.7, fontsize=3.8, family=FAMILY, ha="center", va="bottom")
    fig.savefig(ROOT / "figures" / "cover_back_art.pdf")
    plt.close(fig)


if __name__ == "__main__":
    front()
    back()
    print("cover plates ->", ROOT / "figures")
