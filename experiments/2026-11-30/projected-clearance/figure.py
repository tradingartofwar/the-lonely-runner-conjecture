"""Draw a literal projected section, varying the required clearance on one axis."""
import sys
from pathlib import Path
from fractions import Fraction as Q
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from projection import HERE, TRAINING, section

plt.rcParams.update({"font.family":"DejaVu Sans","svg.fonttype":"none",
                     "svg.hashsalt":"lr-projected-clearance"})


def draw(path):
    fig, axes = plt.subplots(1,2,figsize=(9.4,4.9),sharey=True)
    fig.subplots_adjust(left=.095,right=.975,top=.72,bottom=.27,wspace=.15)
    fig.text(.07,.94,"Can the shaded band hold a whole-number lap count?",
             fontsize=16,weight="bold")
    fig.text(.07,.865,"A slice through each race’s projected shape. The clock is absent from both axes.",
             fontsize=10.5,color="#414952")
    bounds = (Q(1,8),Q(1,4))
    for ax,speeds,fill,stroke in zip(axes,TRAINING,("#f5d9ba","#b0ddd1"),("#995013","#116857")):
        intervals = [section(speeds,(0,1,1,1,2,3),d) for d in bounds]
        x = list(map(float,bounds))
        low,high = zip(*intervals)
        ax.fill_between(x,list(map(float,low)),list(map(float,high)),color=fill,edgecolor=stroke,lw=1.8)
        for z in (0,1):
            ax.axhline(z,color="#606970",linestyle=(0,(4,3)),linewidth=1,zorder=1)
        ax.text(.128,1.025,"integer 1",fontsize=9,color="#39434b")
        if speeds[1]==4:
            ax.text(.128,-.09,"integer 0",fontsize=9,color="#39434b")
            ax.text(.185,.51,"No integer",ha="center",va="center",color=stroke,weight="bold")
        else:
            ax.plot(x,(0,0),color=stroke,lw=2.5)
            ax.scatter(x,[0,0],s=28,color=stroke,zorder=4)
            ax.text(.184,.22,"Contains 0",ha="center",color=stroke,weight="bold")
            ax.annotate("0 on the edge",(.25,0),xytext=(.214,-.15),fontsize=9,
                        ha="center",color=stroke,arrowprops=dict(arrowstyle="-",color=stroke))
        ax.set_title(f"Race with speed {speeds[1]}",loc="left",fontsize=13,weight="bold",color=stroke)
        ax.set_xlim(.119,.256)
        ax.set_ylim(-.22,1.13)
        ax.set_xticks([.125,.1875,.25],["1/8","3/16","1/4"])
        ax.set_yticks([0,.5,1],["0","½","1"])
        ax.spines[["top","right"]].set_visible(False)
        ax.spines[["left","bottom"]].set_color("#969fa1")
        ax.tick_params(axis="both",length=3,color="#969fa1")
    axes[0].set_ylabel("Lap label of the changed runner",fontsize=10)
    fig.text(.53,.157,"Required clearance (laps)",ha="center",fontsize=11)
    fig.text(.07,.055,"All slices at 1/8: speed 4 has 4 boundary points. Speed 3 has 4 boundary points and 4 interior points.",
             fontsize=9.7,color="#39434b")
    metadata = {"Creator":"Lonely Runner research"}
    if path.suffix==".svg":
        metadata["Date"] = None
    fig.savefig(path,dpi=185,metadata=metadata,facecolor="white")
    plt.close(fig)


if __name__=="__main__":
    draw(Path(sys.argv[1]) if len(sys.argv)>1 else HERE/"slice.svg")
