"""Check the local bounds at threshold events and between consecutive events."""
from bisect import bisect_left
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from predict import advance, jump_bound
from score import feasible_intervals


def audit():
    checked = Counter()
    for n in (6,7,8,9,10):
        d = F(1,n)
        for triple in combinations(range(1,13),3):
            cap = jump_bound(triple,n)
            windows = feasible_intervals(triple,d)
            ends = [b for _,b in windows]
            points = {F(0),F(1)}
            for speed in triple:
                for lap in range(speed+1):
                    for edge in ((lap-d)/speed,(lap+d)/speed):
                        if 0<=edge<=1:
                            points.add(edge)
            edges = sorted(points)
            for anchor in edges+[(a+b)/2 for a,b in zip(edges,edges[1:])]:
                index = bisect_left(ends,anchor)
                result = advance(anchor,F(1),triple,d,cap)
                if index==len(ends):
                    assert result.status=='covered'
                else:
                    assert (result.status,result.time)==('found',max(anchor,windows[index][0]))
                checked[cap,len(result.jumps)] += 1
    print('Rational anchor tests',sum(checked.values()))
    print('Counts by (allowance, jumps executed)',dict(sorted(checked.items())))


if __name__=='__main__':
    audit()
