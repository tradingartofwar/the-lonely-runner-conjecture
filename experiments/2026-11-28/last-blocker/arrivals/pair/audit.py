"""Check the pair-only step bound through all circular-distance events on a small box."""
from bisect import bisect_left
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from rule import pair_gap
from score import feasible_intervals


def audit():
    counts = Counter()
    for n in (4,5,7,8,9):
        d = F(1,n)
        for u,v in combinations(range(1,19),2):
            wins = feasible_intervals((u,v),d)
            ends = [b for a,b in wins]
            edges = sorted({F(0),F(1)} | {t for w in (u,v) for k in range(w+1)
                                          for t in ((k-d)/w,(k+d)/w) if 0<=t<=1})
            anchors = edges+[(a+b)/2 for a,b in zip(edges,edges[1:])]
            cap = 2 if 2*v <= (n-2)*u else 3
            for a in anchors:
                i = bisect_left(ends,a)
                result = pair_gap(a,F(1),(u,v),d,cap)
                if i==len(wins):
                    assert result.status=='covered'
                else:
                    assert result.status=='found' and result.time==max(a,wins[i][0])
                counts[(cap,len(result.jumps))] += 1
    assert pair_gap(F(0),F(1,4),(1,3),F(1,4),2).time==F(1,4)
    print('Rational anchor checks:',sum(counts.values()), 'by (allowed, used):',dict(sorted(counts.items())))


if __name__=='__main__':
    audit()
