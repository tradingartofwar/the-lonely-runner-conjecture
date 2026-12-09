"""Exact checks of the all-red formula for a consecutive block and a pair."""
from fractions import Fraction


def witness(n, pair_start, red):
    if 0 <= red <= n-3:
        t = Fraction(1, n-1)
        d = pair_start-red
        if d % (n-1) == 0:
            return t + Fraction(1, n*d)
        if (d+1) % (n-1) == 0:
            return t - Fraction(1, n*(d+1))
        return t
    assert red in (pair_start, pair_start+1)
    a = red-(n-3)
    if a <= 2:
        return Fraction(1, n)
    even = a+(a%2)
    return Fraction(1, 2) + Fraction(1, n*even)


def audit(n, pair_start):
    clock = (*range(n-2), pair_start, pair_start+1)
    assert len(set(clock)) == n
    for red in clock:
        t = witness(n, pair_start, red)
        a, q = t.numerator, t.denominator
        assert a > 0
        for v in clock:
            if v != red:
                r = a*(v-red) % q
                assert n*min(r, q-r) >= q, (n,pair_start,red,t,v)


if __name__ == "__main__":
    rows = clocks = 0
    for n in range(5, 41):
        lengths = list(range(n-2, n-2+3*(n-1)))
        lengths.extend((10**80+1)*(n-1)+offset for offset in (-1, 0, 1))
        for pair_start in lengths:
            audit(n, pair_start)
            rows += n
            clocks += 1
    assert witness(19,17,0) == Fraction(1,19)
    assert witness(19,179,0) == Fraction(21,380)
    print(f"{clocks} lineups, {rows} observer cases, all exact checks passed")
