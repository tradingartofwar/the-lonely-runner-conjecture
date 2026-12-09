"""Optional illustration of the five-hand replay; requires Matplotlib."""
from fractions import Fraction as F
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from replay import check_cell

matplotlib.rcParams.update({"svg.fonttype": "none", "svg.hashsalt": "forced-overlap", "font.size": 11})
fig, ax = plt.subplots(figsize=(8, 2.9))
red, green, ink = "#963e37", "#147660", "#213544"
l, r = F(1, 4), F(1, 3)
_, _, clear = check_cell((1, 7, 10, 13), 5, 4, 3)
for y, v, k in [(3, 7, 2), (2, 10, 3), (1, 13, 4)]:
    start, end = (k-F(1, 5))/v, (k+F(1, 5))/v
    ax.plot([float(start), float(end)], [y]*2, color=red, linewidth=6, solid_capstyle="butt")
    ax.scatter([float(start), float(end)], [y]*2, edgecolor=red, facecolor="white", zorder=3, s=40)
for start, end in clear:
    ax.plot([float(start), float(end)], [0, 0], color=green, linewidth=6, solid_capstyle="butt")
    ax.scatter([float(start), float(end)], [0, 0], color=green, zorder=3, s=38)
ax.axvline(.3, linestyle=(0, (3, 3)), color=ink, linewidth=1, zorder=0)
ax.set_yticks([3, 2, 1, 0], ["Speed 7", "Speed 10", "Speed 13", "Red clear"])
ax.set_xticks([float(l), .3, float(r)], ["1/4", "3/10", "1/3"])
ax.set_xlim(float(l)-.001, float(r)+.001)
ax.set_ylim(-.55, 3.55)
ax.tick_params(length=0, pad=7, colors=ink)
for side in ("left", "right", "top"):
    ax.spines[side].set_visible(False)
ax.spines["bottom"].set_color("#c0c9cc")
ax.set_xlabel("Clock time in turns of speed 1", color=ink)
fig.suptitle("At 3/10, all three hands are inside red’s ruler", x=.16, ha="left", color=ink,
             fontsize=15, fontweight="bold")
fig.subplots_adjust(left=.16, right=.94, top=.84, bottom=.22)
fig.savefig(Path(__file__).with_name("triple.svg"), metadata={"Date": None})
