#!/usr/bin/env python3
"""Prepare the cover plates for "Nobody Has Checked".

The artwork is generated here rather than painted, because the subject is
itself a diagram: the gap between the best known wire lower bound and the
exponential ceiling that a solution of P versus NP would have to break. The
front plate shows that gap; the back shows the same picture from a different
crop so that the two covers are not a repeat.

Both plates are 6 x 9 in at 300 DPI (1800 x 2700 px) and are written as
JPEG, so that LaTeX embeds them as DCTDecode rather than as raw RGB.

The legibility scrim is baked into the plate here, so that the cover
documents carry no arithmetic and no vector rectangles.
"""
import pathlib

import numpy as np
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
FIG = HERE.parent / "figures"
DPI = 300
W, H = 6 * DPI, 9 * DPI

INK = np.array((0x0C, 0x10, 0x16), dtype="float32")
ACCENT = "#8FD6C0"
ACCENTDIM = "#4C7D70"
AMBER = "#E0A458"
TXT = "#E6EBEF"
TXTDIM = "#8B9BA7"
GRID = "#1A222C"

FIG.mkdir(parents=True, exist_ok=True)


def ramp(stops, y):
    """Alpha at height y (inches from the foot) for a list of (y, alpha) stops."""
    if y <= stops[0][0]:
        return stops[0][1]
    if y >= stops[-1][0]:
        return stops[-1][1]
    for (y0, a0), (y1, a1) in zip(stops[:-1], stops[1:]):
        if y0 <= y <= y1:
            return a0 + (a1 - a0) * (y - y0) / (y1 - y0)
    return stops[-1][1]


def scrim(plate, stops):
    """Bake the legibility ramp into the plate."""
    a = np.asarray(plate).astype("float32")
    h = a.shape[0]
    ys = (1.0 - np.arange(h) / h) * 9.0        # inches from the foot
    alphas = np.array([ramp(stops, float(y)) for y in ys], dtype="float32")
    alphas = alphas[:, None, None]
    return (a * (1.0 - alphas) + INK * alphas).astype("uint8")


def artwork(seed, mode):
    """Draw the plate. Deterministic in `seed`."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Circle

    rng = np.random.default_rng(seed)
    fig = plt.figure(figsize=(6, 9), dpi=DPI)
    fig.patch.set_facecolor("#0C1016")
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 6)
    ax.set_ylim(0, 9)
    ax.axis("off")
    ax.add_patch(plt.Rectangle((0, 0), 6, 9, color="#0C1016", zorder=0))

    # faint instrument grid
    for gx in np.arange(0.0, 6.01, 0.25):
        ax.plot([gx, gx], [0, 9], color="#141C25", lw=0.6, zorder=1)
    for gy in np.arange(0.0, 9.01, 0.25):
        ax.plot([0, 6], [gy, gy], color="#141C25", lw=0.6, zorder=1)

    # --- the growth comparison, on a log scale -----------------------------
    # the box is given in inches and converted to figure fractions
    if mode == "front":
        l, b, w, h = 0.30, 3.28, 5.40, 3.05
    else:
        l, b, w, h = 0.30, 5.58, 5.40, 2.80
    ax2 = fig.add_axes([l / 6.0, b / 9.0, w / 6.0, h / 9.0])
    ax2.set_facecolor("#0C1016")
    for s in ax2.spines.values():
        s.set_color("#27333F")
        s.set_linewidth(0.8)

    n = np.logspace(1, 4, 400)
    lin = 3.5 * n
    sup = 0.02 * n * np.sqrt(np.log2(n))
    expo = 2 ** (n / 12.0)
    ax2.plot(n, lin, color=ACCENTDIM, lw=2.2, zorder=4)
    ax2.plot(n, sup, color=ACCENT, lw=3.4, zorder=5)
    # the exponential curve leaves the window quickly; plot only what is shown
    vis = expo <= 3e4
    ax2.plot(n[vis], expo[vis], color=AMBER, lw=2.0, alpha=0.85,
             ls=(0, (5, 3)), zorder=4)
    ax2.set_yscale("log")
    ax2.set_xscale("log")
    ax2.set_xlim(10, 1e4)
    ax2.set_ylim(1, 3e4)
    ax2.tick_params(colors=TXTDIM, labelsize=7, length=3, width=0.6)
    for lbl in ax2.get_xticklabels() + ax2.get_yticklabels():
        lbl.set_color(TXTDIM)
    ax2.grid(alpha=0.22, lw=0.5, color="#27333F")

    # the open space between the best bound and the ceiling
    ax2.fill_between(n[vis], sup[vis], expo[vis], color=ACCENT, alpha=0.07,
                     zorder=2)
    ax2.set_xlabel("")
    ax2.set_ylabel("")

    # --- a lattice of gates and wires, low on the plate --------------------
    for layer in range(5):
        y = 0.95 + 0.42 * layer
        n_nodes = 7 - layer
        xs = np.linspace(0.75, 5.25, max(n_nodes, 2))
        for i, x in enumerate(xs):
            r = 0.055 + 0.012 * (5 - layer)
            ax.add_patch(Circle((x, y), r, facecolor="#101922",
                                edgecolor=ACCENTDIM, lw=0.8, zorder=3,
                                transform=ax.transData))
        for i in range(len(xs) - 1):
            ax.plot([xs[i], xs[i + 1]], [y, y], color=ACCENTDIM, lw=0.9,
                    alpha=0.55, zorder=2)
        if layer < 4:
            yb = 0.95 + 0.42 * (layer + 1)
            nb = 6 - layer
            xsb = np.linspace(0.75, 5.25, nb)
            for i in range(len(xs) - 1):
                ax.plot([xs[i], xsb[min(i, nb - 1)]], [y, yb], color=ACCENT,
                        lw=0.55, alpha=0.30, zorder=2)
    # a few bright nodes
    for _ in range(9):
        x = rng.uniform(0.8, 5.2)
        y = rng.uniform(0.9, 2.9)
        ax.add_patch(Circle((x, y), rng.uniform(0.02, 0.045),
                            facecolor=ACCENT, edgecolor="none",
                            alpha=float(rng.uniform(0.4, 0.95)), zorder=4))

    out = FIG / ("cover_art_" + mode + ".png")
    fig.savefig(out, dpi=DPI, facecolor="#0C1016")
    plt.close(fig)
    return out


def main():
    front = artwork(20261129, "front")
    back = artwork(20261130, "back")

    # Front: the title sits high and left, so the scrim is heaviest there.
    FRONT_STOPS = [(0.00, 0.72), (1.30, 0.80), (2.80, 0.86), (4.10, 0.52),
                   (4.80, 0.36), (5.55, 0.62), (6.60, 0.80), (7.90, 0.88),
                   (9.00, 0.95)]
    BACK_STOPS = [(0.00, 0.94), (5.30, 0.90), (8.10, 0.93), (9.00, 0.95)]

    for name, src, stops in (("cover_front", front, FRONT_STOPS),
                             ("cover_back", back, BACK_STOPS)):
        plate = np.asarray(Image.open(src).convert("RGB"))
        out = scrim(plate, stops)
        dst = FIG / (name + "_art.jpg")
        Image.fromarray(out).save(dst, "JPEG", quality=92, optimize=True)
        print("wrote", dst)
        pass


if __name__ == "__main__":
    main()
