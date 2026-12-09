"""Verify the 28-to-29 boundary for the original 3,047 final-speed pairs at N=17.

Put beside shared_time_cover.py and run with Python 3.10+, assertions enabled.
The fixed pair (1,68) is analyzed over the whole time circle, not only a grid.
"""
from collections import Counter
from fractions import Fraction
from itertools import chain

from shared_time_cover import covers

N = 17
FREE = (1, 68)
DISJOINT = ("1/15 1/16 9/28 3/31 4/31 6/31 7/31 8/31 9/31 11/31 12/31 "
            "13/31 14/31 15/31")
TWICE = ("1/10 3/10 5/11 5/12 6/13 5/14 4/15 7/15 5/16 7/16 "
         "4/31 6/31 7/31 8/31 9/31 10/31 15/31 3/32 9/32 13/32 "
         "4/33 8/33 7/40 19/40 17/48 11/49 19/49 17/50 21/50")


def clear(speed, time):
    residue = speed * time.numerator % time.denominator
    return N * min(residue, time.denominator - residue) >= time.denominator


def blockers(time):
    return frozenset(v for v in range(1, 30) if not clear(v, time))


def panel():
    """Freeze the exact same prefixes as the earlier 1..27 calculation."""
    stats = Counter()
    cases = 0
    for a in range(1, 185):
        scale = next(s for s in (600, 800, 1000) if covers(27, 14, (a,), s))
        for b in range(a + 1, (2 * scale + N - 1) // N):
            assert covers(28, 14, (a, b), 0, stats)
            cases += 1
    assert stats == {"disjoint": 3047} and cases == 3047
    print("1..28:", cases, "original final pairs retain 15 disjoint blocker sets.")


def sharp_example():
    times = {Fraction(0), Fraction(1, 2)}
    for v in (*range(1, 30), 68):
        for lap in range(v // 2 + 2):
            for sign in (-1, 1):
                t = Fraction(lap * N + sign, v * N)
                if 0 < t < Fraction(1, 2):
                    times.add(t)
    eligible = [t for t in times if all(clear(v, t) for v in FREE)]
    masks = {blockers(t) for t in eligible}
    assert len(times) == 477 and len(eligible) == 378 and len(masks) == 200
    assert frozenset() not in masks
    assert {next(iter(s)) for s in masks if len(s) == 1} == {15, 16}

    # Fifteen disjoint sets would use both singletons and thirteen pairs
    # on the other 26 labels. The thirteen labels 17..29 have only 12 partners.
    available_partners = set(range(2, 15)) - {6}
    for s in masks:
        if len(s) == 2 and not s.intersection((15, 16)):
            low, high = sorted(s)
            assert high < 17 or low in available_partners

    for literal, required, cap in ((DISJOINT, 14, 1), (TWICE, 29, 2)):
        menu = tuple(map(Fraction, literal.split()))
        assert len(set(menu)) == required == len(menu)
        assert all(clear(v, t) for v in FREE for t in menu)
        frequencies = Counter(chain.from_iterable(blockers(t) for t in menu))
        assert max(frequencies.values()) == cap

    # Fifteen old constraints do suffice to hit every eligible time.
    # If any interior time escapes all these open bad sets, its closed
    # safe interval has an eligible escaping endpoint too.
    assert all(mask.intersection(range(2, 17)) for mask in masks)
    print("1..29, pair (1,68): maximum disjoint = 14, minimum hitting = 15.")
    print("29 distinct eligible rational times, each old speed blocking at most two.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    panel()
    sharp_example()
