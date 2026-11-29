#!/usr/bin/env python3
"""
Computed figures for "Nobody Has Checked".

Six figures, all drawn from the numbers the book uses, in the house palette:

  fig_lowerbounds  the record of explicit lower bounds against unrestricted
                   Boolean circuits, 1980 to 2026, and the depth-three bound
                   that fell in the autumn of 2026
  fig_timeline     the autumn of 2026, 5 October to 27 November
  fig_growth       why a subexponential algorithm is not a polynomial one
  fig_gap          the dimensional gap: the saving measured in circuit size s
                   against the number of variables n
  fig_coverage     what the machine checked: the twenty-four numbered
                   statements, by category
  fig_cost         the cost of building the development, module by module

Output: vector PDF into ../figures/ at the book's trim width.
"""
import math
import pathlib

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE.parent / "figures"
OUT.mkdir(parents=True, exist_ok=True)

BG = "#0C1016"
PANEL = "#151D27"
EDGE = "#27333F"
ACCENT = "#8FD6C0"
ACCENTDIM = "#4C7D70"
TXT = "#E6EBEF"
TXTDIM = "#8B9BA7"
AMBER = "#E0A458"

plt.rcParams.update({
    "figure.facecolor": BG,
    "axes.facecolor": BG,
    "savefig.facecolor": BG,
    "text.color": TXT,
    "axes.labelcolor": TXTDIM,
    "xtick.color": TXTDIM,
    "ytick.color": TXTDIM,
    "axes.edgecolor": EDGE,
    "grid.color": EDGE,
    "font.family": "DejaVu Sans",
    "font.size": 7.4,
    "axes.titlesize": 8.6,
    "axes.titleweight": "bold",
    "axes.titlecolor": TXT,
    "figure.dpi": 200,
    "pdf.fonttype": 42,
    "legend.frameon": False,
})


def save(fig, name):
    p = OUT / name
    fig.savefig(p, bbox_inches="tight", pad_inches=0.06)
    plt.close(fig)
    print("wrote", p)


def style(ax):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(True, linewidth=0.5, alpha=0.55)
    ax.set_axisbelow(True)


# ---------------------------------------------------------------- figure 1
def fig_lowerbounds():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(4.6, 2.5))

    # left: the constant in cn against unrestricted circuits
    rows = [
        ("Schnorr 1980", 3.0, ACCENTDIM),
        ("Blum 1984", 3.0, ACCENTDIM),
        ("Find et al. 2023", 3 + 1 / 86, ACCENTDIM),
        ("Li--Yang 2022", 3.1, ACCENTDIM),
        ("Mishra--Santhanam 2026", 3.5, AMBER),
    ]
    names = [r[0] for r in rows]
    vals = [r[1] for r in rows]
    cols = [r[2] for r in rows]
    y = np.arange(len(rows))
    ax1.barh(y, vals, color=cols, height=0.55)
    for i, v in enumerate(vals):
        ax1.text(v + 0.02, i, f"{v:.3f}" if abs(v - 3) > 1e-6 else "3", va="center",
                 fontsize=6.8, color=TXT)
    ax1.set_yticks(y)
    ax1.set_yticklabels(names, fontsize=6.6)
    ax1.set_xlim(0, 3.9)
    ax1.set_xlabel("the constant $c$ in a bound of $cn$ wires")
    ax1.set_title("Explicit lower bounds", fontsize=7.4)
    ax1.invert_yaxis()
    style(ax1)

    # right: the depth-d bound, 1986 to 2026
    n = np.logspace(0, 8, 400)
    lg = np.log2(n)
    ax2.plot(n, 0.5 * lg, color=ACCENTDIM, lw=1.6,
             label="Håstad 1986: $2^{\\Omega(n^{1/2})}$")
    ax2.plot(n, 0.5 * lg * np.log2(lg), color=AMBER, lw=1.6,
             label="Li--Zhong 2026: $2^{\\Omega((n\\log n)^{1/2})}$")
    ax2.set_xlabel("$n$")
    ax2.set_ylabel("$\\log_2$ of the circuit size")
    ax2.set_title("Depth-three bounds", fontsize=7.4)
    ax2.legend(fontsize=5.9, loc="upper left")
    style(ax2)

    fig.tight_layout(w_pad=1.6)
    save(fig, "fig_lowerbounds.pdf")


