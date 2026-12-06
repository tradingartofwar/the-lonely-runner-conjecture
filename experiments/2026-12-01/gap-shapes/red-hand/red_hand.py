"""Exact checks of clockwise/counterclockwise gaps, including isolated instants."""
import csv
from fractions import Fraction as Q
from itertools import combinations
from math import gcd
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3]))
from lonely_runner.checker import exact_maximum, feasible_intervals


def gaps(relative, time):
    n = len(relative) + 1
    return tuple(n * min((direction * v * time) % 1 for v in relative)
                 for direction in (1, -1))


def isolated_candidates(relative):
    """Opposite slopes at the threshold, including contacts hidden by a third hand."""
    n = len(relative) + 1
    absolute = sorted({abs(v) for v in relative})
    contacts = set()
    for a, b in combinations(absolute, 2):
        g = gcd(a, b)
        u, v = a//g, b//g
        if (u+v) % n:
            continue
        residue = pow(u, -1, n)
        for j in range(g):
            t = Q(residue + n*j, n*g)
            contacts.update((t, 1-t))
    valid = {t for t in contacts if min(gaps(relative, t)) >= 1}
    return contacts, valid


def trace(relative):
    """Record event values and both limits. The open intervening piece is affine."""
    signed = (0, *relative)
    times = {Q(0), Q(1)}
    for a, b in combinations(signed, 2):
        span = abs(b-a)
        times.update(Q(k, span) for k in range(1, span))
    times = sorted(times)
    for start, end in zip(times, times[1:]):
        middle = (start+end)/2
        delta = (end-start)/4
        left_sample = gaps(relative, middle-delta)
        right_sample = gaps(relative, middle+delta)
        slopes = [(v-u)/(2*delta) for u,v in zip(left_sample,right_sample)]
        start_limits = [x-delta*m for x,m in zip(left_sample,slopes)]
        end_limits = [x+delta*m for x,m in zip(right_sample,slopes)]
        yield (start, end, *gaps(relative,start), *start_limits,
               *end_limits, *gaps(relative,end))


def save_traces():
    fields = ("fastest_speed", "start", "end", "cw_at_start", "ccw_at_start",
              "cw_after_start", "ccw_after_start", "cw_before_end", "ccw_before_end",
              "cw_at_end", "ccw_at_end")
    with (HERE/"eight-hand-gaps.csv").open("w", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(fields)
        for fastest in (8,9):
            for row in trace((*range(1,7),fastest-1)):
                writer.writerow((fastest,*row))


def check_families():
    for n in range(4,41):
        original = tuple(range(1,n))
        edited = (*range(1,n-1),n)
        for speeds, first in ((original,(Q(1,n),Q(1,n))),
                              (edited,(Q(n+1,n*n), Q(n-1,n*(n-2))))):
            assert feasible_intervals(speeds,Q(1,n))[0] == first
        times = {Q(k,n-1) for k in range(1,n-1) if gcd(k,n-1)==1}
        assert all(gaps(edited,t) == (Q(n,n-1),)*2 for t in times)
        assert gaps(edited,Q(1,n)) == (0,0)
        # Additional witnesses account for every observer, including the edited hand.
        lineup = (*range(1,n),n+1)
        for red in lineup:
            t = Q(1,n-1) if red == 1 else Q(1,n+2) if red == n+1 else Q(1,n)
            assert min(gaps(tuple(v-red for v in lineup if v!=red), t)) >= 1
        if n <= 14:
            result = exact_maximum(edited)
            assert result.value == Q(1,n-1) and set(result.times)==times
    print("First closed components, both families: n=4..40; all edited observers checked.")
    print("Full-period maxima and every maximizing instant independently checked for n=4..14.")


def check_contacts():
    lineups = contacts = isolated = 0
    for n in range(3,9):
        for rel in combinations(range(1,11),n-1):
            candidates, valid = isolated_candidates(rel)
            exact = {s for s,t in feasible_intervals(rel,Q(1,n)) if s==t}
            assert exact == valid
            lineups += 1
            contacts += len(candidates)
            isolated += len(valid)
    # Reversing a relative speed exchanges its physical side, preserving its distance.
    assert gaps((1,2,3),Q(1,4))==(1,1)
    assert gaps((1,2,-3),Q(1,4))==(1,2)
    assert isolated_candidates((1,2,3)) == isolated_candidates((1,2,-3))
    hidden, valid = isolated_candidates((1,3,4))
    assert Q(1,4) in hidden-valid
    print(f"Candidates agree with all isolated instants: {lineups} lineups, "
          f"{contacts} candidate instants, {isolated} exposed and {contacts-isolated} hidden.")


if __name__ == "__main__":
    check_families()
    check_contacts()
    save_traces()
