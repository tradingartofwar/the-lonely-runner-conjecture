"""Rebuild the report figure (Matplotlib) and the standalone clock explorer."""
from fractions import Fraction as F
from math import ceil, floor
from pathlib import Path
import json

from handoffs import A, B, BASE, D, H, HERE, T, calibration, call, panel, reference

INK = "#213849"
BLOCK = "#9c4127"
CLEAR = "#007362"
GRID = "#dfe6e7"
MID = F(3155, 7543)


def visible(v, lo, hi):
    # Include boundary-only contacts in the drawing; the predictor uses strict reach.
    return [((k-H)/v, (k+H)/v) for k in range(ceil(v*lo-H), floor(v*hi+H)+1)]


def poster():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    plt.rcParams.update({"font.family":"DejaVu Sans", "font.size":10,
                         "text.color":INK, "axes.labelcolor":INK, "ytick.color":INK})
    fig = plt.figure(figsize=(10, 8.7))
    grid = fig.add_gridspec(3, 2, height_ratios=(1.62, 1.08, 1.0),
                            left=.16, right=.96, top=.86, bottom=.065, hspace=.66, wspace=.55)
    fig.text(.04,.965,"When does one hand take over?", fontsize=24, weight="bold")
    fig.text(.04,.922,"Rust bars show time strictly inside the ruler. Hollow ends give red room. Green includes its endpoints.", fontsize=10.6)

    def plot(ax, title, lo, hi, lines, ticks, markers=(), shade=None):
        def x(t):
            return float((t-lo)/(hi-lo))
        ax.set_title(title, loc="left", fontsize=13, weight="bold", pad=10)
        ax.set_xlim(-.017,1.017)
        ax.set_ylim(-.5,len(lines)-.45)
        ax.set_yticks(range(len(lines)), [r[0] for r in reversed(lines)])
        ax.tick_params(length=0, pad=6)
        ax.set_xticks([x(t) for t, _ in ticks], [label for _, label in ticks], fontsize=9)
        ax.spines[:].set_visible(False)
        if shade:
            ax.axvspan(x(shade[0]),x(shade[1]),color="#e5f0f2",zorder=0)
        for t in markers:
            ax.axvline(x(t),color="#9badb2",lw=1,ls=":",zorder=1)
        for y, (_, item) in enumerate(reversed(lines)):
            ax.hlines(y,0,1,color=GRID,lw=1)
            is_block = isinstance(item,int)
            spans = visible(item,lo,hi) if is_block else item
            color = BLOCK if is_block else CLEAR
            for a,b in spans:
                if b < lo or a > hi:
                    continue
                if a<b:
                    ax.plot([x(max(lo,a)),x(min(hi,b))],[y,y],lw=4.6,
                            solid_capstyle="butt",color=color,zorder=2)
                for t in {a,b}:
                    if lo<=t<=hi:
                        ax.plot(x(t),y,"o",ms=6.2,mec=color,mew=1.5,
                                mfc="white" if is_block else color,zorder=3)

    ax=fig.add_subplot(grid[0,:])
    plot(ax,"The matched clocks across the full search window",T,D,
         [(str(v),v) for v in (1894,1638,1908,227)]+[("265",265),("1994",1994)],
         [(T,"Search starts"),(D,"Deadline")],(A,B),(A,B))
    ax=fig.add_subplot(grid[1,:])
    pad=(B-A)/8
    plot(ax,"The shaded gap enlarged",A-pad,B+pad,
         [("1908",1908),("227",227),("265",265),("1994",1994),("Red with 265",[(A,B)])],
         [(A,"1908 clears"),(B,"227 enters")],(A,B),(A,B))
    for col,(title,third,red) in enumerate([
        ("Two spells touch",120,[(MID,MID)]),("A third hand covers the contact",37715,[])
    ]):
        ax=fig.add_subplot(grid[2,col])
        plot(ax,title,A,B,[("397",397),("7146",7146),(str(third),third),("Red",red)],
             [(A,"Gap starts"),(MID,"Contact"),(B,"Gap ends")],(MID,))
    fig.savefig(HERE/"handoff-view.png",dpi=140,facecolor="white")
    plt.close(fig)


def explorer():
    data = {}
    for name, slots in calibration()+panel():
        speeds = BASE+slots
        safe = reference(speeds,T,D)
        def point(t):
            return [str(t),float((t-T)/(D-T))]
        def segments(spans):
            return [[point(a),point(b)] for a,b in spans]
        # All fixed hands were tested. Show the four framing hands and every changed hand.
        rows=[dict(label=str(v), spans=segments(visible(v,T,D)), clear=False) for v in (1894,1638,1908,227,*slots)]
        rows.append(dict(label="Red clears",spans=segments(safe),clear=True))
        forecast=call(name,slots)
        data[name]=dict(slots=list(slots),rows=rows,category=forecast["prediction"],
                        first=forecast["first"],chain=forecast["chain"],relations=forecast["overlap_or_touch"],
                        opens=" ".join(f"[{a}, {b}]" for a,b in safe) or "none")
    scales={"gap":[point(A),point(B)],"full":[point(T),point(D)]}
    page=(HERE/"explorer.template.html").read_text()
    (HERE/"explorer.html").write_text(page.replace("__CLOCK_DATA__",json.dumps(data,separators=(",",":")))
                                      .replace("__SCALES__",json.dumps(scales)))


if __name__=="__main__":
    poster()
    explorer()