# ---------------------------------------------------------------- figure 2
def fig_timeline():
    fig, ax = plt.subplots(figsize=(4.6, 2.3))
    events = [
        (5, "3SUM\nrefuted", AMBER),
        (11, "$\\omega \\leq 9/4$", ACCENTDIM),
        (16, "ETH refuted\nby a model", AMBER),
        (19, "depth-three\nbound beaten", ACCENTDIM),
        (26, "ETH paper\nreleased", AMBER),
        (27, "Anthropic's\nETH refutation", AMBER),
        (28, "$3.5n$ bound", ACCENTDIM),
        (43, "the audit\nbegins", ACCENT),
        (54, "Anthropic:\nVP $\\neq$ VNP", ACCENT),
        (55, "OpenAI:\nVP $\\neq$ VNP", ACCENT),
        (57, "Mazor--Pass:\nthird refutation", AMBER),
    ]
    for day, label, col in events:
        ax.plot([day], [0], marker="o", ms=6.5, color=col, mec=BG, mew=1.1)
    # each label gets its own height, so that no two collide
    heights = [0.55, -0.55, 1.05, -1.05, 0.55, -0.55, 1.05, -1.05, 0.55, -0.55, 1.05]
    for (day, label, col), h in zip(events, heights):
        ax.annotate(label, xy=(day, 0), xytext=(day, h),
                    ha="center", va="bottom" if h > 0 else "top",
                    fontsize=5.6, color=TXT,
                    arrowprops=dict(arrowstyle="-", color=EDGE, lw=0.7))
    ax.set_xlim(0, 62)
    ax.set_ylim(-1.75, 1.75)
    ax.set_yticks([])
    ax.set_xticks([5, 16, 26, 37, 48, 59])
    ax.set_xticklabels(["5 Oct", "16 Oct", "26 Oct", "6 Nov", "16 Nov", "26 Nov"],
                       fontsize=6.8)
    ax.spines["left"].set_visible(False)
    ax.spines["bottom"].set_color(EDGE)
    ax.set_title("The autumn of 2026", fontsize=8.0, pad=8)
    fig.tight_layout()
    save(fig, "fig_timeline.pdf")


# ---------------------------------------------------------------- figure 3
def fig_growth():
    fig, ax = plt.subplots(figsize=(4.6, 2.5))
    n = np.logspace(1, 7, 600)
    lg = np.log2(n)
    llg = np.log2(np.log2(n))
    ax.plot(n, lg, color=ACCENTDIM, lw=1.7, label="exhaustive search: $2^{n}$")
    ax.plot(n, lg * llg / np.sqrt(lg), color=AMBER, lw=1.7,
            label="the 2026 algorithm: $2^{O(n\\log\\log n/\\sqrt{\\log n})}$")
    for c, ls in ((3, ":"), (10, "-.")):
        ax.plot(n, c * lg, color=ACCENT, lw=1.4, ls=ls,
                label=f"polynomial: $n^{{{c}}}$")
    ax.set_xlabel("$n$, the number of variables")
    ax.set_ylabel("$\\log_2$ of the running time")
    ax.set_xlim(10, 1e7)
    ax.set_ylim(0, 80)
    ax.set_title("Subexponential is not polynomial", fontsize=8.2)
    ax.legend(fontsize=5.9, loc="upper left")
    style(ax)
    fig.tight_layout()
    save(fig, "fig_growth.pdf")


