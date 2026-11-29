"""Show when H can supply another exit in the explicit fourteen-runner race."""
from fractions import Fraction as F
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from integer_races import advance

def draw():
    q=7;d=F(1,14);a=913835;A=(446341+d)/a
    speeds=(913943,915801,1022231,1023021,1216949,1218101)
    letters=dict(zip(speeds,['B','C','D₁','D₂','H','G']))
    colors={'H':'#783c70','G':'#a04923','D₁':'#11665c','D₂':'#11665c','B':'#42566b','C':'#42566b'}
    plt.rcParams.update({'svg.fonttype':'none','svg.hashsalt':'return-position','font.size':10})
    fig,ax=plt.subplots(figsize=(10,2.5))
    hx=[]
    for i in range(2):
        left=A+F(i,a);right=left+(1-2*d)/a;last=float(i*q)
        run=advance(left,right+F(1,a),speeds,d,20)
        for v,k in run.jumps:
            t=(k+d)/v;pos=float(q*a*(t-A));end=min(pos,(i+1)*q-1)
            name=letters[v]
            ax.barh(0,end-last,left=last,height=.47,color=colors[name],edgecolor='white',linewidth=1)
            ax.text((end+last)/2,0,name,ha='center',va='center',color='white',weight='bold')
            if name=='H':hx.append(pos)
            if t>right:break
            last=pos
    ax.text(3,.46,'First safe interval of the slow runner',ha='center')
    ax.text(10,.46,'Next safe interval',ha='center')
    ax.annotate('',xy=(hx[2],-.42),xytext=(hx[1],-.42),arrowprops={'arrowstyle':'<->','color':colors['H'],'lw':1.6})
    for e in hx[1:]:ax.plot([e,e],[-.24,-.46],color=colors['H'],linestyle=':',lw=1)
    ax.text((hx[1]+hx[2])/2,-.62,'One full lap of H between these exits',color=colors['H'],ha='center')
    ax.set(xlim=(-.18,13.18),ylim=(-.89,.78))
    ax.set_axis_off();fig.tight_layout()
    fig.savefig('return.svg',metadata={'Date':None});plt.close(fig)

if __name__=='__main__':draw()
