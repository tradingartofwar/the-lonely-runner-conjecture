"""Local time adjustment at the two ideal-formation returns for A8, q=105."""
import argparse
from fractions import Fraction as Q
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from geometry import HERE


def draw(png=None):
    q = 105
    missing = Q(1,900)
    colors = ['#067779','#a34a2b']
    fig,ax = plt.subplots(figsize=(9,4.5))
    fig.subplots_adjust(left=.135,right=.94,top=.76,bottom=.23)
    plt.rcParams['svg.fonttype'] = 'none'
    plt.rcParams['svg.hashsalt'] = 'recovery-105'
    fig.text(.055,.91,'The same miss, two different recoveries',fontsize=20,weight='bold',color='#213745')
    fig.text(.055,.83,'At the core formation, both edits fall 1/900 of a lap short. Move the clock slightly later.',fontsize=11)
    end = Q(13,10**6)
    for i,v in enumerate((148,60)):
        adjusted = v+Q(1,q)
        dt = missing/(46+adjusted)
        # Guard shortfall decreases until the rising shortfall of speed 46 takes over.
        ax.plot([0,float(dt)*1e6],[float(missing)*1000,46*float(dt)*1000],
                color=colors[i],lw=3)
        ax.scatter([float(dt)*1e6],[46*float(dt)*1000],s=70,zorder=6,color=colors[i])
        label = 'Both sped up' if i==0 else '148 slowed down'
        ax.annotate(label,(float(dt)*1e6,46*float(dt)*1000),
                    xytext=(-7,-22 if i==0 else 13),textcoords='offset points',
                    color=colors[i],ha='center',fontsize=11,weight='bold')
    ax.plot([0,float(end)*1e6],[0,float(end)*46*1000],ls='--',lw=1.7,c='#5a6573',
            label='Shortfall imposed by speed 46')
    ax.legend(loc='upper right',frameon=False)
    ax.set_xlabel('Time after each return (millionths of a time unit)',labelpad=10)
    ax.set_ylabel('Shortfall from 11/30\n(thousandths of a lap)',labelpad=8)
    ax.set_xlim(-.15,13)
    ax.set_ylim(-.04,1.26)
    ax.spines[['top','right']].set_visible(False)
    ax.grid(axis='y',alpha=.18)
    fig.text(.135,.045,'Each dot is an exact peak. Waiting longer brings runner 46 closer to the observer.',fontsize=10)
    fig.savefig(HERE/'recovery.svg',metadata={'Date':None})
    if png:
        fig.savefig(png,dpi=165)
    plt.close(fig)


if __name__=='__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--png')
    draw(p.parse_args().png)
