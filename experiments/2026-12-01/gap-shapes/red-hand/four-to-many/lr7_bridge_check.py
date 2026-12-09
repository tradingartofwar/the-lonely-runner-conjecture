"""Exact checks for the LR7 uneven-core theorem; no witness search."""
from fractions import Fraction as F
from collections import Counter

def witness(n,w,r):
    assert n>=4 and w not in range(n-2) and w!=n-1
    if r == w:
        if w == n-2: return F(1,n),'hole'
        if w == -1: return F(1,n-1),'adjacent_left'
        if w == n: return F(n,2*n-1),'adjacent_right'
        a=min(abs(w),abs(w-n+1))
        assert a>=2
        return F(1,2*a+n-1),'outside'
    d=w-r
    if d%n: return F(1,n),'grid'
    if r==n-1: return F(1,n)-F(1,n*abs(d)),'right_slide'
    q=n-2 if r==0 else n-1
    if d%q: return F(1,q),'left_grid' if r==0 else 'middle_grid'
    return F(1,q)+F(1,n*abs(d)),'left_slide' if r==0 else 'middle_slide'

def check(n,w,r,t):
    a,b=t.numerator,t.denominator
    res=((v-r)*a%b for v in (*range(n-2),n-1,w) if v!=r)
    m=min(min(x,b-x) for x in res)
    assert n*m>=b,(n,w,r,t,m,b)
    return n*m==b

if __name__=='__main__':
    count=Counter(); equality=Counter(); races=0
    for n in range(4,65):
        ws=set(range(-80,81))|{-n*(n-2),n*(n-2),-n*(n-1),n*(n-1),-n,2*n-1,1+n*(n-1),1-n*(n-1),10**80+n,-10**80-n,10**80*n*(n-1)+1}
        for w in sorted(ws-set(range(n-2))-{n-1}):
            races+=1
            for r in (*range(n-2),n-1,w):
                t,kind=witness(n,w,r)
                count[kind]+=1
                equality[kind]+=check(n,w,r,t)
    print('races',races,'marked hands',sum(count.values()),'exact equality',sum(equality.values()))
    for k in sorted(count): print(k,count[k],equality[k])
    assert (races,sum(count.values()),sum(equality.values()))==(8343,266234,250964)
    for n in (1000,1000000):
        for w,r in [(n-2,n-2),(-1,-1),(n,n),(10**80*n*(n-1)+1,1),(-n*(n-2),0),(2*n-1,n-1),(10**80,10**80)]:
            t,kind=witness(n,w,r)
            print('large',n,'w',w,'r',r,'case',kind,'tight',check(n,w,r,t))