# ---------------------------------------------------------------- figure 4
def fig_gap():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(4.6, 2.5))

    n = np.logspace(1, 6, 500)
    lg = np.log2(n)
    llg = np.log2(np.log2(n))
    ax1.plot(n, lg, color=ACCENTDIM, lw=1.6, label="exhaustive search: $2^n$")
    ax1.plot(n, (lg + llg) * llg / np.sqrt(lg), color=AMBER, lw=1.6,
             label="counting algorithm, $s = n\\log n$")
    ax1.plot(n, 1.0 / n ** 2, color=ACCENT, lw=1.6,
             label="Williams's target: $2^{n/n^{\\omega(1)}}$")
    ax1.annotate("already below 1: the exponent must shrink, not grow",
                 xy=(n[len(n) // 2], 0), xytext=(n[len(n) // 3], 26),
                 fontsize=5.6, color=ACCENT)
    ax1.set_xlabel("$n$, the number of inputs")
    ax1.set_ylabel("$\\log_2$ of the time")
    ax1.set_ylim(0, 80)
    ax1.set_title("The saving is measured in $s$, not in $n$", fontsize=7.6)
    ax1.legend(fontsize=5.6, loc="upper left")
    style(ax1)

    N = np.logspace(1, 6, 500)
    ax2.plot(N, np.sqrt(np.log(N)), color=AMBER, lw=1.7,
             label="the method: $N\\sqrt{\\log N}$")
    ax2.plot(N, np.log(N), color=ACCENT, lw=1.4, ls="--",
             label="what $cN\\log N$ would need")
    ax2.plot(N, N ** 2, color=ACCENTDIM, lw=1.6,
             label="what $P\\neq NP$ would need: $N^{\\omega(1)}$")
    ax2.set_yscale("log")
    ax2.set_xlabel("$N$, the input length")
    ax2.set_ylabel("the lower bound")
    ax2.set_ylim(1, 1e13)
    ax2.set_title("And the bound is far from $N^{\\omega(1)}$", fontsize=7.6)
    ax2.legend(fontsize=5.6, loc="upper left")
    style(ax2)

    fig.tight_layout(w_pad=1.6)
    save(fig, "fig_gap.pdf")


# ---------------------------------------------------------------- figure 5
def fig_coverage():
    fig, ax = plt.subplots(figsize=(4.6, 2.3))
    cats = [
        ("fully formalised", 1, ACCENT),
        ("partial: arithmetic, conditions or\nconstants only", 6, AMBER),
        ("finite checks only", 3, ACCENTDIM),
        ("cited, not proved", 2, "#3F5060"),
        ("prose only", 12, "#22303C"),
    ]
    left = 0
    for label, n, col in cats:
        ax.barh([0], [n], left=left, color=col, height=0.5,
                edgecolor=BG, linewidth=1.2)
        ax.text(left + n / 2, 0, str(n), ha="center", va="center",
                fontsize=7.4, color=BG if col in (ACCENT, AMBER) else TXT,
                fontweight="bold")
        left += n
    ax.set_xlim(0, 24)
    ax.set_ylim(-0.6, 0.6)
    ax.set_yticks([])
    ax.set_xticks(range(0, 25, 4))
    ax.set_xlabel("the twenty-four numbered statements of the paper", labelpad=1)
    ax.spines["left"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["bottom"].set_color(EDGE)
    ax.set_title("What the machine checked", fontsize=8.0, pad=10)
    handles = [plt.Rectangle((0, 0), 1, 1, color=c) for _, _, c in cats]
    ax.legend(handles, [l for l, _, _ in cats], fontsize=5.9, ncol=2,
              loc="upper center", bbox_to_anchor=(0.5, -0.42))
    fig.tight_layout()
    save(fig, "fig_coverage.pdf")


# ---------------------------------------------------------------- figure 6
def fig_cost():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(4.6, 2.4))

    mods = ["GT", "Circuit", "Blocks", "Transfer"]
    local = [974, 853, None, None]
    net = [2112, 2440, 2700, None]
    x = np.arange(len(mods))
    w = 0.36
    ax1.bar(x - w / 2, [v or 0 for v in local], w, color=ACCENTDIM, label="local disk")
    ax1.bar(x + w / 2, [v or 0 for v in net], w, color=AMBER, label="network mount")
    for i, v in enumerate(local):
        if v:
            ax1.text(i - w / 2, v + 40, f"{v}", ha="center", fontsize=6.6, color=TXT)
    for i, v in enumerate(net):
        if v:
            ax1.text(i + w / 2, v + 40, f"{v}", ha="center", fontsize=6.6, color=TXT)
    ax1.set_xticks(x)
    ax1.set_xticklabels(mods, fontsize=7.0)
    ax1.annotate("not yet\nmeasured", xy=(3, 120), ha="center", fontsize=5.8,
                 color=TXTDIM)
    ax1.set_ylabel("seconds to compile the module")
    ax1.set_ylim(0, 3200)
    ax1.set_title("Build time, module by module", fontsize=7.6)
    ax1.legend(fontsize=5.9, loc="upper left")
    style(ax1)

    t = np.array([0, 88, 326, 700, 1400, 2200])
    r = np.array([120, 484, 1860, 2100, 2100, 2100]) / 1000.0
    ax2.plot(t, r, color=ACCENT, lw=1.7, marker="o", ms=4, mec=BG)
    ax2.axhline(3.0, color=AMBER, lw=1.2, ls="--")
    ax2.text(1420, 3.06, "the 3 GB cgroup", fontsize=6.4, color=AMBER, ha="right")
    ax2.set_xlabel("seconds into the first module")
    ax2.set_ylabel("resident set size (GB)")
    ax2.set_ylim(0, 3.4)
    ax2.set_title("And the memory it wants", fontsize=7.6)
    style(ax2)

    fig.tight_layout(w_pad=1.6)
    save(fig, "fig_cost.pdf")


if __name__ == "__main__":
    fig_lowerbounds()
    fig_timeline()
    fig_growth()
    fig_gap()
    fig_coverage()
    fig_cost()
