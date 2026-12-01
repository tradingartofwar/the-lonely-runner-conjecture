"""Exhaustive fastest-boundary check for the frozen dense diagnostic."""
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))
from lonely_runner.checker import feasible_intervals


def all_fastest_hits(speeds):
    m = max(speeds)
    # t and 1-t have identical clearances. Every fastest boundary in a full
    # period has one of these representatives, including both signs.
    for k in range(m//2 + 2):
        for sign in (-1, 1):
            n = 17*k + sign
            if not 0 < 2*n <= 17*m:
                continue
            if all(m <= s*n % (17*m) <= 16*m for s in speeds):
                yield Q(n, 17*m)


def report(speeds):
    safe = feasible_intervals(speeds, Q(1,17))
    assert safe
    left, right = safe[0]
    def owners(t):
        return tuple(s for s in speeds if min(s*t%1, (-s*t)%1) == Q(1,17))
    return left, right, owners(left), owners(right), len(safe)


def run():
    cases, misses = 0, []
    for speeds in combinations(range(1,21), 16):
        cases += 1
        if next(all_fastest_hits(speeds), None) is None:
            misses.append(speeds)
    print("Dense races:", cases, "all-lap fastest misses:", len(misses))
    if misses:
        print("First miss:", misses[0], report(misses[0]))
    return len(misses), misses[:1]


if __name__ == "__main__":
    run()
