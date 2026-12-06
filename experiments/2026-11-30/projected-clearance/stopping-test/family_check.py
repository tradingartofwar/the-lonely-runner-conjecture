"""Independent finite spot checks of the all-speed proof in FAMILY.md."""
from fractions import Fraction as Q
from score import THRESHOLD, circular_distance, feasible_intervals, lean_clock


def formula(s):
    if s%6:
        return Q(1,6),Q(1,6)
    if s<18:
        return THRESHOLD,THRESHOLD
    k = s//6
    return Q(k,6*k+5),Q(k+1,6*k+5)


def run():
    base = (1,2,3,4,5,7)
    windows = feasible_intervals(base,THRESHOLD)
    assert [(a,b) for a,b in windows if a<=Q(1,2)]==[
        (THRESHOLD,THRESHOLD),(Q(9,56),Q(7,40)),(Q(3,8),Q(3,8))]
    for s in range(1,301):
        if s in base:
            continue
        speeds = (*base,s)
        peak,t = formula(s)
        assert min(circular_distance(v*t) for v in speeds)==peak
        assert lean_clock(speeds,"peak")[0]==peak
        # At the claimed peak only isolated points survive. A larger clearance
        # would make an interval of positive width at this level by continuity.
        assert all(a==b for a,b in feasible_intervals(speeds,peak))
    print("All 294 legal additions through 300 agree.")


if __name__=="__main__":
    run()
