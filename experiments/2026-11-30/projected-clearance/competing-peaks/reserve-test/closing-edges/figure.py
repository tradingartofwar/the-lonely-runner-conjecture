"""Plot the two time widths in challenge race 34, using exact endpoints."""
import argparse
from fractions import Fraction as Q
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from verify_edges import HERE, read

INK = '#1d2c39'
BLUE = '#246284'
ORANGE = '#a34723'


def make_figure(png=None):
    race = next(r for r in read('predictions.csv') if (r['group'],r['number'])==('challenge','34'))
    entries = [r for r in read('edges.csv') if (r['group'],r['number'])==('challenge','34')]
    checks = {r['owner']:r for r in read('checked-edges.csv') if (r['group'],r['number'])==('challenge','34')}
    start = Q(race['d'])
    plt.rcParams.update({'svg.fonttype':'none','svg.hashsalt':'two-widths','font.family':'DejaVu Sans',
                         'font.size':11,'text.color':INK,'axes.labelcolor':INK,'xtick.color':INK,'ytick.color':INK})
    fig,ax = plt.subplots(figsize=(9,4.8),layout='none')
    fig.subplots_adjust(left=.105,right=.97,top=.80,bottom=.19)
    fig.text(.055,.93,'The wider opening closes first',fontsize=21,weight='bold')
    fig.text(.055,.86,'Observer 0   ·   Moving speeds 1, 15, 47, 74, 81, 158 and 159',fontsize=11)
    unit = 10000
    for e in entries:
        dmax = Q(e['contact'])
        assert Q(checks[e['owner']]['peak'])==dmax
        w = Q(e['width'])
        u,v = int(e['left_speed']),int(e['right_speed'])
        assert w == (dmax-start)*(Q(1,u)+Q(1,v))
        color = BLUE if u==158 else ORANGE
        ax.plot([float(start),float(dmax)],[float(w)*unit,0],color=color,lw=3)
        ax.scatter([float(start),float(dmax)],[float(w)*unit,0],s=41,color=color,clip_on=False,zorder=5)
        label_y = float(w)*unit+.11 if u==74 else 1.72
        ax.text(float(start)+.0003,label_y,f'Speeds {u} and {v}',color=color,
                fontsize=11,weight='bold')
        offset = (-37,37) if u==74 else (0,83)
        ax.annotate(f'{dmax}',(float(dmax),0),xytext=offset,textcoords='offset points',
                    ha='center',fontsize=10,weight='bold',color=color,
                    arrowprops=dict(arrowstyle='-',color=color,lw=.9,shrinkA=3,shrinkB=5))
    ax.set_xlim(float(start)-.0007,.2822)
    ax.set_ylim(-.13,4.3)
    ax.set_xticks([float(start),.265,.270,.275,.280],['62/239','0.265','0.270','0.275','0.280'])
    ax.set_yticks([0,1,2,3,4])
    ax.set_xlabel('Required clearance (laps)',labelpad=8)
    ax.set_ylabel('Opening duration\n(ten-thousandths of a period)',labelpad=12)
    ax.spines[['top','right','left']].set_visible(False)
    ax.spines['bottom'].set_color('#a6afb4')
    ax.grid(axis='y',color='#dbe2e5',lw=.8)
    ax.set_axisbelow(True)
    ax.tick_params(axis='both',length=0,pad=6)
    fig.text(.105,.035,'Each dot at zero duration is an exact instant when its opening still qualifies.',fontsize=10)
    fig.savefig(HERE/'two-openings.svg',metadata={'Date':None})
    if png:
        fig.savefig(png,dpi=175)
    plt.close(fig)


if __name__=='__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--png',type=Path)
    make_figure(parser.parse_args().png)
