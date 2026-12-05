"""Draw the safe times of the core {1, 5} and their pairwise sums."""
from fractions import Fraction
from pathlib import Path
import sys

import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle


HERE = Path(__file__).resolve().parent
BG = "#fbfaf6"
INK = "#182f41"
MUTED = "#486071"
LINE = "#b8c4c5"
GREEN = "#087b68"
GREEN_PALE = "#cde8de"
GOLD = "#a35a13"
BLUE = "#dee8ed"
P_AND_R = "#eee0c9"
WINDOWS = ((5, 7), (9, 11), (13, 15))


def axis(fig, bottom, height):
    ax = fig.add_axes([.082, bottom, .855, height], facecolor=BG)
    ax.set_xlim(-.012, 1.012)
    ax.set_ylim(0, 1)
    ax.axis("off")
    return ax


def bar(ax, lo, hi, y, height, color):
    ax.add_patch(Rectangle((lo, y), hi-lo, height, facecolor=color,
                           edgecolor="none"))


def point(ax, x, y, color):
    ax.scatter(x, y, s=56, color=color, edgecolors=BG, linewidths=1.3, zorder=4)


def core_panel(fig):
    ax = axis(fig, .525, .285)
    y, height = .22, .13
    ax.text(0, .91, "Safe times for the two original speeds",
            color=INK, fontsize=17, weight="bold")
    ax.plot([0, 1], [y + height/2]*2, color=LINE, lw=2.3, zorder=0)
    for (lo, hi), label in zip(WINDOWS, ("P", "Q", "R")):
        a, b = lo/20, hi/20
        bar(ax, a, b, y, height, GREEN_PALE)
        for x in (a, b):
            ax.plot([x, x], [y-.025, y+height+.025], color=GREEN, lw=1.25)
        ax.text((a+b)/2, y+height/2, label, fontsize=10.5, color=INK,
                va="center", ha="center", weight="bold")
        ax.text((a+b)/2, .06, f"{lo}/20 – {hi}/20", fontsize=10,
                color=MUTED, ha="center")
    for x, label in ((0, "0"), (1, "1")):
        ax.text(x, .06, label, ha="center", color=MUTED, fontsize=10)
    for x, color, label in ((.5, GOLD, "At 1/2, speed 2 is back at zero"),
                            (.75, GREEN, "At 3/4, speed 2 is half a lap away")):
        ax.plot([x, x], [.37, .56], color=color, lw=1.2)
        point(ax, x, .37, color)
        offset = -.012 if x == .5 else .012
        ax.text(x+offset, .63, label, ha="right" if x == .5 else "left",
                va="center", fontsize=10.25, color=color)


def sum_panel(fig):
    ax = axis(fig, .118, .32)
    y, height = .34, .17
    ax.text(0, .91, "Sums of two safe times, wrapped onto the same clock",
            color=INK, fontsize=17, weight="bold")
    fills = {"P + R": P_AND_R, "Q + R": "#a7dac9", "R + R": "#d9e9e9",
             "P + P": BLUE, "P + Q": "#c8dbe4"}
    # Each consecutive pair of endpoint sums is closed. P+R and Q+Q coincide.
    tiles = [(0, 1, "P + R"), (1, 3, "Q + R"), (3, 5, "R + R"),
             (5, 7, "P + P"), (7, 9, "P + Q"), (9, 10, "P + R")]
    for lo, hi, label in tiles:
        bar(ax, lo/10, hi/10, y, height, fills[label])
        ax.text((lo+hi)/20, y+height/2, label, va="center", ha="center",
                fontsize=10.4, color=INK, weight="bold" if label == "Q + R" else "normal")
    for endpoint in (0, 1, 3, 5, 7, 9, 10):
        x = endpoint/10
        ax.plot([x, x], [y-.025, y+height+.015], color=MUTED, lw=.7)
        label = "0" if endpoint == 0 else "1" if endpoint == 10 else str(Fraction(endpoint, 10))
        ax.text(x, .22, label, fontsize=9.25, ha="center", color=MUTED)
    ax.plot([.25, .25], [.52, .682], color=GREEN, lw=1.2)
    point(ax, .25, .52, GREEN)
    ax.text(.26, .69, "1/2 + 3/4 = 1 + 1/4, so the sum lands at 1/4",
            color=GREEN, weight="bold", fontsize=11.15, va="center")
    ax.text(0, .008, "One pair of windows is shown for each part of the clock. Shared endpoints count.",
            color=MUTED, fontsize=10.2)


def main():
    mpl.rcParams.update({"svg.fonttype":"none", "svg.hashsalt":"lr-additive-safe-times",
                         "font.family":"DejaVu Sans"})
    fig = plt.figure(figsize=(11, 6.9), facecolor=BG)
    fig.text(.081, .928, "Three safe windows can account for a whole clock",
             fontsize=25, color=INK, weight="bold")
    fig.text(.082, .865, "Observer at zero  •  Original speeds 1 and 5  •  Required clearance of 1/4 lap",
             fontsize=12.4, color=MUTED)
    core_panel(fig)
    fig.add_artist(plt.Line2D([.08, .94], [.49, .49], transform=fig.transFigure,
                              color="#d4dddd", lw=.9))
    sum_panel(fig)
    fig.text(.082, .061, "At time 3/4, speeds 1 and 5 are each 1/4 lap from zero and speed 2 is 1/2 lap away.",
             color=INK, fontsize=12, weight="bold")
    fig.savefig(HERE / "additive-times.svg", metadata={"Date":None})
    if len(sys.argv) > 1:
        fig.savefig(sys.argv[1], dpi=160, bbox_inches="tight", pad_inches=.27)
    plt.close(fig)


if __name__ == "__main__":
    main()
