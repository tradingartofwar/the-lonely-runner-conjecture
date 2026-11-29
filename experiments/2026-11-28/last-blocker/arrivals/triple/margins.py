"""Pair each fixed-observer search outcome with its exact full-period optimum."""
from fractions import Fraction as F
from itertools import combinations_with_replacement
from predict import HERE, emit
from score import feasible_intervals, rows


def maximum(speeds):
    # The ascending and descending slopes at a peak are u and -v.
    # For a corner on a single curve use u=v. Both imply (u+v)t is integral.
    grid_sizes = {u+v for u,v in combinations_with_replacement(speeds,2)}
    best = F(0)
    for q in sorted(grid_sizes):
        # Reflection suffices. Integer residue comparisons avoid roundoff.
        threshold = (best.numerator*q)//best.denominator
        for p in range(1,q//2+1):
            value = q
            for speed in speeds:
                rem = (speed*p) % q
                value = min(value,rem,q-rem)
                if value <= threshold:
                    break
            if value > threshold:
                best = F(value,q)
                threshold = value
    peaks = feasible_intervals(speeds,best)
    assert peaks and all(a==b for a,b in peaks)
    return best, peaks[0][0], len(peaks)


def paired():
    answers = rows(HERE/'answers.csv')
    for s,r in zip(rows(HERE/'panel.csv'),answers,strict=True):
        assert s['case_id']==r['case_id']
        n = int(s['n_total'])
        speeds = tuple(map(int,s['moving_speeds'].split()))
        best,time,count = maximum(speeds)
        yield dict(case_id=s['case_id'],n=n,observer=0,moving_speeds=s['moving_speeds'],
                   pair=r['previous'],one_jump=r['one'],triple=r['triple'],
                   exact_first=r['first'],peak=best,best_over_required=n*best,
                   earliest_peak=time,peak_count=count)


if __name__=='__main__':
    emit(paired())
