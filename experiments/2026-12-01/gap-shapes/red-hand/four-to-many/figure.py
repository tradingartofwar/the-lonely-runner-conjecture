"""Draw two exact snapshots, in the frame of the red hand."""
from collections import defaultdict
from fractions import Fraction as F
from math import cos, sin, pi
from pathlib import Path
import sys

import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Wedge


def point(laps, radius):
    angle=2*pi*float(laps)
    return radius*sin(angle),radius*cos(angle)


def dial(ax, speeds, time, title):
    red, ink, teal = "#a53f38", "#243e47", "#266966"
    n=len(speeds)
    ax.set(xlim=(-1.42,1.42),ylim=(-1.29,1.28),aspect="equal")
    ax.axis("off")
    ax.set_title(title, fontsize=13, color=ink, pad=5, weight="bold")
    ax.add_patch(Wedge((0,0),1.01,90-360/n,90+360/n,width=.14,
                       facecolor="#e8b9a7", edgecolor="none"))
    ax.add_patch(Circle((0,0),1,fill=False,lw=1.2,edgecolor=ink))
    for k in range(n):
        x,y=point(F(k,n),.91)
        u,v=point(F(k,n),1)
        ax.plot([x,u],[y,v],lw=1,color="#627b79")
    groups=defaultdict(list)
    for v in speeds:
        groups[((v-1)*time)%1].append(v)
    for phase,labels in sorted(groups.items()):
        selected=1 in labels
        x,y=point(phase,1)
        col=red if selected else teal
        ax.scatter([x],[y],c=col,edgecolors="white",s=94,zorder=3)
        x,y=point(phase,1.17)
        ax.text(x,y,", ".join(map(str,labels)),color=col,ha="center",va="center",
                size=11,weight="bold" if selected else "normal")
    ax.text(0,.03,"¼ turn" if n==4 else "⅛ turn",ha="center",size=17,color=red)
    ax.text(0,-.18,"required on each side",ha="center",size=9,color=ink)


def main():
    mpl.rcParams.update({"font.family":"DejaVu Sans","svg.fonttype":"none",
                         "svg.hashsalt":"four-hand-lift"})
    base=(1,2,3,6)
    fig,axes=plt.subplots(1,2,figsize=(8.6,4.95),facecolor="#fcfaf6")
    fig.subplots_adjust(top=.77,bottom=.17,left=.03,right=.97,wspace=.04)
    fig.text(.055,.92,"The same opening on two clocks",fontsize=19,color="#243e47",weight="bold")
    fig.text(.055,.842,"Speed 1 stays at the top. Labels give speeds; a shared dot means the hands coincide.",
             fontsize=10,color="#364e56")
    dial(axes[0],base,F(1,4),"4 hands at ¼ hour")
    dial(axes[1],base+tuple(v+12 for v in base),F(1,8),"8 hands at ⅛ hour")
    fig.text(.055,.084,"On the right, each hand has a copy half a turn away. "
             "The marked hand has one division of clearance on both clocks.",
             fontsize=9.4,color="#243e47")
    fig.savefig(Path(__file__).with_name("four-to-eight.svg"),metadata={"Date":None})
    if len(sys.argv)>1:
        fig.savefig(sys.argv[1],dpi=160,bbox_inches="tight",pad_inches=.20)
    plt.close(fig)


if __name__=="__main__":
    main()
