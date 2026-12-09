"""Post-trial comparison of the seven-runner family formula with full exact windows."""
from fractions import Fraction as F
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[4]))
from lonely_runner.checker import feasible_intervals


CORE = (2,5,8,14,15)
D = F(1,7)
A = F(4,49)
B = F(3,28)


def opener(v):
    if v <= 0 or v in CORE:
        raise ValueError('The added speed must be positive and new')
    if v == 1:
        return (14,2), F(15,98)
    r = 4*v % 49
    if 7 <= r <= 42:
        return (14,1), A
    k = (4*v + 24) // 49  # nearest integer to 4v/49; denominator 49 is odd
    return (v,k), (k+D)/v


def main():
    assert feasible_intervals(CORE,D)[0] == (A,B)
    counts = dict(total=0,singleton=0,tied=0)
    for v in range(1,1001):
        if v in CORE:
            continue
        speeds = (*CORE,v)
        (speed,lap), t = opener(v)
        first,end = feasible_intervals(speeds,D)[0]
        assert t == first and speed*t == lap+D
        labels = [s for s in speeds if (s*t-D).denominator == 1]
        assert (len(labels)==2) == (v%49==14)
        assert (t==end) == (v%49==35)
        counts['total'] += 1
        counts['singleton'] += int(t==end)
        counts['tied'] += int(len(labels)==2)
    print(counts)


if __name__ == '__main__':
    main()
