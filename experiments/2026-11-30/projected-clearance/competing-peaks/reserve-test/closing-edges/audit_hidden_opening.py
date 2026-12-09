"""Audit the three-opening fixture, including every nonempty retained subset."""
import sys
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path

sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
from score import circular_distance, exact_peak, feasible_intervals

SPEEDS = (1,97,114,116,126,143,178)
TARGET = Q(17,49)


def minimal(sets):
    return {s for s in sets if not any(t < s for t in sets)}


def audit():
    all_speeds = frozenset(SPEEDS)
    kept, muted = set(),set()
    for n in range(1,len(SPEEDS)+1):
        for speeds in combinations(SPEEDS,n):
            peak = exact_peak(speeds)
            if peak==TARGET:
                kept.add(frozenset(speeds))
            else:
                assert peak>TARGET
                muted.add(all_speeds.difference(speeds))
    five = all_speeds.difference((97,126))
    assert minimal(kept)=={five|{97},five|{126}}
    assert minimal(muted)=={frozenset((97,126))}|{frozenset((v,)) for v in five}
    for speeds,h,t in ((SPEEDS,TARGET,Q(20,49)),(tuple(sorted(five)),Q(62,147),Q(143,294))):
        assert exact_peak(speeds)==h
        assert feasible_intervals(speeds,h)==((t,t),(1-t,1-t))
        assert {v for v in speeds if circular_distance(v*t)==h}=={116,178}
    grid = (Q(p,294) for p in range(1,148))
    better = [t for t in grid if all(circular_distance(v*t)>TARGET for v in five)]
    assert better==[Q(143,294)]
    assert tuple(circular_distance(v*better[0]) for v in (97,126))==(Q(53,294),Q(84,294))
    for h in (Q(21,71),Q(25,73)):
        spans = [(l,u) for l,u in feasible_intervals(SPEEDS,h) if l<=Q(1,2)]
        positive = [(l,u) for l,u in spans if l<u]
        if h==Q(21,71):
            assert len(positive)==3
        else:
            assert positive==[(Q(864,2117),Q(2652,6497))]
            assert (Q(35,73),Q(35,73)) in spans
    print('127 subsets checked. The same pair attains both peaks; exactly two minimal retained sets.')


if __name__=='__main__':
    audit()
