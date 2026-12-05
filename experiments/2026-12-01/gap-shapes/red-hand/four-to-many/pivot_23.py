"""Two-case overlap certificate for fixed relative magnitudes 1, 2.

Run with Python 3.8 or later. Equality at clearance 1/17 is allowed.
Lists in each branch are explicitly checked against the original clock.
"""
from fractions import Fraction


def moments(specification):
    return tuple(map(Fraction, specification.split()))


# Six openings used in both branches. Six different speeds must block them.
COMMON = moments("1/17 1/12 1/14 1/16 5/34 13/34")
# Nine further pairwise disjoint groups when magnitude 23 is absent.
ABSENT = moments("1/15 3/34 15/34 5/29 4/31 10/33 16/41 11/42 15/43")
# Six further disjoint groups when 23 is present.
PRESENT = moments("7/34 9/34 11/43 1/10 1/11 5/44")
# No single old speed hits all three of these moments.
TRIPLE = moments("11/34 13/40 5/31")


def blocks(speed, time):
    p, q = time.as_integer_ratio()
    return 17 * min(speed * p % q, (-speed * p) % q) < q


def blocker_sets(times):
    return [{speed for speed in range(3, 34) if blocks(speed, time)}
            for time in times]


def disjoint(sets):
    return sum(map(len, sets)) == len(set().union(*sets))


def verify():
    if not __debug__:
        raise RuntimeError("Run without -O to enable the certificate checks.")
    menu = COMMON + ABSENT + PRESENT + TRIPLE
    assert len(menu) == len(set(menu)) == 24
    assert all(not blocks(speed, time) for speed in (1,2) for time in menu)
    absent = [group - {23} for group in blocker_sets(COMMON + ABSENT)]
    assert len(absent) == 15 and all(absent) and disjoint(absent)
    singles = blocker_sets(COMMON + PRESENT)
    triple = blocker_sets(TRIPLE)
    assert triple == [{3,31}, {3,6}, {6,25,31}]
    assert not set.intersection(*triple)
    assert len(singles) == 12 and all(singles)
    assert disjoint(singles + [set.union(*triple), {23}])
    print("23 absent: 15 disjoint blocker sets.")
    print("23 present: 12 disjoint blocker sets plus two speeds for the three obligations, plus 23.")
    print("For every selection of up to 14 old magnitudes in 1..33, one of 24 listed times survives.")


if __name__ == "__main__":
    verify()
