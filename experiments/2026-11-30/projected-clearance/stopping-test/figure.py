"""Draw the frozen upper-ceiling prediction for edit pair 02."""
from fractions import Fraction as Q
from pathlib import Path
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator

from forecast import HERE
from score import read

plt.rcParams.update({"svg.fonttype":"none","svg.hashsalt":"ranked-edit-02"})


def draw(path):
    row = next(r for r in read("edit-predictions.csv") if r["pair"]=="edit-02")
    fig,ax = plt.subplots(figsize=(8.6,3.25))
    fig.subplots_adjust(left=.15,right=.94,top=.70,bottom=.24)
    fig.text(.06,.92,"Which speed can keep 8/27 clearance?",fontsize=17,weight="bold")
    fig.text(.06,.80,"The six unchanged speeds set the ceiling. Each band is the allowed lap count for the added runner.",
             fontsize=9.6,color="#424953")
    for n in (4,5):
        ax.axvline(n,color="#626a72",lw=1,ls="--")
    for y,key,col in ((1,"a","#a45826"),(0,"b","#217358")):
        a,b=map(Q,row["ranges_"+key].split(","))
        ax.plot([float(a),float(b)],[y,y],color=col,lw=9,solid_capstyle="butt")
        for q in (a,b):
            ax.text(float(q),y+.18,str(q),ha="center",color=col,fontsize=9.5)
    ax.plot(5,0,"o",color="#153a2e",ms=8)
    ax.set_ylim(-.48,1.55)
    ax.set_xlim(3.96,5.15)
    ax.set_yticks([1,0],["Speed 17","Speed 18"])
    ax.xaxis.set_major_locator(FixedLocator([4,4.5,5]))
    ax.set_xticklabels(["4","4½","5"])
    ax.set_xlabel("Lap count (a whole number is required)")
    ax.spines[["top","left","right"]].set_visible(False)
    ax.tick_params(axis="y",length=0,pad=8)
    meta={"Creator":"Lonely Runner research"}
    if path.suffix==".svg":
        meta["Date"]=None
    fig.savefig(path,dpi=180,facecolor="white",metadata=meta)
    plt.close(fig)


if __name__=="__main__":
    draw(Path(sys.argv[1]) if len(sys.argv)>1 else HERE/"edit.svg")
