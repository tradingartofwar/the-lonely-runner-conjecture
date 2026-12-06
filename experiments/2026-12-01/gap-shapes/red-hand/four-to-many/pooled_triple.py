"""A single joint blocking inequality suffices for (1,2) at M=33.

All arithmetic is exact. Run with Python 3.9 or later.
"""
from fractions import Fraction
from math import lcm


def blockers(t):
    p, q = Fraction(t).as_integer_ratio()
    return {v for v in range(1, 34) if 17*min(v*p % q, -v*p % q) < q}


def verify():
    if not __debug__:
        raise RuntimeError("Run without -O to enable certificate checks.")
    triple = ["11/34", "13/40", "5/31"]
    parts = [blockers(t) for t in triple]
    assert parts == [{3, 31}, {3, 6}, {6, 25, 31}]
    assert not set.intersection(*parts)
    pool = set.union(*parts)
    # Each listed opening requires one chosen blocking speed in its set.
    # Each weight is the number of copies of that lower bound we add.
    singles = {
        "1/17": 6, "1/12": 6, "1/14": 6, "1/15": 1, "1/16": 6,
        "5/34": 6, "7/34": 5, "9/34": 5, "13/34": 6, "15/34": 1,
        "11/43": 5, "1/10": 5, "1/11": 5, "5/29": 1, "4/31": 1,
        "10/33": 1, "16/41": 1, "11/42": 1, "15/43": 1,
        "5/44": 5, "13/48": 1,
    }
    groups = [(blockers(t), count) for t, count in singles.items()]
    assert all(group and group.isdisjoint({1,2}) for group, _ in groups)
    assert len(set(singles).union(triple)) == 24
    assert sum(singles.values()) == 75
    # The triple needs two distinct members of its pool. Add five copies of
    # that inequality. Across the resulting sum, each speed occurs at most six times.
    coefficient = [sum(count for group, count in groups if v in group)
                   + 5*(v in pool) for v in range(1,34)]
    assert max(coefficient) == 6
    assert sum(singles.values()) + 5*2 == 85 > 6*14
    # Beyond magnitude 33, charge twice for a hand that hits all three
    # special moments. Every group covering the whole triple then pays two.
    times = tuple(map(Fraction, (*singles, *triple)))

    def spoiled(v, t):
        p, q = t.as_integer_ratio()
        return 17*min(v*p % q, -v*p % q) < q

    def charge(v):
        single_charge = sum(weight for t, weight in zip(times, singles.values())
                            if spoiled(v, t))
        hits = sum(spoiled(v, t) for t in times[-3:])
        triple_charge = int(hits > 0) + int(hits == 3)
        return single_charge + 5*triple_charge

    assert all(charge(v) == 6 for v in range(3,34))
    assert sum(charge(v) <= 6 for v in range(1,1001)) == 531
    assert lcm(*(t.denominator for t in times)) == 497923807920
    old = (34,122,292,296,418,426,530,734,885,944,972,1011,1064,1179)
    assert sum(map(charge, old)) == 82 and charge(34) == 34
    assert [t for t in times if all(not spoiled(v,t) for v in old)] == [Fraction(5,31)]
    print("For the example outside 1..33, the total charge is 82. Only 5/31 survives the menu.")
    print("The 21 single-time constraints plus one three-time constraint demand 85 units.")
    print("Each magnitude contributes at most 6. Fourteen contribute at most 84.")


if __name__ == "__main__":
    verify()
