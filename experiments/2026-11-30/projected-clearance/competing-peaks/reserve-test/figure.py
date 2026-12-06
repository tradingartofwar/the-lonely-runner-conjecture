"""Render the closed core windows at height 4/17 with the added runner's blocked time."""
import sys
from pathlib import Path
from fractions import Fraction as Q
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from score import feasible_intervals, label, nums, read

HERE = Path(__file__).resolve().parent
plt.rcParams.update({"svg.fonttype":"none","svg.hashsalt":"indispensable-opening"})


def draw(path):
    core = (1,2,32,50,67,87)
    d = Q(4,17)
    rows = [r for r in read("patterns.csv") if r["case"]=="fresh-01" and Q(r["height"])>=d]
    ids = {nums(r["label"]):i for i,r in enumerate(rows)}
    bands = [(a,b,ids[label(core,(a+b)/2)]) for a,b in feasible_intervals(core,d) if a<=Q(1,2)]
    fig,ax=plt.subplots(figsize=(8.6,4.25))
    fig.subplots_adjust(left=.16,right=.98,top=.80,bottom=.20)
    fig.text(.04,.94,"One speed blocks six higher openings",weight="bold",fontsize=17)
    fig.text(.04,.868,"Each mark shows when a core pattern can reach 4/17 clearance.",fontsize=10.5)
    left,right = (1-d)/3,(1+d)/3
    ax.axvspan(float(left),float(right),color="#f9e4d7",zorder=0)
    ax.text(float(Q(1,3)),6.75,"Speed 3 is too close",ha="center",color="#824018",fontsize=10)
    for a,b,i in bands:
        y = len(rows)-1-i
        if a==b:
            ax.plot(float(a),y,"o",ms=8,color="#00796b",zorder=3)
            ax.annotate("survives",(float(a),y),xytext=(9,0),textcoords="offset points",
                        va="center",color="#006455",fontsize=10)
        else:
            ax.plot([float(a),float(b)],[y,y],lw=5,solid_capstyle="round",color="#994c22")
    ax.set_yticks(list(range(6,-1,-1)),[r["height"] for r in rows])
    ax.set_ylabel("Original peak (laps)")
    ax.set_xticks([float(d),float(left),float(Q(1,3)),float(right)],["4/17","13/51","1/3","7/17"])
    ax.set_xlabel("Time in the first half-period (detail)")
    ax.set_xlim(.216,.423)
    ax.set_ylim(-.7,7.25)
    ax.tick_params(length=3,color="#64717b")
    ax.spines[["top","right"]].set_visible(False)
    metadata={"Creator":"Lonely Runner research"}
    if path.suffix==".svg":
        metadata["Date"]=None
    fig.savefig(path,dpi=180,facecolor="white",metadata=metadata)
    plt.close(fig)


if __name__=="__main__":
    draw(Path(sys.argv[1]) if len(sys.argv)>1 else HERE/"reserve.svg")
