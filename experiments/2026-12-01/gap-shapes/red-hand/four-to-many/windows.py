"""Compare exact reuse of a smaller witness with reuse of its relaxed component.

Run from a checkout of the Lonely Runner repository, or place this file anywhere
inside that checkout. All interval endpoints are rational and equality counts.
"""
from fractions import Fraction
from functools import lru_cache
from itertools import combinations
from math import gcd
from pathlib import Path
import sys


def project_root():
    candidates = (Path.cwd(), *Path(__file__).resolve().parents)
    return next(path for path in candidates if (path / "lonely_runner/checker.py").is_file())


sys.path.insert(0, str(project_root()))
from lonely_runner.checker import exact_maximum, feasible_intervals


@lru_cache(maxsize=32_768)
def safe(speeds, hand_count):
    return feasible_intervals(speeds, Fraction(1, hand_count))


def touches(left, right):
    return left[0] <= right[1] and right[0] <= left[1]


def deletion_outcomes(speeds):
    n = len(speeds) + 1
    full = safe(speeds, n)
    assert full
    reused = set()
    connected = set()
    for i, deleted in enumerate(speeds):
        core = speeds[:i] + speeds[i+1:]
        old = safe(core, n-1)
        assert old
        if any(touches(a,b) for a in old for b in full):
            reused.add(deleted)
            connected.add(deleted)
            continue
        for piece in safe(core, n):
            if (any(touches(piece,a) for a in old)
                    and any(touches(piece,b) for b in full)):
                connected.add(deleted)
                break
    return reused, connected


def main():
    for n in range(3, 25):
        speeds = tuple(range(1,n))
        reused, connected = deletion_outcomes(speeds)
        assert not reused
        assert connected == {r for r in speeds if gcd(r,n)==1}

    speeds = (1,5,6,11,16,17)
    assert deletion_outcomes(speeds) == (set(), set(speeds))
    peak = exact_maximum(speeds)
    assert peak.value == Fraction(5,33) and Fraction(10,33) in peak.times
    halves = [(a,b) for a,b in safe(speeds,7) if b<=Fraction(1,2)]
    assert halves == [(Fraction(1,7),Fraction(1,7)),
                      (Fraction(29,112),Fraction(20,77)),
                      (Fraction(2,7),Fraction(2,7)),
                      (Fraction(36,119),Fraction(17,56)),
                      (Fraction(3,7),Fraction(3,7))]
    assert deletion_outcomes((1,3,4,5,9)) == (set(), {1,5})
    assert 1 not in deletion_outcomes((1,3,4,5))[1]

    # T5 in the Goddyn-Wong catalog. Delete speed 13 for the explicit path.
    catalog = tuple(range(1,12)) + (13,24)
    assert deletion_outcomes(catalog) == (set(), {1,3,5,9,11,13})
    retained = tuple(v for v in catalog if v != 13)
    start, end = Fraction(1,13), Fraction(1,14)
    assert any(lo <= start <= hi for lo,hi in safe(retained,13))
    assert any(lo <= end <= start <= hi for lo,hi in safe(retained,14))
    assert any(lo <= end <= hi for lo,hi in safe(catalog,14))

    for n in range(3,9):
        checked = direct_failures = component_failures = 0
        for speeds in combinations(range(1,13),n-1):
            if gcd(*speeds) > 1:
                continue
            reused, connected = deletion_outcomes(speeds)
            checked += 1
            direct_failures += not reused
            component_failures += not connected
        print(n, checked, direct_failures, component_failures)
        assert component_failures == 0


if __name__ == "__main__":
    main()
