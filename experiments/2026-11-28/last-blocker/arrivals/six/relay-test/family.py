"""The rational-clock construction and two independent exact coverage checks."""
from fractions import Fraction as F
from math import ceil,floor

def clocks(q):
    if q<6:raise ValueError('The construction needs at least one middle clock')
    s=F(q-1,q+1);l=F(q,q+1);w=F(1,q*(q+1));p=1-s/q;t=F(1,100*q**5)
    middle=[f'D{i}' for i in range(1,q-4)]
    periods={'B':1-t,'C':1-2*t,**{v:p-i*t for i,v in enumerate(middle,1)},'H':s+2*t,'G':s+t}
    exits={'B':1+s-2*t,'C':q*s+3*q*t,'H':s,'G':q+s-q*periods['G'],
           **{v:1+2*s+i*l+w/2 for i,v in enumerate(middle,1)}}
    assert 1>periods['B'] and all(x>y for x,y in zip(periods.values(),list(periods.values())[1:]))
    return periods,exits,(['H','B','G',*middle,'C','H'],['G','B',*middle,'H','C','G'])

def physical_check(q,p,x,lap):
    A,B=F(q*lap),F(q*lap+q-1)
    t=A;chosen=[]
    while t<=B:
        active=[]
        for v,width in p.items():
            period=q*width
            k=floor((t-x[v])/period)+1
            end=x[v]+k*period
            if end-width<t<end:active.append((end,width,v))
        if not active:break
        t,_,v=max(active)
        chosen.append(v)
    return chosen,t

def overlap_margin(q,p,x,lap):
    # Independently merge all open intervals; a touching point is an exact failed cover.
    A,B=F(lap*q),F(lap*q+q-1);bands=[]
    for v,width in p.items():
        period=q*width
        for k in range(ceil((A-x[v])/period),floor((B+width-x[v])/period)+1):
            end=x[v]+k*period
            bands.append((end-width,end))
    right=A;slacks=[]
    for left,end in sorted(bands):
        if end<=right:continue
        if left>=right:return right,None
        slacks.append(right-left);right=end
        if right>B:return None,min([right-B,*slacks])
    return right,None

def checks():
    for q in (6,7,8,9,16,32,64):
        p,x,words=clocks(q)
        for i,word in enumerate(words):
            chosen,t=physical_check(q,p,x,i)
            assert chosen==word and t>(i+1)*q-1,(q,i,chosen)
            uncovered,margin=overlap_margin(q,p,x,i)
            assert uncovered is None and margin>0
            yield dict(local_speeds=q,cutoff=F(1,2*q),gap=i+1,h_position=chosen.index('H')+1,
                       jumps=len(chosen),minimum_overlap_or_endpoint_slack=margin)

if __name__=='__main__':
    from forecast import emit
    emit(checks())
