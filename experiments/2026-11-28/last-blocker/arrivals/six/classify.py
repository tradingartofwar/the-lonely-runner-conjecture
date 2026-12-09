"""Exhaust the nested orders using upward-rounded period bounds, then exact elimination."""
from functools import lru_cache
from pathlib import Path
import sys
import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'five'))
from orders import feasible,segments

SPEEDS='bcdef'
UNIT=1_000_000


def counts(word):
    return tuple(word.count(v) for v in SPEEDS)


@lru_cache(maxsize=8192)
def repeats(word):
    # Nonadjacent repetitions add no independent inequalities: add the
    # consecutive-repeat conditions and cancel the repeated runner's widths.
    rows=[]
    for i,v in enumerate(SPEEDS):
        pos=word.find(v)
        while pos>=0:
            new=word.find(v,pos+1)
            if new<0: break
            rows.append((i,counts(word[pos+1:new])))
            pos=new
    return tuple(rows)


def ceiling(word,n,limits=None):
    u=list(limits) if limits is not None else [UNIT]*len(SPEEDS)
    for _ in range(10):
        old=tuple(u)
        for i,between in repeats(word):
            numerator=2*sum(x*y for x,y in zip(between,u))
            u[i]=min(u[i],(numerator+n-3)//(n-2))
        for i in range(1,len(u)):
            u[i]=min(u[i],u[i-1])
        if tuple(u)==old:break
    return tuple(u)


def order_rows(word,n):
    rows=[]
    for i,x in repeats(word):
        r=[2*j for j in x]
        r[i]-=n-2
        rows.append(tuple(r))
    return rows


def chain(width):
    return tuple(tuple(int(i==j)-int(i==j+1) for i in range(width)) for j in range(width))


def passes(word,n):
    total=[2*x for x in counts(word)]
    total[0]-=n-2
    return feasible([*chain(5),tuple(total),*order_rows(word,n)])


def survivors(n):
    # At n>=12, the previous result at 1/11 permits at most one b-block.
    parts=sorted(segments(SPEEDS[1:]))
    if len(parts)!=1806:raise AssertionError('Unexpected grammar size')
    cnt=np.array([counts(w) for w in parts],dtype=np.int64)
    lim=np.array([ceiling(w,n) for w in parts],dtype=np.int64)
    bound=(n-2)*UNIT
    fixed=[w for w in parts if w and 2*sum(i*j for i,j in zip(counts(w),ceiling(w,n)))>bound]
    coarse=len(fixed)
    refined=0
    result=[]
    def exact(word,start):
        nonlocal refined
        u=ceiling(word,n,start)
        if 2*sum(i*j for i,j in zip(counts(word),u))<=bound:return
        refined+=1
        if passes(word,n):result.append(word)
    for w in fixed:exact(w,None)
    for i,left in enumerate(parts):
        ceiling_pair=np.minimum(lim[i],lim)
        total=cnt[i]+cnt+(1,0,0,0,0)
        ix=np.flatnonzero(2*np.sum(total*ceiling_pair,axis=1)>bound)
        coarse+=len(ix)
        for j in ix:
            exact(left+'b'+parts[j],tuple(map(int,ceiling_pair[j])))
    return sorted(result),coarse,refined


if __name__=='__main__':
    for arg in sys.argv[1:] or ['12','13','14']:
        words,coarse,fine=survivors(int(arg))
        print(arg,'grammar',3263441,'combined ceilings',coarse,'repeat ceilings',fine,'exact',len(words),flush=True)
        Path(f'orders-{arg}.txt').write_text(''.join(w+'\n' for w in words))
