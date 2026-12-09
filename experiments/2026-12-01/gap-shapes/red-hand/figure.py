"""Plot the red hand's exact two-gap path around each first opening."""
from fractions import Fraction as Q
from pathlib import Path
import sys

import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from red_hand import gaps, trace


def main():
    paper, ink, green, blue = "#fcfaf5", "#192f37", "#d7eae1", "#164f64"
    mpl.rcParams.update({"font.family":"DejaVu Sans","svg.fonttype":"none",
                         "svg.hashsalt":"red-hand-normalized-gaps"})
    fig, axes = plt.subplots(1,2,figsize=(10,5.6),facecolor=paper)
    fig.subplots_adjust(left=.09,right=.98,top=.73,bottom=.21,wspace=.26)
    fig.text(.055,.935,"How a blocker hands off the red hand",fontsize=20,
             color=ink,weight="bold")
    fig.text(.055,.865,"Each point records the two empty gaps beside speed 1. "
             "The shaded corner includes both boundary lines.",fontsize=11,color=ink)
    cases = [(8,Q(231,1920),Q(251,1920),[Q(1,8)]),
             (9,Q(67,480),Q(71,480),[Q(9,64),Q(1,7),Q(7,48)])]
    for ax,(fast,lo,hi,marks) in zip(axes,cases):
        core=(*range(1,7),fast-1)
        ax.set(xlim=(.9,1.24),ylim=(.70,1.35),facecolor="white")
        ax.add_patch(Rectangle((1,1),.24,.35,color=green,zorder=0))
        ax.axvline(1,color="#55776d",lw=1)
        ax.axhline(1,color="#55776d",lw=1)
        events={lo,hi,*marks}
        for row in trace(core):
            if lo<row[0]<hi:
                events.add(row[0])
        points=[tuple(map(float,gaps(core,t))) for t in sorted(events)]
        ax.plot(*zip(*points),color=blue,lw=2.6,zorder=3)
        for s in marks:
            x,y=map(float,gaps(core,s)); ax.scatter(x,y,s=39,color=blue,zorder=4)
        if fast==8:
            ax.annotate("1/8 hour",(1,1),(-7,-27),textcoords="offset points",
                        ha="right",color=ink,fontsize=10)
        else:
            for t,label,dx,dy in [(marks[0],"opens",5,7),(marks[1],"1/7 hour",6,3),
                                  (marks[2],"closes",7,-15)]:
                x,y=map(float,gaps(core,t))
                ax.annotate(label,(x,y),(dx,dy),textcoords="offset points",color=ink,fontsize=10)
        ax.set_title("Speeds 1 through 8" if fast==8 else "Speed 8 changed to 9",
                     color=ink,weight="bold",fontsize=13,pad=11)
        ax.set_xticks([.9,1,1.1,1.2]); ax.set_yticks([.8,1,1.2])
        ax.set_xlabel("Clockwise gap",fontsize=11,color=ink)
        ax.tick_params(colors=ink)
        for spine in ax.spines.values():
            spine.set_color("#a6b5b2")
    axes[0].set_ylabel("Counterclockwise gap",color=ink)
    fig.text(.055,.088,"One unit = one average gap (⅛ turn).  Left: a single qualifying instant.  "
             "Right: 18¾ seconds inside or on the corner.",color=ink,fontsize=10.5)
    fig.savefig(Path(__file__).with_name("red-hand-gaps.svg"),metadata={"Date":None})
    if len(sys.argv)>1:
        fig.savefig(sys.argv[1],dpi=155,bbox_inches="tight",pad_inches=.18)
    plt.close(fig)


if __name__ == "__main__":
    main()
