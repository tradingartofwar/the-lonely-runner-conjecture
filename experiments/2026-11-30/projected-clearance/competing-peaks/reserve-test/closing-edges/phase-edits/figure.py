"""Draw the allowed common phase drift at the core's first best formation."""
import argparse
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from fractions import Fraction as Q
from predict import HERE,drift_arcs


def chart(png=None):
    h,t = Q(62,147),Q(143,294)
    plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,
                         'svg.fonttype':'none','svg.hashsalt':'drift-comparison'})
    navy,teal,red = '#203545','#087574','#9e452d'
    fig,ax = plt.subplots(figsize=(9,4.25))
    fig.subplots_adjust(left=.26,right=.95,top=.76,bottom=.22)
    fig.text(.035,.91,'Which timing changes can open the gap?',fontsize=21,weight='bold',color=navy)
    fig.text(.035,.82,'Each bar shows the shifts that put that runner at least 62/147 of a lap from the observer.',color=navy)
    rows = [(2,97,'97 moves ahead',navy),(1,126,'126 moves ahead',teal),
            (0,-126,'126 falls behind',red)]
    for y,v,label,color in rows:
        spans = list(drift_arcs(v*t,h))
        assert len(spans)==1
        a,b = [float(294*x) for x in spans[0]]
        ax.plot([a,b],[y,y],lw=9,color=color,solid_capstyle='round')
        ax.text(a,y+.13,f'{a:g}',ha='center',fontsize=10,color=color)
        ax.text(b,y+.13,f'{b:g}',ha='center',fontsize=10,color=color)
    ax.fill_between([71,86],.91,2.09,color='#bddfcd',alpha=.72,zorder=0)
    ax.text(94,1.48,'Shared shifts',va='center',color=teal)
    ax.set_yticks([y for y,v,label,c in rows],[label for y,v,label,c in rows])
    ax.set_xticks([0,49,98,147,196,245,294])
    ax.set_xlim(-1,295)
    ax.set_ylim(-.38,2.55)
    ax.set_xlabel('Extra distance traveled by runner 97 (in 294ths of a lap)',labelpad=8)
    ax.tick_params(axis='both',length=0,pad=8,colors=navy)
    ax.spines[['top','right','left']].set_visible(False)
    ax.spines['bottom'].set_color('#b0bbbf')
    ax.grid(axis='x',color='#e7ecee',lw=.8)
    ax.set_axisbelow(True)
    fig.savefig(HERE/'phase-shifts.svg',metadata={'Date':None})
    if png:
        fig.savefig(png,dpi=170)
    plt.close(fig)


if __name__=='__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--png')
    chart(parser.parse_args().png)
