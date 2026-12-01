"""Check sharp red-hand clearance for two 17-hand families with bounded magnitudes.

Uses exact rational times. Run with Python 3.10 or later and assertions enabled.
"""
from fractions import Fraction
from functools import lru_cache


MOMENTS = tuple(map(Fraction, """
18/37 11/43 17/43 1/11 1/12 4/13 1/14 4/15 7/16 13/37 9/38 19/40
13/41 2/23 7/40 11/42 15/43 9/25 5/41 11/25 7/26 8/27 1/9 13/28
2/29 13/29 11/29 4/29 7/29 11/30 11/31 12/31 13/31 14/31 3/31
7/31 4/31 9/31 6/31 10/31 15/31 9/32 13/27
""".split()))


def clearance(speed, time):
    position = speed * time % 1
    return min(position, 1 - position)


def can_cover(moments, budget, threshold):
    # A row is the full set of speeds able to spoil one moment.
    rows = [frozenset(v for v in range(1, 33) if clearance(v, t) < threshold)
            for t in moments]
    rows.sort(key=lambda row: (len(row), sorted(row)))
    # Represent the surviving moments as bits. Choosing a blocker removes its
    # moments everywhere, so the same speed is never needed twice on a branch.
    hit = {speed: sum(1 << i for i, row in enumerate(rows) if speed in row)
           for speed in range(1, 33)}

    @lru_cache(maxsize=None)
    def possible(remaining, left):
        if remaining == 0:
            return True
        if left == 0:
            return False
        first = (remaining & -remaining).bit_length() - 1
        return any(possible(remaining & ~hit[v], left - 1) for v in rows[first])

    return possible((1 << len(rows)) - 1, budget)


def verify():
    if not __debug__:
        raise RuntimeError("Run without -O to enable the certificate checks.")
    threshold = Fraction(1, 16)
    assert len(MOMENTS) == len(set(MOMENTS)) == 43
    assert all(clearance(v, t) >= threshold for t in MOMENTS for v in (1, 68))
    assert not can_cover(MOMENTS, 14, threshold)
    # The maximum denominator 43 is necessary. Reflection and periodicity
    # reduce all rational times with denominator <= 43 to this half-period.
    assert max(t.denominator for t in MOMENTS) == 43
    small_fractions = {Fraction(p, q) for q in range(1, 44) for p in range(q // 2 + 1)}
    for last in (2, 19):
        opponents = (1, 68, 3, 4, *range(22, 33), last)
        survivors = {t for t in small_fractions if all(clearance(v, t) >= threshold
                                                        for v in opponents)}
        assert survivors == {Fraction(17, 43)}
    # Red and the first 15 positive multiples of t have a cyclic gap <= 1/16.
    # The difference across that gap is an allowed red-relative magnitude.
    # The extra hand 68 permits equality at t=1/16. The analogous extremal
    # lineup for fixed 1,2 consists of the magnitudes 1..16, at t=1/17.
    assert min(clearance(v, threshold) for v in (*range(1, 16), 68)) == threshold
    assert min(clearance(v, Fraction(1, 17)) for v in range(1, 17)) == Fraction(1, 17)
    radius = (threshold - Fraction(1, 17)) / 68
    assert 2 * radius == Fraction(1, 9248)
    print("Fixed 1,68: 43 moments certify clearance 1/16 for up to 14 magnitudes in 1..32.")
    print("The lineup 1..15,68 attains the sharp value. Guaranteed 1/17 interval length: 1/9248.")
    print("Fixed 1,2: the lineup 1..16 attains the sharp value 1/17 certified in pivot_23.py.")


if __name__ == '__main__':
    verify()
