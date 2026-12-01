"""Plot the actual and hypothetical sets of phases in one common coordinate system."""
from pathlib import Path
import sys
import matplotlib.pyplot as plt
import matplotlib as mpl

HERE=Path(__file__).resolve().parent
BG,INK,LIGHT,TEAL,ORANGE="#faf9f5","#182e43","#667783","#076f63","#aa502d"


def row(ax, y, central, side, title, result, color):
    ax.text(-.495,y+.245,title,fontsize=15,weight="bold",color=INK)
    ax.text(.495,y+.245,result,ha="right",fontsize=13,weight="bold",color=color)
    ax.plot([-.5,.5],[y,y],color="#adb9bb",lw=1,zorder=1)
    a,b=side
    for lo,hi in ((-b,-a),(-central,central),(a,b)):
        ax.plot([lo,hi],[y,y],color=color,lw=10,solid_capstyle="butt",zorder=2)
        ax.scatter([lo,hi],[y,y],s=28,color=color,zorder=3)
    for x in (-.5,-.25,0,.25,.5):
        ax.plot([x,x],[y-.06,y-.025],color=LIGHT,lw=1,zorder=0)
    ax.annotate("",(-central,y-.12),(b,y-.12),
                arrowprops=dict(arrowstyle="<->",lw=1.3,color=color,shrinkA=0,shrinkB=0))
    ax.text((b-central)/2,y-.28,f"{central:.2f} + {b:.2f} = {b+central:.2f} lap",
            ha="center",fontsize=11,color=color)


def main():
    mpl.rcParams.update({"font.family":"DejaVu Sans","svg.fonttype":"none",
                         "svg.hashsalt":"five-runner-three-arcs"})
    fig=plt.figure(figsize=(10.8,4.8),facecolor=BG)
    fig.text(.055,.925,"How far apart can two core-safe times put the added runner?",
             fontsize=20,weight="bold",color=INK)
    fig.text(.055,.855,"Colored intervals show every possible position of that runner while the other three are clear.",
             fontsize=12,color=LIGHT)
    ax=fig.add_axes([.06,.235,.88,.51],facecolor=BG)
    ax.set(xlim=(-.505,.505),ylim=(-.38,1.46))
    ax.axis("off")
    row(ax,.99,.10,(.32,.35),"Actual race    ·    1, 4, 5 with speed 3","0.45 lap",TEAL)
    row(ax,.11,.08,(.305,.31),"Hypothetical three-cluster pattern","0.39 lap",ORANGE)
    for x,label in ((-.5,"−½ lap"),(-.25,"−¼"),(0,"Observer"),(.25,"+¼"),(.5,"+½ lap")):
        ax.text(x,-.37,label,ha="center",color=LIGHT,fontsize=10)
    fig.text(.055,.08,"Two-fifths (0.40 lap) certifies an opening. The lower row illustrates the pattern a counterexample could exhibit.",
             color=INK,fontsize=11)
    fig.savefig(HERE/"three-arcs.svg",metadata={"Date":None})
    if len(sys.argv)>1:
        fig.savefig(sys.argv[1],dpi=160,bbox_inches="tight",pad_inches=.24)
    plt.close(fig)


if __name__=="__main__":
    main()
