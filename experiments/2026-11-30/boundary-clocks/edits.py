"""Post-test analysis of the first dense miss that erased entire openings."""
from fractions import Fraction as Q
from math import ceil

from verify import D, circular_distance, clearance, exact_maximum, feasible_intervals, peak, window_at

CORE = (1,2,3,4,5,6,7,8,10,11,12,13,14,17,18)
LEFT, RIGHT = Q(137,306), Q(84,187)
INSIDE = Q(13,29)
BEST = Q(2,25)


def run():
    base = feasible_intervals(CORE,D)
    assert len(base)==22 and (LEFT,RIGHT) in base
    assert feasible_intervals(CORE,BEST)==((Q(11,25),Q(11,25)),(Q(14,25),Q(14,25)))
    assert peak(CORE)==(BEST,Q(11,25))
    assert RIGHT-LEFT==Q(5,3366) and LEFT<INSIDE<RIGHT
    assert clearance(CORE,INSIDE)==Q(2,29)
    assert [s for s in CORE if circular_distance(s*INSIDE)==Q(2,29)]==[11,18]
    assert circular_distance(18*LEFT)==D and circular_distance(11*RIGHT)==D

    for w, expected in ((19,Q(2,29)), (20,Q(1,29))):
        full = feasible_intervals((*CORE,w),D)
        assert len(full)==20
        assert peak((*CORE,w))==(BEST,Q(11,25))
        assert exact_maximum((*CORE,w)).times==(Q(11,25),Q(14,25))
        assert clearance((*CORE,w),INSIDE)==expected
        assert (window_at(full,INSIDE)==(LEFT,RIGHT))==(w==19)
    assert (Q(9)-D)/20 < LEFT < RIGHT < (Q(9)+D)/20

    # The strict blocked arc has length 2/(17*w); at equality an endpoint survives.
    cut = ceil(2*D/(RIGHT-LEFT))
    assert cut==80
    candidates = [w for w in range(1,cut) if circular_distance(w*INSIDE)<D]
    assert candidates==[9,20,29,38,49,58,67,78]
    erased = []
    for w in range(1,cut):
        full = feasible_intervals((*CORE,w),D)
        if not any(max(LEFT,a)<=min(RIGHT,b) for a,b in full):
            erased.append(w)
    assert erased==[9,20,29,58]
    print("Only magnitudes that erase this entire component:",erased)

    lost = [w for w in range(25) if circular_distance(Q(11*w,25))<BEST]
    assert lost==[0,9,16]
    print("Residues modulo 25 that reduce the peak:",lost)
    assert peak((*CORE,9))==(Q(1,15),Q(1,15))
    # Independently check one legal representative of each residue using a full envelope.
    for residue in range(25):
        w = 25+residue
        assert (peak((*CORE,w))[0]<BEST)==(residue in lost)


if __name__ == "__main__":
    run()
