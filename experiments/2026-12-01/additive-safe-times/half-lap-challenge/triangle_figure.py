"""Draw the two-phase geometry of the sum family at clearance 5/24."""
from itertools import product
from pathlib import Path
import sys

import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from matplotlib.ticker import FixedLocator, FixedFormatter


def main():
    mpl.rcParams.update({"font.family": "DejaVu Sans", "svg.fonttype": "none",
                         "svg.hashsalt": "sum-family-torus"})
    paper, ink, teal, pale = "#faf9f5", "#152e3c", "#087d72", "#e4eae6"
    fig, axes = plt.subplots(1, 2, figsize=(9.0, 5.0), facecolor=paper)
    fig.subplots_adjust(top=.76, bottom=.20, left=.10, right=.97, wspace=.30)
    fig.text(.06, .92, "How much of the square can two safe positions reach?",
             color=ink, weight="bold", size=17)
    fig.text(.06, .85, "Each axis records one runner’s position in laps. Opposite edges meet.",
             color=ink, size=11)
    r = 5/24
    h = 1-3*r
    one = [(r, r), (r+h, r), (r, r+h)]
    both = [(2*x, 2*y) for x, y in one]
    hexagon = [(h, 0), (0, h), (-h, h), (-h, 0), (0, -h), (h, -h)]

    def draw(ax, vertices):
        for i, j in product(range(-2, 3), repeat=2):
            xy = [(x+i, y+j) for x, y in vertices]
            if max(x for x, _ in xy) <= 0 or min(x for x, _ in xy) >= 1:
                continue
            if max(y for _, y in xy) <= 0 or min(y for _, y in xy) >= 1:
                continue
            ax.add_patch(Polygon(xy, closed=True, facecolor=teal, edgecolor="none"))
    for ax, shapes, heading in zip(axes,
            ((one, [(-x,-y) for x,y in one]),
             (both, [(-x,-y) for x,y in both], hexagon)),
            ("One safe position", "Sum of two safe positions")):
        ax.set_facecolor(pale)
        for shape in shapes:
            draw(ax, shape)
        ax.set(xlim=(0, 1), ylim=(0, 1), aspect="equal")
        ax.set_title(heading, fontsize=12, color=ink, weight="bold", pad=9)
        for axis in (ax.xaxis, ax.yaxis):
            axis.set_major_locator(FixedLocator([0, .5, 1]))
            axis.set_major_formatter(FixedFormatter(["0", "½", "1"]))
        ax.tick_params(colors=ink, length=3)
        for spine in ax.spines.values():
            spine.set_color("#809595")
    fig.text(.5, .075, "Teal area at clearance 5/24", ha="center", color=ink, size=11)
    for ax, frac in zip(axes, ("9/64  ·  14.1%", "173/192  ·  90.1%")):
        bounds = ax.get_position()
        fig.text(bounds.x0+bounds.width/2, .128, frac, ha="center", fontsize=11,
                 color=teal, weight="bold")
    fig.savefig(Path(__file__).with_name("triangle-sums.svg"), metadata={"Date": None})
    if len(sys.argv)>1:
        fig.savefig(sys.argv[1], dpi=160, bbox_inches="tight", pad_inches=.22)
    plt.close(fig)


if __name__ == "__main__":
    main()
