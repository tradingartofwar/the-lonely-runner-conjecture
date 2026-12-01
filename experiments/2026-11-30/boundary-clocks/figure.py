"""Plot exact pieces of the two clearance curves around the disputed opening."""
import sys
from fractions import Fraction as Q
from itertools import combinations
from math import ceil, floor
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator
matplotlib.rcParams.update({"svg.fonttype":"none", "svg.hashsalt":"boundary-clocks-17"})

from edits import CORE, LEFT, RIGHT, INSIDE, BEST
from verify import D, clearance


def curve(speeds, lo, hi):
    # All cusps and pairwise ties occur at multiples of 1/d for these d.
    denoms = {2*s for s in speeds}
    for a,b in combinations(speeds,2):
        denoms.update((a+b,abs(a-b)))
    nodes = sorted({lo,hi,LEFT,RIGHT,INSIDE,Q(11,25)} |
                   {Q(k,d) for d in denoms for k in range(ceil(lo*d),floor(hi*d)+1)})
    return list(map(float,nodes)), [float(clearance(speeds,t)) for t in nodes]


def draw(path):
    lo,hi = Q(437,1000),Q(453,1000)
    fig,axes = plt.subplots(2,1,figsize=(8.7,5),sharex=True,sharey=True)
    fig.subplots_adjust(left=.12,right=.95,top=.86,bottom=.16,hspace=.32)
    fig.suptitle("One speed change removes an opening",x=.12,ha="left",fontsize=18,weight="bold")
    for ax,w,color in zip(axes,(19,20),("#184b7b","#a54723")):
        s = (*CORE,w)
        x,y = curve(s,lo,hi)
        ax.axvspan(float(LEFT),float(RIGHT),color="#cce3df",alpha=.8,zorder=0)
        ax.axhline(float(D),ls="--",lw=1.2,color="#54565b")
        ax.plot(x,y,color=color,lw=2.4)
        ax.plot([float(Q(11,25)),float(INSIDE)],[float(BEST),float(clearance(s,INSIDE))],
                "o",color=color,ms=5)
        ax.annotate("2/25", (float(Q(11,25)),float(BEST)),xytext=(0,7),
                    textcoords="offset points",ha="center",color=color)
        ax.annotate(str(clearance(s,INSIDE)),(float(INSIDE),float(clearance(s,INSIDE))),
                    xytext=(3,8),textcoords="offset points",ha="center",color=color)
        ax.set_title(f"Added speed {w}",loc="left",fontsize=11,weight="bold",color=color)
        ax.set_xlim(float(lo),float(hi))
        ax.set_ylim(0,.098)
        ax.spines[["top","right"]].set_visible(False)
        ax.set_yticks([0,float(D),.08],["0","1/17","2/25"])
        ax.tick_params(length=3,color="#8b9094")
    axes[0].text(.99,float(D)+.003,"required clearance",transform=axes[0].get_yaxis_transform(),
                 ha="right",color="#55595a",fontsize=9)
    axes[-1].xaxis.set_major_locator(FixedLocator([float(Q(11,25)),float(INSIDE)]))
    axes[-1].set_xticklabels(["11/25  (shared peak)","13/29"])
    fig.supxlabel("Time (fraction of one period)",y=.025,fontsize=10)
    fig.supylabel("Nearest opponent (laps)",x=.015,fontsize=10)
    metadata = {"Creator":"Lonely Runner research"}
    if path.suffix == ".svg":
        metadata["Date"] = None
    fig.savefig(path,dpi=190,metadata=metadata)
    plt.close(fig)


if __name__ == "__main__":
    draw(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name("clearance.png"))
