"""A common clock instant shown on four unrolled tracks."""
from fractions import Fraction as F
from pathlib import Path
import sys

import matplotlib as mpl
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
BG, INK, GRAY = "#faf9f5", "#172d40", "#586c78"
TEAL, ORANGE, PALE = "#006e62", "#b34d29", "#e1f0e9"


def panel(ax, speeds, when, offsets, heading, subtitle, labels):
    ax.set_facecolor(BG)
    ax.set_xlim(-.035, 1.035)
    ax.set_ylim(-.52, 2.08)
    ax.axis("off")
    ax.text(0, 1.93, heading, fontsize=17, color=INK, weight="bold")
    ax.text(0, 1.66, subtitle, fontsize=11.5, color=GRAY)
    ax.fill_between([.25,.75], -.18, 1.33, color=PALE, zorder=0)
    for x in (.25, .75):
        ax.plot([x,x], [-.18,1.32], color=TEAL, ls=(0,(3,3)), lw=1)
    for y, race, note in zip((1.02,.14), speeds, labels):
        ax.plot([0,1],[y,y], lw=1.45,color="#9aa9ae",zorder=1)
        ax.text(.983, y+.13, note, color=INK, fontsize=10.5, ha="right",
                bbox=dict(facecolor=BG,edgecolor="none",pad=1))
        for i,v in enumerate(race):
            p = float((v*when)%1)
            color = GRAY if i == 0 else ORANGE if i == 3 else INK
            offx, offy = offsets[i]
            ax.scatter([p],[y],s=51,color=color,edgecolor=BG,lw=.8,zorder=3)
            ax.annotate(str(v),(p,y),xytext=(offx,offy),textcoords="offset points",
                        ha="center",va="center",size=10,weight="bold",color=color)
    for x,label in ((0,"0"),(.25,"¼ lap"),(.75,"¾ lap"),(1,"1 lap")):
        ax.text(x,-.42,label,ha="center",size=10,color=GRAY)


def main():
    mpl.rcParams.update({"font.family":"DejaVu Sans","svg.fonttype":"none",
                         "svg.hashsalt":"marked-track"})
    fig = plt.figure(figsize=(10.2,6.6),facecolor=BG)
    fig.text(.062,.94,"What the pass order leaves out",fontsize=24,weight="bold",color=INK)
    fig.text(.063,.887,"Each row unrolls one lap from observer 0. Every opponent must be in the green interval, including its edges.",
             fontsize=10.7,color=GRAY)
    a = fig.add_axes([.07,.475,.86,.35])
    panel(a, [(0,6,13,29),(0,6,13,31)], F(1,24),
          [(0,12),(0,13),(0,13),(0,-12)], "Same passes, different first opening",
          "At time 1/24, speed 6 reaches the quarter-lap mark in both races.",
          ["29 still blocks","All three clear"])
    b = fig.add_axes([.07,.055,.86,.35])
    panel(b,[(0,7,16,43),(0,7,16,45)], F(1,28),
          [(0,12),(0,13),(0,13),(0,-12)], "Same boundary crossings, different far-side neighbor",
          "At time 1/28, speed 7 opens both races. The rightmost dot is the closest opponent counterclockwise.",
          ["16 is farthest clockwise","45 is farthest clockwise"])
    fig.savefig(HERE/"marked-track.svg",metadata={"Date":None})
    if len(sys.argv)>1:
        fig.savefig(sys.argv[1],dpi=170,bbox_inches="tight",pad_inches=.22)
    plt.close(fig)


if __name__=="__main__":
    main()
