"""Check the first two fast-hand alignments by direct integer phase evaluation."""
from fractions import Fraction
from itertools import combinations
from math import gcd


def passing_shifts(p, speeds, base):
    """At base+j/p, compare each physical distance to 1/p, including equality."""
    a, b = base.as_integer_ratio()
    modulus = p*b
    return {j for j in range(p)
            if all(p*min((v*(p*a+j*b)) % modulus, (-v*(p*a+j*b)) % modulus) >= modulus
                   for v in speeds)}


def audit(p, multiples):
    counts = [0, 0, 0, 0]
    for multiple in multiples:
        d = multiple*p
        slow_pool = [s for s in range(1, d) if s % p]
        for slow in combinations(slow_pool, p-3):
            for h in range(d+1, 4*d+1):
                if h % p == 0:
                    continue
                speeds = (*slow, d, h)
                k = h//d
                launch = passing_shifts(p, speeds, Fraction(1, p*d))
                counts[0] += 1
                if launch:
                    continue
                counts[1] += 1
                assert k % p not in (0, p-1)
                assert len({s % p for s in slow}) == p-3
                first = passing_shifts(p, speeds, Fraction(k+1, p*h))
                second = passing_shifts(p, speeds, Fraction(k+2, p*h))
                A = (-k*pow(h, -1, p)) % p
                replacements = [s for s in slow
                                if (s*k - 2*h) % p == 0 and (k+1)*s > h]
                assert len(replacements) <= 1
                assert (A in first) == (not replacements)
                if (k+2) % p == 0:
                    assert A in first
                if p == 5:
                    assert first or second
                if not first:
                    counts[2] += 1
                    if not second:
                        counts[3] += 1
    return counts


def reference_cases():
    five = (3, 4, 5, 7)
    assert not passing_shifts(5, five, Fraction(1, 25))
    assert not passing_shifts(5, five, Fraction(2, 35))
    assert passing_shifts(5, five, Fraction(3, 35)) == {0, 4}

    seven = (3, 9, 12, 13, 14, 15)
    assert gcd(3, 9, 12, 13, 15) == 1
    start, end = Fraction(1, 98), Fraction(6, 98)
    for u in (start, Fraction(2, 105), Fraction(3, 105)):
        assert not passing_shifts(7, seven, u)
    # Every change occurs when a hand reaches an integer in seventh-turn units.
    events = {start, end}
    for v in seven:
        for k in range(1, 7*v):
            u = Fraction(k, 7*v)
            if start <= u <= end:
                events.add(u)
    first = next(u for u in sorted(events) if passing_shifts(7, seven, u))
    assert first == Fraction(1, 28)
    assert passing_shifts(7, seven, first) == {1}
    assert [min(v*5 % 28, -v*5 % 28) for v in seven] == [13, 11, 4, 9, 14, 9]


if __name__ == "__main__":
    reference_cases()
    for p, multiples in [(5, (1, 2, 3, 4)), (7, (1, 2))]:
        print(f"p={p}: tested / departure failed / first also failed / both also failed:",
              *audit(p, multiples))
