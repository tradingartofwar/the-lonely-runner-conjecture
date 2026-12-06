"""Draw the two covered gaps on the same slow-lap scale."""
from fractions import Fraction as F
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from examples_six import BASE12,gaps_for

def draw():
    plt.rcParams.update({'svg.fonttype':'none','svg.hashsalt':'six-slow-gaps','font.size':10})
    fig,ax=plt.subplots(figsize=(8.5,2.9))
    palette=['#7a5431','#533c80','#365d89','#9a3f4c','#186759']
    fast=BASE12[-5:];d=F(1,12)
    for y,(lap,A,B,_,path) in zip([1,0],gaps_for(BASE12,223210)):
        left=F(0)
        for v,j in path:
            right=min(F(1),((j+d)/v-A)/(B-A))
            ax.barh(y,float(right-left),left=float(left),height=.53,color=palette[fast.index(v)],
                    edgecolor='white',linewidth=.9)
            ax.text(float((right+left)/2),y,f'{v:,}',ha='center',va='center',color='white',fontsize=8.5)
            left=right
        assert left==1
    ax.set_xlim(0,1);ax.set_ylim(-.55,1.55)
    ax.set_yticks([1,0],['Lap 223,210','Lap 223,211'])
    ax.set_xticks([0,.25,.5,.75,1],['0%','25%','50%','75%','100%'])
    ax.set_xlabel('Elapsed fraction of the slow runner’s safe interval',labelpad=7)
    ax.set_title('Which runner keeps zero blocked?',loc='left',fontsize=16,fontweight='bold',pad=12)
    for spine in ax.spines.values():spine.set_visible(False)
    ax.tick_params(length=0,pad=5)
    fig.tight_layout()
    fig.savefig('two-covered-gaps.svg',metadata={'Date':None})
    plt.close(fig)

if __name__=='__main__':draw()
