"""Necessary handoff orders, with exact Fourier–Motzkin elimination."""
from itertools import product
from math import gcd

LETTERS = 'bcef'


def segments(letters):
    if not letters:
        return {''}
    rest=segments(letters[1:])
    return rest|{x+letters[0]+y for x,y in product(rest,repeat=2)}


def dot_counts(word):
    return tuple(2*word.count(v) for v in LETTERS)


def inequalities(word,n):
    # Variables (1,b/c,b/e,b/f). All rows assert strictly positive dot product.
    cover=list(dot_counts(word))
    cover[0]-=n-2
    yield tuple(cover)
    for i,v in enumerate(word):
        r=0
        for j in range(i+1,len(word)):
            if word[j]==v:
                r+=1
                between=list(dot_counts(word[i+1:j]))
                between[LETTERS.index(v)]-=n*r-2
                yield tuple(between)


def feasible(rows):
    rows=set(rows)
    for idx in range(len(next(iter(rows)))-1,0,-1):
        lo=[r for r in rows if r[idx]>0]
        hi=[r for r in rows if r[idx]<0]
        nxt={r[:idx] for r in rows if not r[idx]}
        for p in lo:
            for q in hi:
                r=tuple(p[idx]*q[i]-q[idx]*p[i] for i in range(idx))
                g=gcd(*r)
                if not g or (not any(r[1:]) and r[0]<=0):
                    return False
                nxt.add(tuple(i//g for i in r))
        rows=nxt
    return all(r[0]>0 for r in rows)


def solve(n):
    order=[(1,-1,0,0),(0,1,-1,0),(0,0,1,-1),(0,0,0,1)]
    words=segments(LETTERS)-{''}
    assert len(words)==1805
    return [w for w in sorted(words) if feasible([*order,*inequalities(w,n)])]


if __name__=='__main__':
    for n in (10,11,12):
        ans=solve(n)
        print(n,len(ans),' '.join(ans))
