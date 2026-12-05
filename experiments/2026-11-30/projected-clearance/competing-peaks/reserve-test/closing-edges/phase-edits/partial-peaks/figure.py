"""Show one verified cycle of partial clearances with an exact-attainment line."""
import argparse
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator
from forecast import HERE,Q,read


def chart(png=None):
    rows = [r for r in read(HERE/'residues.csv') if 105<=int(r['q'])<=111]
    xs = [int(r['q']) for r in rows]
    dark,blue,orange = '#203644','#086c77','#a14728'
    plt.rcParams.update({'font.family':'DejaVu Sans','svg.fonttype':'none','svg.hashsalt':'seven-return-steps'})
    fig,ax = plt.subplots(figsize=(9,4.3))
    fig.subplots_adjust(left=.13,right=.96,top=.72,bottom=.18)
    fig.text(.055,.91,'Which edit gets closer to the same opening?',fontsize=20,weight='bold',color=dark)
    fig.text(.055,.825,'Both aim for 3/7 of a lap. The lower dot wins. A dot at zero reaches the opening exactly.',fontsize=10.8,color=dark)
    vals = {key:[float(1000*(Q(3,7)-Q(r[key+'_peak']))) for r in rows] for key in ('plus','minus')}
    for i,q in enumerate(xs):
        ax.plot([q,q],[vals['plus'][i],vals['minus'][i]],c='#aab7be',lw=2,zorder=1)
    ax.scatter(xs,vals['plus'],c=blue,s=70,label='Speed up both',zorder=4)
    ax.scatter(xs,vals['minus'],c=orange,s=70,marker='D',label='Speed up 49, slow down 23',zorder=3)
    ax.axhline(0,c='#75868a',lw=1)
    ax.set_xticks(xs)
    ax.set_xlim(104.55,111.45)
    ax.set_ylim(-.20,max(vals['plus']+vals['minus'])*1.18)
    ax.yaxis.set_major_locator(MultipleLocator(1))
    ax.set_xlabel('Denominator q of the speed change 1/q',fontsize=11,labelpad=9)
    ax.set_ylabel('Shortfall from 3/7\n(thousandths of a lap)',fontsize=11,labelpad=10)
    ax.spines[['top','right','left','bottom']].set_visible(False)
    ax.grid(axis='y',color='#e1e7e9')
    ax.set_axisbelow(True)
    ax.tick_params(length=0,pad=6,colors=dark)
    ax.legend(loc='upper center',bbox_to_anchor=(.5,1.15),frameon=False,ncol=2,fontsize=10)
    fig.savefig(HERE/'seven-returns.svg',metadata={'Date':None})
    if png:
        fig.savefig(png,dpi=165)
    plt.close(fig)


if __name__=='__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--png')
    chart(parser.parse_args().png)
