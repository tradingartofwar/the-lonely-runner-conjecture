"""Optional figure for the session report (requires Matplotlib)."""
from fractions import Fraction as F
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from replay import A, verified

COLORS = ("#156888", "#9d4c16", "#69559a", "#153c33")
TEXT = "#193335"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11, "text.color": TEXT,
                     "xtick.color": TEXT, "ytick.color": TEXT})


def draw(ax, rows, xmin, xmax, scale):
    ax.set_xlim(xmin, xmax)
    ax.set_ylim(-0.53, 3.65)
    ax.set_yticks([3, 2, 1, 0], list(rows))
    ax.tick_params(axis="y", length=0, pad=10)
    ax.tick_params(axis="x", length=0, pad=4, labelsize=10)
    ax.spines[:].set_visible(False)
    for y, ((_, windows), color) in enumerate(zip(rows.items(), COLORS)):
        level = 3 - y
        ax.hlines(level, xmin, xmax, color="#e0e6e5", linewidth=1)
        for win in windows:
            a, b = float(win.left * scale), float(win.right * scale)
            if b < xmin or a > xmax:
                continue
            if a < b:
                ax.plot([max(xmin, a), min(xmax, b)], [level, level], color=color,
                        linewidth=5, solid_capstyle="butt")
            for edge in {a, b}:
                if xmin <= edge <= xmax:
                    ax.plot(edge, level, "o", ms=8, color=color, clip_on=False)


def main():
    fig, axes = plt.subplots(3, 1, figsize=(8.4, 8.6))
    fig.subplots_adjust(left=.19, right=.94, bottom=.08, top=.86, hspace=.88)
    fig.text(.055, .96, "When does red have room?", fontsize=22, weight="bold")
    fig.text(.055, .917, "Colored bars include their ends. A dot alone is an opening for one instant.", fontsize=11)
    groups = {"Speed 1": (0, 1), "Speeds 2–17": range(2, 18), "Speed 18": (18,)}
    d = F(1, 684)
    rows, common = verified(groups, 0, F(1, 19), -d, d)
    ax = axes[0]
    draw(ax, {**rows, "Together": common}, -1, 1, 684)
    ax.axvline(0, color="#758c88", ls=":", lw=1.2, zorder=0)
    ax.set_xticks([-1, 0, 1], ["−1/684", "0", "+1/684"])
    ax.set_xlabel("Time moved from 1/19")
    ax.set_title("0 through 18  ·  The two edges meet", loc="left", fontsize=14, weight="bold")

    c = F(7, 2508)
    for ax, w, title in zip(axes[1:], [144, 132],
                            ["140 opens just before 11 closes", "128 opens after 11 has closed"]):
        groups = {"Low": A, "Middle": range(36, 41), "Fast": range(w-4, w+1)}
        rows, common = verified(groups, 0, F(1, 12), -F(1, 216), F(1, 216))
        draw(ax, {**rows, "Together": common}, 94, 112, 100/c)
        ax.axvline(100, color="#758c88", ls=":", lw=1.2, zorder=0)
        ax.set_xticks([94, 100, 106, 112], ["94%", "100%", "106%", "112%"])
        ax.set_title(f"Fast speeds {w-4}–{w}  ·  {title}", loc="left", fontsize=14, weight="bold")
    axes[-1].set_xlabel("Wait from 1/12, as a share of the time until speed 11 closes (7/2508)")
    fig.savefig(Path(__file__).with_name("group-windows.png"), dpi=140, facecolor="white")


if __name__ == "__main__":
    main()
